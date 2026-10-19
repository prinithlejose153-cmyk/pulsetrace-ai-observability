from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_successful_support_summary_has_request_id():
    response = client.post(
        "/ask",
        json={"question": "Summarize open support tickets"},
        headers={"X-Request-ID": "test-request-123"},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["request_id"] == "test-request-123"
    assert body["action"] == "support_ticket_summary"
    assert body["metadata"]["open_tickets"] == 3
    assert response.headers["X-Request-ID"] == "test-request-123"


def test_empty_question_is_rejected_and_correlated():
    response = client.post(
        "/ask",
        json={"question": ""},
        headers={"X-Request-ID": "test-invalid-456"},
    )
    assert response.status_code == 422
    assert response.json()["request_id"] == "test-invalid-456"
    assert response.headers["X-Request-ID"] == "test-invalid-456"


def test_metrics_endpoint_exposes_request_metrics():
    client.get("/health")
    response = client.get("/metrics")
    assert response.status_code == 200
    assert "pulsetrace_http_requests_total" in response.text
    assert "pulsetrace_http_request_duration_seconds" in response.text
