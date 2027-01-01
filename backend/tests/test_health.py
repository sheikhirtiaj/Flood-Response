"""Smoke tests for the initial API contract."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_returns_api_welcome() -> None:
    response = client.get("/")

    assert response.status_code == 200
    payload = response.json()
    assert payload["message"] == "Flood-Response API is running."
    assert payload["docs"] == "/docs"


def test_health_endpoint_returns_ok() -> None:
    response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "service": "flood-response-api",
        "version": "0.1.0",
    }


def test_system_info_does_not_expose_secrets() -> None:
    response = client.get("/api/v1/system/info")

    assert response.status_code == 200
    payload = response.json()
    assert payload["name"] == "Flood-Response API"
    assert payload["version"] == "0.1.0"
    assert "password" not in payload
    assert "database_url" not in payload
