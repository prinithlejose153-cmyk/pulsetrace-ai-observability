from __future__ import annotations

import json
import logging
import time
import uuid
from contextvars import ContextVar
from datetime import datetime, timezone
from logging import LogRecord
from typing import Any

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse, Response
from pydantic import BaseModel, Field
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest

# Request-scoped correlation context. The middleware resets it after each request.
request_id_context: ContextVar[str] = ContextVar("request_id", default="-")


class JsonFormatter(logging.Formatter):
    """Emit one structured JSON object per log event."""

    def format(self, record: LogRecord) -> str:
        payload: dict[str, Any] = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname.lower(),
            "logger": record.name,
            "message": record.getMessage(),
            "request_id": getattr(record, "request_id", request_id_context.get()),
        }
        for key in ("method", "path", "status_code", "duration_ms", "error_type", "event"):
            value = getattr(record, key, None)
            if value is not None:
                payload[key] = value
        if record.exc_info:
            payload["exception"] = self.formatException(record.exc_info)
        return json.dumps(payload, ensure_ascii=False)


handler = logging.StreamHandler()
handler.setFormatter(JsonFormatter())
logger = logging.getLogger("pulsetrace")
logger.setLevel(logging.INFO)
logger.handlers.clear()
logger.addHandler(handler)
logger.propagate = False

REQUESTS = Counter(
    "pulsetrace_http_requests_total",
    "Total HTTP requests processed by the application",
    ["method", "path", "status_code"],
)
REQUEST_LATENCY = Histogram(
    "pulsetrace_http_request_duration_seconds",
    "HTTP request duration in seconds",
    ["method", "path"],
    buckets=(0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1, 2.5, 5, 10),
)
CLIENT_ERRORS = Counter(
    "pulsetrace_http_client_errors_total",
    "HTTP 4xx responses",
    ["method", "path", "status_code"],
)
SERVER_ERRORS = Counter(
    "pulsetrace_http_server_errors_total",
    "HTTP 5xx responses",
    ["method", "path", "status_code"],
)

app = FastAPI(
    title="PulseTrace AI Observability API",
    description="A small AI-style support workflow instrumented with structured logs and Prometheus metrics.",
    version="1.0.0",
)

# Deterministic mock data keeps the demo reproducible and independent of external API quotas.
MOCK_TICKETS = [
    {"id": "SUP-104", "status": "open", "priority": "high", "summary": "Login failures after password reset"},
    {"id": "SUP-105", "status": "open", "priority": "medium", "summary": "Invoice export takes too long"},
    {"id": "SUP-106", "status": "closed", "priority": "low", "summary": "Update profile avatar"},
    {"id": "SUP-107", "status": "open", "priority": "low", "summary": "Clarify notification settings"},
]


class AskRequest(BaseModel):
    question: str = Field(min_length=1, max_length=1000, description="Question for the support workflow")


class AskResponse(BaseModel):
    request_id: str
    answer: str
    action: str
    metadata: dict[str, Any]


def log_event(level: int, message: str, **fields: Any) -> None:
    logger.log(level, message, extra={"request_id": request_id_context.get(), **fields})


def run_support_workflow(question: str) -> dict[str, Any]:
    """Small deterministic workflow that acts like a support-operations assistant."""
    normalized = question.casefold()
    if "ticket" in normalized or "support" in normalized or "report" in normalized:
        open_tickets = [ticket for ticket in MOCK_TICKETS if ticket["status"] == "open"]
        high_priority = sum(ticket["priority"] == "high" for ticket in open_tickets)
        answer = (
            f"There are {len(open_tickets)} open support tickets, including "
            f"{high_priority} high-priority ticket(s). "
            f"Open ticket IDs: {', '.join(ticket['id'] for ticket in open_tickets)}."
        )
        return {
            "answer": answer,
            "action": "support_ticket_summary",
            "metadata": {
                "tickets_considered": len(MOCK_TICKETS),
                "open_tickets": len(open_tickets),
                "high_priority_open_tickets": high_priority,
            },
        }

    return {
        "answer": (
            "I can help summarize support tickets. Try asking: "
            "'Summarize open support tickets'."
        ),
        "action": "help_response",
        "metadata": {"tickets_considered": 0},
    }


@app.middleware("http")
async def observability_middleware(request: Request, call_next):
    # Accept a caller-provided ID when present, otherwise create one.
    supplied_id = request.headers.get("X-Request-ID", "").strip()
    request_id = supplied_id[:128] if supplied_id else str(uuid.uuid4())
    token = request_id_context.set(request_id)
    request.state.request_id = request_id
    started = time.perf_counter()
    status_code = 500

    try:
        response = await call_next(request)
        status_code = response.status_code
        response.headers["X-Request-ID"] = request_id
        return response
    except Exception:
        log_event(
            logging.ERROR,
            "unhandled_request_exception",
            event="request_exception",
            method=request.method,
            path=request.url.path,
            status_code=500,
            error_type="UnhandledException",
        )
        raise
    finally:
        duration = time.perf_counter() - started
        route = request.scope.get("route")
        path_label = getattr(route, "path", request.url.path)
        REQUESTS.labels(request.method, path_label, str(status_code)).inc()
        REQUEST_LATENCY.labels(request.method, path_label).observe(duration)
        if 400 <= status_code < 500:
            CLIENT_ERRORS.labels(request.method, path_label, str(status_code)).inc()
        elif status_code >= 500:
            SERVER_ERRORS.labels(request.method, path_label, str(status_code)).inc()
        log_event(
            logging.INFO if status_code < 500 else logging.ERROR,
            "request_completed",
            event="request_completed",
            method=request.method,
            path=path_label,
            status_code=status_code,
            duration_ms=round(duration * 1000, 3),
        )
        request_id_context.reset(token)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    # FastAPI validates before entering the endpoint; this handler makes that failure observable.
    log_event(
        logging.WARNING,
        "request_validation_failed",
        event="validation_error",
        method=request.method,
        path=request.url.path,
        status_code=422,
        error_type="RequestValidationError",
    )
    return JSONResponse(
        status_code=422,
        content={
            "detail": exc.errors(),
            "request_id": getattr(request.state, "request_id", "-"),
        },
        headers={"X-Request-ID": getattr(request.state, "request_id", "-")},
    )


@app.get("/health")
async def health():
    return {"status": "ok", "service": "pulsetrace-ai-observability"}


@app.post("/ask", response_model=AskResponse)
async def ask(payload: AskRequest, request: Request):
    log_event(logging.INFO, "workflow_started", event="workflow_started", method="POST", path="/ask")
    result = run_support_workflow(payload.question)
    log_event(
        logging.INFO,
        "workflow_completed",
        event="workflow_completed",
        method="POST",
        path="/ask",
    )
    return AskResponse(
        request_id=request.state.request_id,
        answer=result["answer"],
        action=result["action"],
        metadata=result["metadata"],
    )


@app.get("/metrics", include_in_schema=False)
async def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
