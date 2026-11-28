import asyncio
import json
import logging
import os
import re
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Literal
from uuid import uuid4

import httpx
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import HTMLResponse, Response
from pydantic import BaseModel, ConfigDict, Field, field_validator
from sqlalchemy import func, or_, select
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from .telemetry import instrument
from .store import Account, AccountSchema, Outbox, Store, now

LOGGER = logging.getLogger("uvicorn.error")
STATUSES = ("active", "pending", "inactive")


class AccountInput(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    name: str = Field(min_length=2, max_length=100)
    email: str = Field(max_length=254)
    company: str = Field(min_length=2, max_length=120)
    status: Literal["active", "pending", "inactive"] = "active"

    @field_validator("email")
    @classmethod
    def normalize_email(cls, value):
        if not re.fullmatch(r"[^\s@]+@[^\s@.]+(?:\.[^\s@.]+)+", value):
            raise ValueError("Enter a valid email address")
        return value.lower()


def external_audit(method, payload=None):
    socket = os.environ.get("AUDIT_SOCKET")
    host = "http://audit" if socket else os.getenv("AUDIT_URL", "http://127.0.0.1:8081")
    transport = httpx.HTTPTransport(uds=socket) if socket else None
    key = os.environ.get("AUDIT_KEY", "")
    with httpx.Client(transport=transport, timeout=2, trust_env=False) as client:
        suffix = "/internal/events" if method == "POST" else "/activity"
        response = client.request(method, host + suffix, json=payload, headers={"X-Audit-Key": key})
        response.raise_for_status()
        return response.json()


def enqueue(session, account, action):
    event_id, timestamp = str(uuid4()), now()
    event = {"id": event_id, "account_id": account.id, "action": action,
             "name": account.name, "occurred_at": timestamp}
    session.add(Outbox(id=event_id, payload=json.dumps(event), queued_at=timestamp))


def flush_outbox(store, audit):
    with store.transaction() as session:
        batch = list(session.scalars(select(Outbox).order_by(Outbox.queued_at, Outbox.id).limit(100)))
    for event in batch:
        try:
            audit("POST", json.loads(event.payload))
        except httpx.HTTPError:
            LOGGER.warning("activity service unavailable; delivery will retry")
            return
        with store.transaction() as session:
            pending = session.get(Outbox, event.id)
            if pending is not None:
                session.delete(pending)


def create_app(url, audit=external_audit, run_worker=False):
    store = Store(url)
    store.migrate(AccountSchema)

    async def relay():
        while True:
            try:
                await asyncio.to_thread(flush_outbox, store, audit)
            except SQLAlchemyError:
                LOGGER.warning("outbox database unavailable; delivery will retry")
            await asyncio.sleep(0.75)

    @asynccontextmanager
    async def lifespan(_):
        worker = asyncio.create_task(relay()) if run_worker else None
        try:
            yield
        finally:
            if worker:
                worker.cancel()
                try:
                    await worker
                except asyncio.CancelledError:
                    pass

    app = FastAPI(title="AccountOps Account API", version="1.0.0", lifespan=lifespan,
                  docs_url=None, redoc_url=None)
    app.state.store = store
    instrument(app, store, "accounts")

    def find(session, account_id):
        account = session.get(Account, account_id)
        if account is None:
            raise HTTPException(404, "Account not found")
        return account

    @app.get("/api/accounts", tags=["Accounts"])
    @app.get("/api/accounts/search", tags=["Accounts"])
    async def accounts(q: str = Query("", max_length=100),
                 status: Literal["active", "pending", "inactive"] | None = None,
                 limit: int = Query(100, ge=1, le=100), offset: int = Query(0, ge=0)):
        query = select(Account)
        if q.strip():
            query = query.where(or_(*(field.icontains(q.strip(), autoescape=True)
                for field in (Account.name, Account.email, Account.company))))
        if status is not None:
            query = query.where(Account.status == status)
        with store.transaction() as session:
            total = session.scalar(select(func.count()).select_from(query.subquery()))
            rows = session.scalars(query.order_by(Account.id.desc()).limit(limit).offset(offset))
            return {"items": [account.view() for account in rows], "total": total, "limit": limit, "offset": offset}

    @app.get("/api/summary", tags=["Accounts"])
    async def summary():
        with store.transaction() as session:
            counts = dict(session.execute(select(Account.status, func.count()).group_by(Account.status)).all())
            pending = session.scalar(select(func.count()).select_from(Outbox))
        return {**{status: counts.get(status, 0) for status in STATUSES},
                "total": sum(counts.values()), "pending_activity": pending}

    @app.post("/api/accounts", status_code=201, tags=["Accounts"])
    async def register(data: AccountInput):
        try:
            with store.transaction() as session:
                stamp = now()
                account = Account(**data.model_dump(), created_at=stamp, updated_at=stamp)
                session.add(account)
                session.flush()
                enqueue(session, account, "created")
                return account.view()
        except IntegrityError as error:
            raise HTTPException(409, "An account with this email already exists") from error

    @app.get("/api/accounts/{account_id}", tags=["Accounts"])
    async def read(account_id: int):
        with store.transaction() as session:
            return find(session, account_id).view()

    @app.put("/api/accounts/{account_id}", tags=["Accounts"])
    async def update(account_id: int, data: AccountInput):
        try:
            with store.transaction() as session:
                account = find(session, account_id)
                changes = {
                    field: value for field, value in data.model_dump().items()
                    if getattr(account, field) != value
                }
                if changes:
                    for field, value in changes.items():
                        setattr(account, field, value)
                    account.updated_at = now()
                    enqueue(session, account, "updated")
                return account.view()
        except IntegrityError as error:
            raise HTTPException(409, "An account with this email already exists") from error

    @app.delete("/api/accounts/{account_id}", tags=["Accounts"])
    async def deactivate(account_id: int):
        with store.transaction() as session:
            account = find(session, account_id)
            if account.status != "inactive":
                account.status = "inactive"
                account.updated_at = now()
                enqueue(session, account, "deactivated")
            return account.view()

    @app.get("/api/activity", tags=["Activity"])
    async def activity():
        try:
            result = audit("GET")
            return await result if hasattr(result, "__await__") else result
        except httpx.HTTPError as error:
            raise HTTPException(503, "Activity service temporarily unavailable") from error

    dist = Path(__file__).resolve().parents[1] / "frontend" / "dist"
    if dist.is_dir():
        @app.get("/assets/{asset}", include_in_schema=False)
        async def static(asset: Literal["app.js", "app.css"]):
            media = "application/javascript" if asset.endswith(".js") else "text/css"
            return Response((dist / "assets" / asset).read_bytes(), media_type=media)

        @app.get("/", include_in_schema=False)
        @app.get("/docs", include_in_schema=False)
        @app.get("/accounts", include_in_schema=False)
        @app.get("/activity", include_in_schema=False)
        @app.get("/status", include_in_schema=False)
        async def browser():
            return HTMLResponse((dist / "index.html").read_text())

    return app


def app_factory():
    return create_app(os.getenv("ACCOUNT_DB", "sqlite:///.runtime/accounts.db"), run_worker=True)
