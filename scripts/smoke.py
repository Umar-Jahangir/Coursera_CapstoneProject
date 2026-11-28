import asyncio
import json
import logging
import os
import sqlite3
import subprocess
import sys
from contextlib import asynccontextmanager
from secrets import token_hex, token_urlsafe
from pathlib import Path
from typing import Any

import httpx

from backend.account import create_app, flush_outbox
from backend.audit import create_app as create_audit

DATA = [
    ("Maya Rao", "Meridian Works", "active"),
    ("Oliver Shah", "Northstar Research", "active"),
    ("Zoya Iyer", "Orchid Supply", "pending"),
    ("Liam Sen", "Summit Analytics", "active"),
    ("Ishaan Patel", "Arcwater Systems", "inactive"),
    ("Nila Verma", "Fieldstone Services", "active"),
    ("Avery Chen", "Harbor Labs", "pending"),
    ("Jordan Malik", "Pinewell Studio", "active"),
]


def request(method: str, path: str, **kwargs: Any):
    with httpx.Client(base_url=os.getenv("ACCOUNTOPS_URL", "http://127.0.0.1:8080"),
                      timeout=5, trust_env=False) as client:
        response = client.request(method, path, **kwargs)
        response.raise_for_status()
        return response


def http_smoke():
    print("Health:", request("GET", "/health").json())
    print("Readiness:", request("GET", "/ready").json())
    print("Accounts:", request("GET", "/api/accounts").json()["total"])
    print("Activity events:", len(request("GET", "/api/activity").json()["items"]))
    assert "/api/accounts" in request("GET", "/openapi.json").json()["paths"]
    assert request("GET", "/metrics").text.startswith("# TYPE")
    assert "/assets/app.js" in request("GET", "/").text
    print("Network smoke checks passed.")


async def audit_process(database, key):
    audit = create_audit(database, key)
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=audit), base_url="http://audit") as client:
        for line in sys.stdin:
            method, event = json.loads(line)
            endpoint = "/internal/events" if method == "POST" else "/activity"
            result = await client.request(method, endpoint, json=event, headers={"X-Audit-Key": key})
            print(json.dumps([result.status_code, result.json()]), flush=True)


def sql_report(path, query):
    with sqlite3.connect(path) as connection:
        result = connection.execute(query)
        print(" | ".join(col[0] for col in result.description))
        for row in result:
            print(" | ".join(map(str, row)))


@asynccontextmanager
async def demo_services(data_dir):
    """Start the real applications with ASGI and a socket-free audit test transport."""
    data_dir.mkdir(parents=True, exist_ok=True)
    audit_db = data_dir / "audit.db"
    runtime_env = {**os.environ, "ACCOUNTOPS_PIPE_DB": f"sqlite:///{audit_db}",
                   "AUDIT_KEY": token_urlsafe()}
    with subprocess.Popen([sys.executable, "-m", "scripts.smoke", "--audit"],
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True,
                          env=runtime_env) as child:
        def audit(method, data=None):
            try:
                child.stdin.write(json.dumps([method, data]) + "\n")
                child.stdin.flush()
                status, payload = json.loads(child.stdout.readline())
            except (ValueError, BrokenPipeError) as error:
                raise httpx.ConnectError("Audit demo process unavailable") from error
            if status >= 400:
                raise httpx.ConnectError(f"Audit returned {status}")
            return payload

        app = create_app(f"sqlite:///{data_dir / 'accounts.db'}", audit)
        try:
            yield app, audit
        finally:
            child.stdin.close()
            if child.wait(timeout=10) != 0:
                raise RuntimeError("Audit demo process exited unsuccessfully")


async def asgi_smoke():
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    data_dir = Path(os.getenv("ACCOUNTOPS_EVIDENCE_DIR", ".runtime/evidence"))
    account_db = data_dir / "accounts.db"
    audit_db = data_dir / "audit.db"
    async with demo_services(data_dir) as (app, audit):
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://accountops.test") as client:
            def snapshot(label, result):
                assert result.status_code < 400, result.text
                print(f"{label} -> HTTP {result.status_code}: {result.text[:430]}", flush=True)
            for name, company, status in DATA:
                email = name.lower().replace(" ", ".") + "@example.test"
                result = await client.post("/api/accounts", json={"name": name, "email": email, "company": company, "status": status})
                assert result.status_code in (201, 409)
            demonstration = {"name": "Kiran Workflow", "email": f"kiran.{token_hex(3)}@example.test",
                             "company": "Sample Systems", "status": "active"}
            created = await client.post("/api/accounts", json=demonstration)
            assert created.status_code == 201
            resource = f"/api/accounts/{created.json()['id']}"
            snapshot("POST /api/accounts", created)
            snapshot("GET " + resource, await client.get(resource))
            snapshot("PUT " + resource, await client.put(resource, json={**demonstration, "status":"pending"}))
            search = await client.get("/api/accounts/search?q=Kiran&status=pending")
            assert search.json()["total"] >= 1
            snapshot("GET /api/accounts/search?q=Kiran&status=pending", search)
            snapshot("DELETE " + resource, await client.delete(resource))
            flush_outbox(app.state.store, audit)
            history = await client.get("/api/activity")
            assert any(item["action"] == "deactivated" and item["account_id"] == created.json()["id"] for item in history.json()["items"])
            snapshot("GET /api/activity", history)
            snapshot("GET /api/summary", await client.get("/api/summary"))
            snapshot("GET /health", await client.get("/health"))
            snapshot("GET /ready", await client.get("/ready"))
            for route in ("/", "/docs", "/assets/app.js", "/assets/app.css"):
                served = await client.get(route)
                assert served.status_code == 200 and served.content
                media_type = served.headers["content-type"].split(";")[0]
                print(f"GET {route} -> HTTP {served.status_code}; {media_type}; {len(served.content)} bytes")
            specification = await client.get("/openapi.json")
            assert specification.status_code == 200
            schema = specification.json()
            path_count = len(schema["paths"])
            assert "/api/accounts" in schema["paths"]
            print(f"GET /openapi.json -> HTTP {specification.status_code}; {path_count} documented paths")
            for route, methods in schema["paths"].items():
                print(f"OPENAPI {','.join(method.upper() for method in methods)} {route}")
            export_path = os.environ.get("ACCOUNTOPS_OPENAPI_OUT")
            if export_path:
                Path(export_path).write_text(json.dumps(schema, indent=2) + "\n")
            for _ in range(30):
                listing = await client.get("/api/accounts?limit=2")
                assert listing.status_code == 200 and len(listing.json()["items"]) == 2
            missing = await client.get("/api/accounts/1000000")
            assert missing.status_code == 404
            print("METRICS")
            snapshot("GET /api/telemetry", await client.get("/api/telemetry"))
            metrics = await client.get("/metrics")
            metric_lines = [line for line in metrics.text.splitlines() if line.startswith("accountops_http_requests_total")]
            print("\n".join(metric_lines[:8]))
            print("PERSISTED ACCOUNTS")
            sql_report(account_db, "SELECT id,name,company,status FROM accounts ORDER BY id DESC LIMIT 7")
            print("PERSISTED ACTIVITY")
            sql_report(audit_db, "SELECT account_id,action,name FROM events ORDER BY occurred_at DESC, rowid DESC LIMIT 5")
            print("ASGI smoke passed. Audit ran in a separate process connected through pipes.")


if __name__ == "__main__":
    if "--audit" in sys.argv:
        asyncio.run(audit_process(os.environ["ACCOUNTOPS_PIPE_DB"], os.environ["AUDIT_KEY"]))
    elif "--asgi" in sys.argv:
        asyncio.run(asgi_smoke())
    else:
        http_smoke()
