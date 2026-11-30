"""
Observable Order-Processing Microservice (FastAPI + Prometheus Metrics)
Exposes:
  - GET /health
  - GET /api/orders & POST /api/orders
  - GET /metrics (Prometheus text exposition format)
"""

from datetime import datetime, timezone
import os
import time
from typing import Literal

from fastapi import FastAPI, Request, Response, status
from pydantic import BaseModel, Field

START_TIME = time.monotonic()

METRICS_STATE = {
    "requests_total": 0,
    "errors_total": 0,
    "orders_created_total": 0,
    "latency_seconds_sum": 0.0,
}

ORDERS_STORE: list[dict] = [
    {
        "order_id": "ORD-1001",
        "customer": "Acme Corp",
        "amount": 249.50,
        "status": "Confirmed",
        "created_at": "2026-11-30T10:00:00+00:00",
    }
]


class OrderCreate(BaseModel):
    customer: str = Field(..., min_length=1, max_length=100)
    amount: float = Field(..., gt=0)
    status: Literal["Pending", "Confirmed", "Shipped"] = "Confirmed"


app = FastAPI(
    title="Cloud Order Microservice",
    description="Observable FastAPI microservice with Prometheus /metrics instrumentation.",
    version="1.0.0",
)


@app.middleware("http")
async def prometheus_metrics_middleware(request: Request, call_next):
    """Track total requests, errors, and cumulative request latency."""
    t0 = time.perf_counter()
    response = await call_next(request)
    elapsed = time.perf_counter() - t0

    if request.url.path != "/metrics":
        METRICS_STATE["requests_total"] += 1
        METRICS_STATE["latency_seconds_sum"] += elapsed
        if response.status_code >= 500:
            METRICS_STATE["errors_total"] += 1
    return response


@app.get("/health", tags=["Health"])
def health_check() -> dict:
    """Kubernetes liveness and readiness probe endpoint."""
    return {
        "status": "healthy",
        "service": os.environ.get("SERVICE_NAME", "order-microservice"),
        "environment": os.environ.get("APP_ENV", "production"),
        "uptime_seconds": round(time.monotonic() - START_TIME, 2),
    }


@app.get("/api/orders", tags=["Orders"])
def list_orders() -> dict:
    """Return all processed orders."""
    return {"count": len(ORDERS_STORE), "orders": ORDERS_STORE}


@app.post("/api/orders", status_code=status.HTTP_201_CREATED, tags=["Orders"])
def create_order(payload: OrderCreate) -> dict:
    """Create a new order and increment Prometheus order counter."""
    order = {
        "order_id": f"ORD-{1001 + len(ORDERS_STORE)}",
        "customer": payload.customer.strip(),
        "amount": round(payload.amount, 2),
        "status": payload.status,
        "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }
    ORDERS_STORE.append(order)
    METRICS_STATE["orders_created_total"] += 1
    return order


@app.get("/metrics", include_in_schema=False)
def prometheus_metrics() -> Response:
    """Expose Prometheus-compatible metrics."""
    uptime = time.monotonic() - START_TIME
    lines = [
        "# HELP http_requests_total Total HTTP requests processed",
        "# TYPE http_requests_total counter",
        f"http_requests_total {METRICS_STATE['requests_total']}",
        "# HELP http_errors_total Total 5xx HTTP errors",
        "# TYPE http_errors_total counter",
        f"http_errors_total {METRICS_STATE['errors_total']}",
        "# HELP orders_created_total Total orders created via API",
        "# TYPE orders_created_total counter",
        f"orders_created_total {METRICS_STATE['orders_created_total']}",
        "# HELP http_request_duration_seconds_sum Cumulative request latency in seconds",
        "# TYPE http_request_duration_seconds_sum counter",
        f"http_request_duration_seconds_sum {METRICS_STATE['latency_seconds_sum']:.6f}",
        "# HELP service_uptime_seconds Microservice uptime in seconds",
        "# TYPE service_uptime_seconds gauge",
        f"service_uptime_seconds {uptime:.2f}",
    ]
    return Response(content="\n".join(lines) + "\n", media_type="text/plain; version=0.0.4")
