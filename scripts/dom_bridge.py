"""Connect the local DOM contract test to real services without opening network sockets."""

import asyncio
import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

import httpx

from backend.account import flush_outbox
from scripts.smoke import DATA, demo_services


async def exercise(directory):
    async with demo_services(directory) as (app, audit):
        transport = httpx.ASGITransport(app=app)
        async with httpx.AsyncClient(transport=transport, base_url="http://accountops.test") as client:
            for name, company, status in DATA:
                email = name.lower().replace(" ", ".") + "@example.test"
                seeded = await client.post("/api/accounts", json={
                    "name": name, "email": email, "company": company, "status": status,
                })
                seeded.raise_for_status()
            flush_outbox(app.state.store, audit)
            for line in sys.stdin:
                request = json.loads(line)
                method, path = request["method"], request["path"]
                if not path.startswith("/") or path.startswith("//"):
                    raise ValueError("Expected a local absolute-path reference")
                response = await client.request(method, path, content=request.get("body"),
                                                headers=request["headers"])
                if method in ("POST", "PUT", "DELETE") and response.is_success:
                    flush_outbox(app.state.store, audit)
                print(json.dumps({
                    "id": request["id"], "status": response.status_code, "body": response.text,
                }), flush=True)


if __name__ == "__main__":
    with TemporaryDirectory(prefix="accountops-dom-") as directory:
        asyncio.run(exercise(Path(directory)))
