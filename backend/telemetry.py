import json
import logging
import os
from collections import defaultdict, deque
from threading import Lock
from time import perf_counter, time

from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse, PlainTextResponse
from sqlalchemy.exc import SQLAlchemyError
from starlette.exceptions import HTTPException

LOGGER = logging.getLogger("uvicorn.error")
BUCKETS = (0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1, 2.5, 5)


class Telemetry:
    def __init__(self, service):
        self.service = service
        self.lock = Lock()
        self.totals = defaultdict(int)
        self.histogram = defaultdict(lambda: [0] * (len(BUCKETS) + 1))
        self.duration = defaultdict(float)
        self.recent = deque(maxlen=600)

    def record(self, route, method, code, seconds):
        key = (route, method)
        with self.lock:
            self.totals[(*key, code)] += 1
            self.duration[key] += seconds
            for index, limit in enumerate((*BUCKETS, float("inf"))):
                self.histogram[key][index] += int(seconds <= limit)
            self.recent.append((time(), code, seconds))

    def summary(self):
        with self.lock:
            recent = [item for item in self.recent if item[0] >= time() - 60]
            total = sum(self.totals.values())
            return {
                "service": self.service,
                "requests": total,
                "requests_per_second": round(len(recent) / 60, 3),
                "mean_ms": round(sum(self.duration.values()) * 1000 / max(total, 1), 2),
                "error_percent": round(sum(item[1] >= 500 for item in recent) * 100 / max(len(recent), 1), 2),
            }

    def exposition(self):
        rows = [
            "# TYPE accountops_http_requests_total counter",
            "# TYPE accountops_http_request_duration_seconds histogram",
        ]
        with self.lock:
            for (route, method, code), total in sorted(self.totals.items()):
                labels = f'service="{self.service}",route="{route}",method="{method}",status="{code}"'
                rows.append(f"accountops_http_requests_total{{{labels}}} {total}")
            for (route, method), counts in sorted(self.histogram.items()):
                labels = f'service="{self.service}",route="{route}",method="{method}"'
                for limit, count in zip((*BUCKETS, "+Inf"), counts):
                    rows.append(f'accountops_http_request_duration_seconds_bucket{{{labels},le="{limit}"}} {count}')
                rows.append(f"accountops_http_request_duration_seconds_count{{{labels}}} {counts[-1]}")
                rows.append(f"accountops_http_request_duration_seconds_sum{{{labels}}} {self.duration[(route, method)]}")
        return "\n".join(rows) + "\n"


def failure(status, message):
    return JSONResponse({"error": {"status": status, "message": message}}, status_code=status)


def document_errors(app):
    generated = app.openapi
    recognized = {
        ("/api/accounts", "post"): {409: "An account with this email already exists"},
        ("/api/accounts/{account_id}", "get"): {404: "Account not found"},
        ("/api/accounts/{account_id}", "put"): {
            404: "Account not found", 409: "An account with this email already exists",
        },
        ("/api/accounts/{account_id}", "delete"): {404: "Account not found"},
        ("/api/activity", "get"): {503: "Activity service temporarily unavailable"},
        ("/internal/events", "post"): {403: "Invalid service credentials"},
        ("/ready", "get"): {503: "Database temporarily unavailable"},
    }
    model = {
        "type": "object", "required": ["error"],
        "properties": {"error": {
            "type": "object", "required": ["status", "message"],
            "properties": {"status": {"type": "integer"}, "message": {"type": "string"}},
        }},
    }

    def contract():
        schema = generated()
        for path, operations in schema["paths"].items():
            for method, operation in operations.items():
                responses = operation["responses"]
                documented = dict(recognized.get((path, method), {}))
                if responses.pop("422", None) is not None:
                    documented[400] = "Invalid request data"
                if method in {"post", "put"}:
                    documented.update({411: "Content-Length required", 413: "Body exceeds 8 KiB",
                                       415: "Use application/json"})
                for status, description in documented.items():
                    responses[str(status)] = {"description": description,
                        "content": {"application/json": {"schema": model}}}
        return schema

    app.openapi = contract


def instrument(app, store, service):
    metrics = Telemetry(service)
    document_errors(app)
    origin = os.getenv("ACCOUNTOPS_ORIGIN")

    @app.exception_handler(HTTPException)
    async def http_error(_, error):
        return failure(error.status_code, str(error.detail))

    @app.exception_handler(RequestValidationError)
    async def invalid(_, error):
        message = "; ".join(f"{item['loc'][-1]}: {item['msg']}" for item in error.errors())
        return failure(400, message)

    @app.exception_handler(SQLAlchemyError)
    async def database_error(_, error):
        LOGGER.error("database operation failed (%s)", type(error).__name__)
        return failure(503, "Database temporarily unavailable")

    @app.middleware("http")
    async def monitor(request, call_next):
        started = perf_counter()
        request_origin = request.headers.get("Origin")
        same_origin = origin or str(request.base_url).rstrip("/")
        if request_origin and request_origin != same_origin and request.method not in ("GET", "HEAD"):
            response = failure(403, "Cross-origin writes are disabled")
        elif request.method in ("POST", "PUT"):
            limit = 8192
            size = request.headers.get("content-length")
            if size is None:
                response = failure(411, "Content-Length is required")
            elif not size.isdecimal() or int(size) > limit:
                response = failure(413, "Request body exceeds 8 KiB")
            elif request.headers.get("content-type", "").split(";")[0].strip().lower() != "application/json":
                response = failure(415, "Use application/json")
            else:
                response = await call_next(request)
        else:
            response = await call_next(request)
        route = getattr(request.scope.get("route"), "path", "unmatched")
        if route not in {"/metrics", "/api/telemetry", "/health", "/ready", "/assets/{asset}"}:
            elapsed = perf_counter() - started
            metrics.record(route, request.method, response.status_code, elapsed)
            LOGGER.info(json.dumps({"service": service, "route": route, "method": request.method,
                                    "status": response.status_code, "duration_ms": round(elapsed * 1000, 3)}))
        response.headers.update({
            "X-Content-Type-Options": "nosniff",
            "X-Frame-Options": "DENY",
            "Referrer-Policy": "no-referrer",
            "Content-Security-Policy": "default-src 'self'; base-uri 'none'; frame-ancestors 'none'; form-action 'self'",
            "Cache-Control": "no-store",
        })
        return response

    @app.get("/health", tags=["Platform"])
    async def health():
        return {"status": "ok", "service": service}

    @app.get("/ready", tags=["Platform"])
    async def ready():
        if not store.ready():
            return failure(503, "Database temporarily unavailable")
        return {"status": "ready", "service": service}

    @app.get("/metrics", tags=["Platform"], response_class=PlainTextResponse)
    async def exposition():
        return PlainTextResponse(metrics.exposition(), media_type="text/plain; version=0.0.4")

    @app.get("/api/telemetry", tags=["Platform"])
    async def summary():
        return metrics.summary()
