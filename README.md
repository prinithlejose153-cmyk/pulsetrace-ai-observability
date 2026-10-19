# PulseTrace — AI Service Observability

A compact FastAPI backend challenge demonstrating a deterministic AI-style business workflow, structured JSON logging, request correlation IDs, latency and error metrics, and basic health monitoring.

## Why a mock workflow?

The support-ticket workflow uses deterministic mock data so the core demonstration remains repeatable and does not depend on an external LLM key, network availability, or rate limits. The workflow boundary can later be replaced with an LLM call while preserving the surrounding instrumentation.

## Architecture

```text
Client
  |
  v
FastAPI middleware
  |-- X-Request-ID correlation
  |-- request duration
  |-- request/error counters
  |-- structured completion log
  v
POST /ask
  |
  v
Support-ticket summary workflow (mock data)
  |
  v
JSON response
```

## Endpoints

- `GET /health` — liveness check.
- `POST /ask` — runs the support workflow.
- `GET /metrics` — Prometheus text exposition format.

## Run locally

Python 3.10+ is recommended.

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
uvicorn app.main:app --reload
```

If PowerShell blocks activation, run the environment's Python directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

Open the interactive API docs at `http://127.0.0.1:8000/docs`.

## Demo commands

### 1. Health

```powershell
Invoke-RestMethod http://127.0.0.1:8000/health
```

### 2. Successful business request

```powershell
$headers = @{"X-Request-ID" = "demo-success-001"}
$body = @{question = "Summarize open support tickets"} | ConvertTo-Json
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/ask -Headers $headers -ContentType "application/json" -Body $body
```

Expected: HTTP 200, action `support_ticket_summary`, 3 open tickets, and the same request ID in the response header and body.

### 3. Invalid request

```powershell
$headers = @{"X-Request-ID" = "demo-invalid-002"}
$body = @{question = ""} | ConvertTo-Json
try {
    Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/ask -Headers $headers -ContentType "application/json" -Body $body
} catch {
    $_.Exception.Response.StatusCode
    $_.ErrorDetails.Message
}
```

Expected: HTTP 422 and a correlated validation error. FastAPI/Pydantic rejects the request before the route function runs; the validation exception handler and middleware make the failure visible.

### 4. Inspect metrics

```powershell
Invoke-WebRequest http://127.0.0.1:8000/metrics | Select-Object -ExpandProperty Content
```

Look for `pulsetrace_http_requests_total`, `pulsetrace_http_client_errors_total`, and `pulsetrace_http_request_duration_seconds`.

### 5. Run tests

```powershell
python -m pytest -q
```

## Engineering improvement: request correlation IDs

The middleware accepts an `X-Request-ID` supplied by the caller or generates a UUID when one is absent. It returns the ID in the response header, includes it in the JSON response from `/ask`, and attaches it to structured logs. This makes a specific request easier to follow across API output and application logs.

A correlation ID is not distributed tracing. If the service later calls external services, OpenTelemetry trace/span IDs would provide richer parent-child timing and context.

## Observability choices

- **Structured logs:** one JSON object per event with timestamp, level, event, request ID, HTTP method/path/status, duration, and error type when relevant.
- **Metrics:** request totals by method, route template, and status; latency histogram; separate 4xx and 5xx counters.
- **Low-cardinality labels:** metric paths use FastAPI route templates where available rather than arbitrary IDs or query strings.
- **Error semantics:** validation errors are client errors (422), not internal server errors. Unhandled server failures are logged as errors.
- **Tradeoff:** in-process metrics are simple and quick to demonstrate, but a production deployment would need a scrape strategy, multi-worker aggregation considerations, retention, dashboards, and alerting.
- **Limitations:** mock support data and deterministic logic demonstrate the instrumentation contract, not real LLM quality or provider latency.

## Debugging narrative for the video

Use a real observation from your run. One reproducible case is the empty-question request: the endpoint handler does not execute because request validation rejects it first. The validation log, HTTP 422, response correlation ID, and 4xx metric together show where the request failed. Explain that this was handled as an expected client-input error rather than counted as a 5xx server failure.

Do not claim a measured performance improvement unless you actually measured one.
