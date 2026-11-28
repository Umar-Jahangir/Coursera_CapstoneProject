import os
from hmac import compare_digest
from typing import Literal
from uuid import UUID

from fastapi import FastAPI, Header, HTTPException, Response
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from .telemetry import instrument
from .store import AuditSchema, Event, Store


class Activity(BaseModel):
    model_config = ConfigDict(extra="forbid")
    id: UUID
    account_id: int = Field(gt=0)
    action: Literal["created", "updated", "deactivated"]
    name: str = Field(min_length=2, max_length=100)
    occurred_at: str = Field(pattern=r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d{1,6})?\+00:00$")


def create_app(url, key):
    if not key:
        raise RuntimeError("Configure AUDIT_KEY before starting audit")
    store = Store(url)
    store.migrate(AuditSchema)
    app = FastAPI(title="AccountOps Activity API")
    instrument(app, store, "audit")

    @app.get("/activity")
    async def read():
        with store.transaction() as session:
            events = session.scalars(select(Event).order_by(Event.occurred_at.desc(), Event.id.desc()).limit(100))
            return {"items": [event.view() for event in events]}

    @app.post("/internal/events", status_code=201)
    async def append(data: Activity, response: Response, x_audit_key: str = Header("")):
        if not compare_digest(x_audit_key.encode(), key.encode()):
            raise HTTPException(403, "Invalid service credentials")
        values = data.model_dump(mode="json")
        try:
            with store.transaction() as session:
                if session.get(Event, values["id"]) is not None:
                    response.status_code = 200
                else:
                    session.add(Event(**values))
        except IntegrityError:
            with store.transaction() as session:
                if session.get(Event, values["id"]) is None:
                    raise
                response.status_code = 200
        return {"event_id": values["id"]}

    return app


def app_factory():
    return create_app(os.getenv("AUDIT_DB", "sqlite:///.runtime/audit.db"), os.environ["AUDIT_KEY"])
