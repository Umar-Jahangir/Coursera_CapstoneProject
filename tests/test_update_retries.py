"""An identical PUT retries the same representation without creating extra audit activity."""

import tempfile
import unittest
from pathlib import Path

import httpx

from backend.account import create_app, flush_outbox


class UpdateRetryContract(unittest.IsolatedAsyncioTestCase):
    async def test_identical_normalized_put_keeps_timestamp_and_audit_history(self):
        directory = self.enterContext(tempfile.TemporaryDirectory())
        url = f"sqlite:///{Path(directory) / 'accounts.db'}"
        events = []

        def send(method, event):
            self.assertEqual(method, "POST")
            events.append(event["action"])

        app = create_app(url, send)
        client = await self.enterAsyncContext(httpx.AsyncClient(
            transport=httpx.ASGITransport(app=app), base_url="http://test.local",
        ))
        payload = {"name": "Meera Demo", "email": "MEERA@example.test",
                   "company": "Cedar Labs", "status": "pending"}
        created = await client.post("/api/accounts", json=payload)
        self.assertEqual(created.status_code, 201)
        resource = f"/api/accounts/{created.json()['id']}"
        payload["status"] = "active"
        update = await client.put(resource, json=payload)
        self.assertEqual(update.status_code, 200)
        payload["name"] = " Meera Demo "
        payload["email"] = "meera@example.test"
        retry = await client.put(resource, json=payload)
        self.assertEqual(retry.status_code, 200)
        self.assertEqual(retry.json(), update.json())
        flush_outbox(app.state.store, send)
        self.assertEqual(events, ["created", "updated"])
