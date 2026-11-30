"""Automated Unit & Metrics Tests for the Order Microservice."""

from fastapi.testclient import TestClient

from service import app

client = TestClient(app)


def test_health_probe():
    resp = client.get("/health")
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "healthy"
    assert "uptime_seconds" in data


def test_list_and_create_orders():
    initial = client.get("/api/orders")
    assert initial.status_code == 200
    base_count = initial.json()["count"]

    created = client.post(
        "/api/orders",
        json={"customer": "Globex Ltd", "amount": 499.99, "status": "Confirmed"},
    )
    assert created.status_code == 201
    assert created.json()["customer"] == "Globex Ltd"

    after = client.get("/api/orders")
    assert after.json()["count"] == base_count + 1


def test_prometheus_metrics_endpoint():
    client.get("/health")
    resp = client.get("/metrics")
    assert resp.status_code == 200
    assert "text/plain" in resp.headers["content-type"]
    body = resp.text
    assert "http_requests_total" in body
    assert "orders_created_total" in body
    assert "service_uptime_seconds" in body
