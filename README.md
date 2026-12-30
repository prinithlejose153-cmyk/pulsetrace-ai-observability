# PulseTrace 🔍
### Lightweight API Observability & Diagnostics Service

**Make API behaviour visible. Trace failures. Understand performance.**

PulseTrace is a Python-based API observability service designed to make application behaviour easier to inspect and debug.

Built with FastAPI, it focuses on structured logging, request correlation, health monitoring, and Prometheus-compatible metrics — providing a foundation for diagnosing API failures and understanding service performance.

---

## ✨ Key Features

- **Structured JSON Logging:** Capture application events in a consistent, machine-readable format.
- **Request Correlation IDs:** Associate requests with their corresponding logs to simplify troubleshooting.
- **Health Checks:** Expose service health information for operational monitoring.
- **Metrics Collection:** Track request counts, HTTP response statuses, validation errors, and latency histograms.
- **Prometheus-Compatible Metrics:** Make application metrics accessible to compatible monitoring tools.
- **Automated Testing:** Validate API behaviour, error handling, correlation IDs, and metrics using pytest.

---

## 🏗️ Architecture

PulseTrace follows a lightweight API observability workflow.

```mermaid
flowchart TD
    A[Incoming API Request] --> B[FastAPI Application]
    B --> C[Request Correlation]
    C --> D[Request Processing]
    D --> E[Response / Error Handling]

    C --> F[Structured JSON Logging]
    D --> G[Request Metrics]
    E --> G

    F --> H[Application Diagnostics]
    G --> I[Metrics Endpoint]
    H --> J[Debugging & Troubleshooting]
    I --> K[Prometheus-Compatible Monitoring]
```

### Request lifecycle

1. An incoming request enters the FastAPI application.
2. Request correlation information is associated with the request.
3. Application activity and relevant errors are captured.
4. Structured logs provide traceable diagnostic information.
5. Request metrics capture response status, counts, and latency.
6. Health and metrics endpoints expose operational information.

---

## 🧰 Technology Stack

| Layer | Technologies |
|---|---|
| Backend | Python, FastAPI |
| API | REST, HTTP |
| Logging | Structured JSON Logging |
| Observability | Prometheus-compatible Metrics |
| Testing | pytest |
| Development | Git, GitHub |

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- pip
- Git

### 1. Clone the repository

```bash
git clone <YOUR_PULSETRACE_REPOSITORY_URL>
cd <YOUR_REPOSITORY_DIRECTORY>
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
pip install -r requirements.txt
```

### 4. Start the application

Use the actual FastAPI application module in your repository:

```bash
uvicorn <module_name>:app --reload
```

The application will be available at:

- API: `http://127.0.0.1:8000`
- Interactive API documentation: `http://127.0.0.1:8000/docs`

---

## 🧪 Testing

PulseTrace includes automated tests for important application behaviours.

Run the test suite:

```bash
pytest -v
```

The current test suite covers:

| Test Area | Purpose |
|---|---|
| Health checks | Verify service availability |
| Valid requests | Validate normal API behaviour |
| HTTP 422 handling | Check validation-error responses |
| Correlation IDs | Verify request traceability |
| Metrics | Validate metric collection and exposure |

**Current reported test result:** 4 passing pytest tests.

---

## 📊 Observability Capabilities

| Capability | What it helps investigate |
|---|---|
| Request counts | API traffic and request volume |
| HTTP status codes | Successful and failed requests |
| Validation errors | Invalid or malformed requests |
| Latency histograms | Request response-time behaviour |
| Correlation IDs | Request-level troubleshooting |
| Structured logs | Application events and failures |

---

## 🖼️ Screenshots & Demonstration

Add screenshots from your actual running application here.

Suggested repository structure:

```text
assets/
└── screenshots/
    ├── api-docs.png
    ├── health-check.png
    ├── metrics-output.png
    └── structured-logs.png
```

When these screenshots are available, embed them below:

```markdown
![API Documentation](assets/screenshots/api-docs.png)

![Health Check](assets/screenshots/health-check.png)

![Metrics Output](assets/screenshots/metrics-output.png)

![Structured Logs](assets/screenshots/structured-logs.png)
```

---

## 🔮 Future Improvements

Potential extensions for PulseTrace:

- Persistent storage for observability events.
- Distributed tracing across multiple services.
- Dashboard-based visualization of latency and error trends.
- Alerting for abnormal error rates.
- Containerized deployment and monitoring integrations.

These are potential enhancements, not claims about the current implementation.

---

## 🎯 Engineering Focus

PulseTrace explores a practical engineering question:

> When an API request fails, can we understand what happened without guessing?

The project focuses on making application behaviour observable, debugging reproducible, and service health easier to understand.

---

## 👨‍💻 Author

**Lejose Prinith**

Python Backend Engineer | Applied AI Engineer

- GitHub: [@prinithlejose153-cmyk](https://github.com/prinithlejose153-cmyk)
- LinkedIn: [Lejose Prinith](https://linkedin.com/in/lejose-prinith)
- Email: [prinithlejose.153@gmail.com](mailto:prinithlejose.153@gmail.com)

---

*Built to explore reliable backend engineering, observability, and practical debugging.*
