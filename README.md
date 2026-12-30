# PulseTrace 🔍

### API Observability & Diagnostics Service

**Trace every request. Understand every failure. Make backend behaviour observable.**

PulseTrace is a lightweight Python-based observability service built with FastAPI to demonstrate practical backend monitoring, structured logging, request tracing, and performance diagnostics.

It captures application behaviour through structured JSON logs, request correlation IDs, health checks, and Prometheus-compatible metrics — helping developers investigate API failures and understand service performance.

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge\&logo=fastapi\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge\&logo=pytest\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/Prometheus-Compatible-E6522C?style=for-the-badge&logo=prometheus&logoColor=white](https://img.shields.io/badge/Prometheus-Compatible-E6522C?style=for-the-badge\&logo=prometheus\&logoColor=white)" />
\</p>

---

## 📌 Project Overview

Modern backend applications generate large amounts of operational information. When an API request fails, developers need more than an error message — they need enough context to understand what happened.

PulseTrace explores this problem through a small, modular observability service.

It focuses on three engineering concerns:

- **Traceability:** Associate requests with structured diagnostic information.
- **Performance visibility:** Capture request counts, response statuses, and latency.
- **Reliability:** Expose health information and validate application behaviour through automated tests.

The goal is to make backend failures easier to reproduce, investigate, and understand.

---

## ✨ Key Features

### 1. Structured Logging

- Produces structured JSON log records.
- Captures application events in a machine-readable format.
- Makes diagnostic information easier to inspect and process.

### 2. Request Correlation

- Associates requests with correlation IDs.
- Helps connect individual requests with their corresponding diagnostic logs.
- Simplifies request-level troubleshooting.

### 3. Application Metrics

Tracks important API-level measurements:

- Total request counts.
- HTTP response status codes.
- Request validation errors.
- Request latency histograms.

### 4. Health Monitoring

- Provides health-check functionality.
- Makes application availability easier to verify.
- Supports basic operational diagnostics.

### 5. Prometheus-Compatible Metrics

- Exposes application metrics through a compatible metrics endpoint.
- Provides a foundation for integration with monitoring and visualization tools.

### 6. Automated Testing

- Uses pytest for application testing.
- Covers successful requests and error handling.
- Validates correlation IDs and metrics behaviour.

---

## 🏗️ System Architecture

PulseTrace follows a lightweight request-observability workflow.

```mermaid
flowchart TD
    A["Incoming API Request"] --> B["FastAPI Application"]

    B --> C["Request Correlation"]
    C --> D["Request Processing"]

    D --> E["Response Handling"]

    C --> F["Structured JSON Logging"]
    D --> G["Metrics Collection"]
    E --> G

    F --> H["Diagnostic Logs"]
    G --> I["Prometheus-Compatible Metrics"]

    H --> J["Troubleshooting"]
    I --> K["Performance Monitoring"]
```

### Request Lifecycle

1. A client sends an HTTP request to the FastAPI application.
2. Request correlation information is associated with the request.
3. The application processes the request.
4. Structured logs capture relevant application activity.
5. Metrics record request counts, response statuses, validation errors, and latency.
6. Health and metrics endpoints expose operational information.
7. Developers can use the collected information to investigate failures and performance issues.

---

## 🧰 Technology Stack

| Category             | Technologies            |
| -------------------- | ----------------------- |
| Programming Language | Python                  |
| Backend Framework    | FastAPI                 |
| ASGI Server          | Uvicorn                 |
| Metrics              | Prometheus Client       |
| Logging              | Structured JSON Logging |
| Testing              | Pytest, HTTPX           |
| API                  | REST, HTTP              |
| Version Control      | Git, GitHub             |

### Dependencies

The project uses:

- `fastapi` — API framework.
- `uvicorn` — ASGI application server.
- `prometheus-client` — Metrics instrumentation.
- `pytest` — Automated testing.
- `httpx` — HTTP client for API testing.

---

## 📂 Project Structure

```text
pulsetrace-ai-observability/
│
├── app/
│   └── Application source code
│
├── tests/
│   └── Automated test suite
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or later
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

### 4. Run the application

Start the FastAPI application using the actual application module:

```bash
uvicorn <application_module>:app --reload
```

Replace `<application_module>` with the Python module containing the FastAPI `app` instance.

Once running, the application can be accessed locally:

| Resource     | URL                                                        |
| ------------ | ---------------------------------------------------------- |
| API Base URL | [http://127.0.0.1:8000](http://127.0.0.1:8000)             |
| Swagger UI   | [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)   |
| ReDoc        | [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc) |

---

## 📊 Observability Capabilities

| Metric / Capability | Engineering Purpose                         |
| ------------------- | ------------------------------------------- |
| Request Count       | Understand API traffic volume               |
| HTTP Status Codes   | Identify successful and failed requests     |
| Validation Errors   | Investigate malformed requests              |
| Latency Histograms  | Understand response-time behaviour          |
| Correlation IDs     | Trace individual requests                   |
| Structured Logs     | Investigate application events and failures |
| Health Checks       | Verify service availability                 |

These capabilities provide the foundation for understanding how an API behaves during normal operation and when errors occur.

---

## 🧪 Testing & Quality Assurance

PulseTrace includes automated tests written using pytest and HTTPX.

Run the test suite:

```bash
pytest -v
```

### Test Coverage

| Test Scenario     | What It Validates               |
| ----------------- | ------------------------------- |
| Health Check      | Application availability        |
| Valid Request     | Successful request processing   |
| HTTP 422 Handling | Validation-error behaviour      |
| Correlation IDs   | Request traceability            |
| Metrics           | Metrics collection and exposure |

**Reported result: 4 passing pytest tests.**

The test suite focuses on important request-handling and observability behaviours rather than relying only on manual verification.

---

## 🖥️ Screenshots & Demonstration

The following screenshots can showcase the application once captured from a running instance.

Recommended screenshots:

| Screenshot        | What to demonstrate                          |
| ----------------- | -------------------------------------------- |
| API Documentation | FastAPI Swagger interface                    |
| Health Check      | Successful health response                   |
| Structured Logs   | JSON log output with correlation information |
| Metrics Endpoint  | Exposed application metrics                  |

Suggested asset structure:

```text
assets/
└── screenshots/
    ├── swagger-docs.png
    ├── health-check.png
    ├── structured-logs.png
    └── metrics-output.png
```

Add the screenshots to this README after saving them in the repository.

---

## 💡 Engineering Concepts Demonstrated

PulseTrace demonstrates practical backend engineering concepts:

- REST API development using FastAPI.
- Request lifecycle instrumentation.
- Structured application logging.
- Request correlation and traceability.
- HTTP error and validation handling.
- Metrics collection and monitoring.
- Automated API testing.
- Debugging and observability fundamentals.

### Design Philosophy

A reliable backend is not simply one that returns successful responses.

It should also make failures understandable.

PulseTrace explores how structured logs, request correlation, and metrics can provide the diagnostic context needed to investigate application behaviour.

---

## 🔮 Future Roadmap

Potential enhancements:

- [ ] Persistent storage for observability events.
- [ ] Interactive metrics dashboard.
- [ ] Distributed tracing across multiple services.
- [ ] Configurable alerting for abnormal error rates.
- [ ] Docker-based deployment.
- [ ] Integration with Grafana and Prometheus.
- [ ] Expanded integration and performance testing.

These are planned extensions rather than features currently claimed as implemented.

---

## 👨‍💻 Author

**Lejose Prinith**

Python Backend Engineer | Applied AI Engineer

Interested in backend systems, API engineering, applied AI, and reliable software development.

\<p>
&#x20; \<a href="[https://github.com/prinithlejose153-cmyk](https://github.com/prinithlejose153-cmyk)">
&#x20;   \<img src="[https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white](https://img.shields.io/badge/GitHub-181717?style=for-the-badge\&logo=github\&logoColor=white)" />
&#x20; \</a>
&#x20; \<a href="[https://linkedin.com/in/lejose-prinith](https://linkedin.com/in/lejose-prinith)">
&#x20;   \<img src="[https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge\&logo=linkedin\&logoColor=white)" />
&#x20; \</a>
&#x20; \<a href="mailto\:prinithlejose.153\@gmail.com">
&#x20;   \<img src="[https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white](https://img.shields.io/badge/Email-EA4335?style=for-the-badge\&logo=gmail\&logoColor=white)" />
&#x20; \</a>
\</p>

---

\<p align="center">   \<b>Build observable systems. Debug with evidence. Engineer for reliability.\</b> \</p>
