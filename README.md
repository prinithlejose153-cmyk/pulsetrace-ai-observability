# PulseTrace 🔍

### Lightweight API Observability & Diagnostics Service

**Make API behaviour visible. Trace failures. Understand performance.**

PulseTrace is a Python-based API observability service built with FastAPI to make application behaviour easier to inspect, monitor and debug.

It demonstrates how structured JSON logging, request correlation, health monitoring and Prometheus-compatible metrics can work together to provide visibility into API operations.

The project focuses on capturing request-level diagnostic information, tracking service performance and making application failures easier to investigate.

---

 <p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/Prometheus-E6522C?style=for-the-badge&logo=prometheus&logoColor=white" alt="Prometheus" />
  <img src="https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" alt="Pytest" />
  <img src="https://img.shields.io/badge/JSON-000000?style=for-the-badge&logo=json&logoColor=white" alt="JSON" />
  <img src="https://img.shields.io/badge/HTTPX-4B8BBE?style=for-the-badge&logo=python&logoColor=white" alt="HTTPX" />
</p>


## ✨ Key Features

### 1. Structured JSON Logging

- Captures application events in a consistent, machine-readable format.
- Produces structured diagnostic information.
- Makes logs easier to inspect and process.

### 2. Request Correlation IDs

- Associates incoming requests with correlation identifiers.
- Connects request activity with corresponding diagnostic logs.
- Simplifies request-level troubleshooting.

### 3. Health Monitoring

- Exposes service health information.
- Supports basic operational monitoring.
- Helps identify service availability issues.

### 4. Request Metrics

Tracks important API behaviour, including:

- Total request counts.
- HTTP response statuses.
- Validation errors.
- Request latency histograms.

### 5. Prometheus-Compatible Metrics

- Exposes application metrics in a Prometheus-compatible format.
- Provides a foundation for integration with monitoring tools.
- Makes request performance and error behaviour easier to inspect.

### 6. Automated Testing

The project includes pytest coverage for:

- Health checks.
- Normal API behaviour.
- HTTP 422 validation responses.
- Request correlation IDs.
- Metrics collection and exposure.

---

## 🏗️ System Architecture

PulseTrace follows a lightweight observability workflow that captures request activity and exposes diagnostic information.

### High-level architecture

```mermaid
flowchart TD
    A["Incoming API Request"] --> B["FastAPI Application"]

    B --> C["Request Correlation"]
    C --> D["Request Processing"]

    D --> E["Response / Error Handling"]

    C --> F["Structured JSON Logging"]
    D --> G["Request Metrics"]
    E --> G

    F --> H["Application Diagnostics"]
    G --> I["Metrics Endpoint"]

    H --> J["Debugging & Troubleshooting"]
    I --> K["Prometheus-Compatible Monitoring"]
```

### Request lifecycle

1. An incoming request enters the FastAPI application.
2. Request correlation information is associated with the request.
3. Application activity and relevant errors are captured.
4. Structured logs provide traceable diagnostic information.
5. Request metrics capture response status, counts and latency.
6. Health and metrics endpoints expose operational information.

### Observability workflow

```mermaid
sequenceDiagram
    participant Client
    participant API as FastAPI
    participant Logger as Structured Logger
    participant Metrics as Metrics Collector
    participant Monitor as Monitoring Tool

    Client->>API: HTTP Request
    API->>API: Associate Correlation ID
    API->>Logger: Capture Request Context
    API->>Metrics: Record Request Activity
    API-->>Client: HTTP Response
    API->>Logger: Record Completion / Error
    API->>Metrics: Update Status and Latency
    Monitor->>API: Request Metrics
    API-->>Monitor: Prometheus-Compatible Metrics
```

---

## 🧰 Technology Stack

| Layer | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| API Architecture | REST, HTTP |
| Logging | Structured JSON Logging |
| Observability | Prometheus-Compatible Metrics |
| Testing | pytest |
| Development Tools | Git, GitHub |

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- pip
- Git

### 1. Clone the repository

```bash
git clone https://github.com/prinithlejose153-cmyk/pulsetrace-ai-observability.git

cd pulsetrace-ai-observability
```

### 2. Create a virtual environment

**Windows PowerShell**

```powershell
python -m venv .venv

.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv

source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip

pip install -r requirements.txt
```

### 4. Start the application

The repository contains the application code under `app/`.

Locate the Python file that defines the FastAPI application instance (`app = FastAPI(...)`) and use its module path with Uvicorn.

General command format:

```bash
uvicorn <module_path>:app --reload
```

Replace `<module_path>` with the actual module path in the repository.

The default local API address is:

```text
http://127.0.0.1:8000
```

Interactive API documentation, when enabled by the application:

```text
http://127.0.0.1:8000/docs
```

---

## 🧪 Testing

PulseTrace includes automated tests using pytest.

Run the test suite:

```bash
pytest -v
```

### Test coverage

| Test Area | Purpose |
|---|---|
| Health checks | Verify service availability |
| Valid requests | Validate normal API behaviour |
| HTTP 422 handling | Check validation-error responses |
| Correlation IDs | Verify request traceability |
| Metrics | Validate metric collection and exposure |

**Reported test result: 4 passing pytest tests.**

The test suite is located in:

```text
tests/
```

The reported result reflects the existing project documentation; it has not been freshly rerun as part of this README update.

---

## 📊 Observability Capabilities

PulseTrace focuses on making important API behaviours visible.

| Capability | What It Helps Investigate |
|---|---|
| Request counts | API traffic and request volume |
| HTTP status codes | Successful and failed requests |
| Validation errors | Invalid or malformed requests |
| Latency histograms | Request response-time behaviour |
| Correlation IDs | Request-level troubleshooting |
| Structured logs | Application events and failures |
| Health checks | Service availability |

### Why these metrics matter

**Request volume**

Understand how frequently an API is being accessed.

**HTTP response statuses**

Identify successful responses and application failures.

**Validation errors**

Investigate malformed or invalid requests.

**Latency histograms**

Understand response-time distribution and identify potential performance issues.

**Correlation IDs**

Trace an individual request through its associated diagnostic information.

**Structured logs**

Inspect application events in a consistent format.

---

## 🔍 Engineering Focus

PulseTrace explores a practical backend engineering question:

> When an API request fails, can we understand what happened without guessing?

The project demonstrates several useful engineering concepts:

- Request lifecycle instrumentation.
- Middleware-oriented observability.
- Structured application logging.
- Request correlation and traceability.
- Metrics collection.
- Health monitoring.
- API validation and error handling.
- Automated testing of operational behaviour.

The objective is to make application behaviour observable, debugging reproducible and service health easier to understand.

---

## 📈 Potential Future Improvements

The following are potential extensions, not claims about the current implementation.

- [ ] Persistent storage for observability events.
- [ ] Distributed tracing across multiple services.
- [ ] Dashboard-based visualization of latency and error trends.
- [ ] Alerting for abnormal error rates.
- [ ] Containerized deployment.
- [ ] Integration with Grafana and Prometheus monitoring infrastructure.
- [ ] Additional integration and load testing.
- [ ] Configurable log-retention policies.

---

## 📂 Repository Structure

```text
pulsetrace-ai-observability/
│
├── app/
│   └── ...
│
├── tests/
│   └── ...
│
├── .gitignore
├── README.md
└── requirements.txt
```

### Main directories

| Directory | Responsibility |
|---|---|
| `app/` | FastAPI application and observability implementation |
| `tests/` | Automated application tests |

---

## 👨‍💻 Author

**Lejose Prinith**

Python Backend Engineer | Applied AI Engineer

Interested in backend engineering, API development, observability, intelligent automation and reliable software systems.

- **GitHub:** [prinithlejose153-cmyk](https://github.com/prinithlejose153-cmyk)
- **LinkedIn:** [Lejose Prinith](https://linkedin.com/in/lejose-prinith)
- **Email:** [prinithlejose.153@gmail.com](mailto:prinithlejose.153@gmail.com)

---

<p align="center">
  <strong>Build observable systems. Trace every request. Engineer for reliability.</strong>
</p>
