"""Integration tests for health endpoints."""

from __future__ import annotations

from fastapi.testclient import TestClient


def test_live_endpoint_returns_standard_envelope(client: TestClient) -> None:
    response = client.get("/api/v1/system/health/live")

    assert response.status_code == 200
    body = response.json()
    assert body["code"] == "OK"
    assert body["data"]["status"] == "ok"
    assert body["meta"]["module"] == "system.health"
    assert "X-Trace-Id" in response.headers
    assert "X-Request-Id" in response.headers


def test_ready_endpoint_reports_database_and_redis_status(client: TestClient) -> None:
    response = client.get("/api/v1/system/health/ready")

    assert response.status_code == 200
    body = response.json()
    assert body["code"] == "OK"
    assert "database" in body["data"]["checks"]
    assert "redis" in body["data"]["checks"]
