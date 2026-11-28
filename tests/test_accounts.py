import json
import tempfile
import unittest
from pathlib import Path
from uuid import uuid4

import httpx
from sqlalchemy import select

from backend.account import create_app, external_audit, flush_outbox
from backend.audit import create_app as create_audit
from backend.store import Outbox

RECORD = {"name": "Asha Demo", "email": "ASHA@example.test",
          "company": "Atlas Demonstration", "status": "active"}


class Accounts(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        directory = self.enterContext(tempfile.TemporaryDirectory())
        self.url = f"sqlite:///{Path(directory) / 'accounts.db'}"
        self.events = {}
        self.app = create_app(self.url, self.audit)
        self.client = await self.enterAsyncContext(httpx.AsyncClient(
            transport=httpx.ASGITransport(app=self.app), base_url="http://test.local"))

    def audit(self, method, data=None):
        if method == "POST":
            self.events[data["id"]] = data
        return {"items": list(self.events.values())}

    async def register(self, **changes):
        response = await self.client.post("/api/accounts", json={**RECORD, **changes})
        self.assertEqual(response.status_code, 201)
        return response.json()

    async def test_register(self):
        row = await self.register()
        self.assertEqual(row["email"], "asha@example.test")
        self.assertEqual((await self.client.get(f"/api/accounts/{row['id']}")).json(), row)
        self.assertEqual((await self.client.get("/api/summary")).json()["active"], 1)

    async def test_given_existing_account_when_updated_then_deactivated(self):
        original = await self.register()
        resource = f"/api/accounts/{original['id']}"
        result = await self.client.put(resource, json={**RECORD, "status": "pending"})
        self.assertEqual(result.json()["status"], "pending")
        for _ in range(2):
            self.assertEqual((await self.client.delete(resource)).json()["status"], "inactive")
        flush_outbox(self.app.state.store, self.audit)
        activity = (await self.client.get("/api/activity")).json()["items"]
        self.assertCountEqual([item["action"] for item in activity], ["created", "updated", "deactivated"])

    async def test_search_status_paging_and_literal_wildcard(self):
        await self.register(name="Asha % Demo")
        await self.register(name="Asha Two", email="other@example.test", status="pending")
        for url, total in [("/api/accounts?limit=1&offset=1", 2),
                           ("/api/accounts/search?q=ashA&status=pending", 1),
                           ("/api/accounts/search?q=%25", 1),
                           ("/api/accounts/search?q=no-match", 0)]:
            response = await self.client.get(url)
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.json()["total"], total)

    async def test_duplicate_on_create_and_update(self):
        await self.register()
        second = await self.register(email="different@example.test")
        self.assertEqual((await self.client.post("/api/accounts", json=RECORD)).status_code, 409)
        result = await self.client.put(f"/api/accounts/{second['id']}", json=RECORD)
        self.assertEqual(result.status_code, 409)
        self.assertEqual((await self.client.get(f"/api/accounts/{second['id']}")).json()["email"],
                         "different@example.test")

    async def test_validation_and_missing_records(self):
        for fields in ({"email": "invalid"}, {"name": " "}, {"unknown": 4}, {"status": "retired"}):
            result = await self.client.post("/api/accounts", json={**RECORD, **fields})
            self.assertEqual(result.json()["error"]["status"], 400)
        for method in ("GET", "PUT", "DELETE"):
            result = await self.client.request(method, "/api/accounts/900", json=RECORD if method == "PUT" else None)
            self.assertEqual(result.status_code, 404)
        self.assertEqual((await self.client.get("/api/accounts?limit=1000")).status_code, 400)
        self.assertEqual((await self.client.get("/missing")).status_code, 404)

    async def test_persistence_and_retry(self):
        await self.register()
        recreated = create_app(self.url, self.audit)
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=recreated), base_url="http://test.local") as client:
            self.assertEqual((await client.get("/api/accounts")).json()["total"], 1)
        def unavailable(*_):
            raise httpx.ConnectError("test service is offline")
        flush_outbox(recreated.state.store, unavailable)
        with recreated.state.store.transaction() as session:
            self.assertEqual(len(session.scalars(select(Outbox)).all()), 1)
        flush_outbox(recreated.state.store, self.audit)
        flush_outbox(recreated.state.store, self.audit)
        self.assertEqual(len(self.events), 1)
        broken = create_app(self.url, unavailable)
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=broken), base_url="http://test.local") as client:
            self.assertEqual((await client.get("/api/activity")).status_code, 503)

    async def test_probes_metrics_headers_and_cross_origin(self):
        self.assertEqual((await self.client.get("/health")).json()["status"], "ok")
        self.assertEqual((await self.client.get("/ready")).json()["status"], "ready")
        response = await self.client.get("/api/accounts")
        self.assertEqual(response.headers["X-Frame-Options"], "DENY")
        self.assertEqual(response.headers["X-Content-Type-Options"], "nosniff")
        self.assertNotIn("access-control-allow-origin", response.headers)
        refused = await self.client.post("/api/accounts", json=RECORD, headers={"Origin": "https://other.test"})
        self.assertEqual(refused.status_code, 403)
        self.assertEqual((await self.client.post("/api/accounts", json={"long": "a" * 9000})).status_code, 413)
        self.assertEqual((await self.client.post("/api/accounts", content=b"wrong")).status_code, 415)
        self.assertIn("accountops_http_requests_total", (await self.client.get("/metrics")).text)
        self.assertGreater((await self.client.get("/api/telemetry")).json()["requests"], 0)
        responses = (await self.client.get("/openapi.json")).json()["paths"]["/api/accounts"]["post"]["responses"]
        self.assertTrue({"201", "400", "409", "411", "413", "415"} <= responses.keys())
        self.assertNotIn("422", responses)

    async def test_audit_credentials_and_idempotency(self):
        directory = self.enterContext(tempfile.TemporaryDirectory())
        audit = create_audit(f"sqlite:///{directory}/audit.db", "test-audit-key")
        event = {"id": str(uuid4()), "account_id": 1, "action": "created",
                 "name": "Asha Demo", "occurred_at": "2026-10-01T14:00:00+00:00"}
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=audit), base_url="http://test.local") as client:
            self.assertEqual((await client.post("/internal/events", json=event)).status_code, 403)
            headers = {"X-Audit-Key": "test-audit-key"}
            self.assertEqual((await client.post("/internal/events", json=event, headers=headers)).status_code, 201)
            self.assertEqual((await client.post("/internal/events", json=event, headers=headers)).status_code, 200)
            self.assertEqual((await client.get("/activity")).json(), {"items": [event]})

    async def test_asset_routes_and_service_transport(self):
        from unittest.mock import patch
        from backend.account import app_factory
        from backend.audit import app_factory as audit_factory
        from backend.store import Store
        from sqlalchemy.exc import OperationalError

        for path, content_type in (("/", "text/html"), ("/docs", "text/html"),
                                   ("/accounts", "text/html"), ("/status", "text/html"),
                                   ("/activity", "text/html"), ("/assets/app.js", "application/javascript"),
                                   ("/assets/app.css", "text/css")):
            response = await self.client.get(path)
            self.assertEqual(response.status_code, 200)
            self.assertIn(content_type, response.headers["content-type"])
        with patch.object(Store, "ready", return_value=False):
            self.assertEqual((await self.client.get("/ready")).status_code, 503)
        with patch.object(Store, "ready", side_effect=OperationalError("SELECT 1", {}, Exception())):
            self.assertEqual((await self.client.get("/ready")).status_code, 503)

        def response(request):
            self.assertEqual(request.headers["X-Audit-Key"], "test-key")
            self.assertEqual(request.url.path, "/internal/events" if request.method == "POST" else "/activity")
            return httpx.Response(200, json={"items": []})

        real_client = httpx.Client
        with patch.dict("os.environ", {"ACCOUNT_DB": self.url, "AUDIT_DB": self.url.replace("accounts", "audit"),
                                      "AUDIT_KEY": "test-key", "AUDIT_URL": "http://audit.test"}, clear=False):
            self.assertEqual(app_factory().title, "AccountOps Account API")
            self.assertEqual(audit_factory().title, "AccountOps Activity API")
            with patch("backend.account.httpx.Client", side_effect=lambda **_: real_client(transport=httpx.MockTransport(response))):
                self.assertEqual(external_audit("GET"), {"items": []})
                self.assertEqual(external_audit("POST", {"id": "demo"}), {"items": []})

    async def test_run_worker_and_json_content_length_policy(self):
        from unittest.mock import AsyncMock, patch
        import asyncio

        app = create_app(self.url, self.audit, run_worker=True)
        ran = asyncio.Event()

        async def turn(function, *args):
            function(*args)
            ran.set()

        with patch("backend.account.asyncio.to_thread", new=AsyncMock(side_effect=turn)):
            async with app.router.lifespan_context(app):
                await asyncio.wait_for(ran.wait(), timeout=1)

        async def content():
            yield json.dumps(RECORD).encode()
        result = await self.client.post("/api/accounts", headers={"Content-Type": "application/json"}, content=content())
        self.assertEqual(result.status_code, 411)
