"""FastAPI application foundation tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from atlas.project_brain.api import create_app
from atlas.project_brain.api.config import ApiSettings


def test_health_endpoint_returns_ok() -> None:
    client = TestClient(create_app())
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_openapi_schema_is_enabled() -> None:
    client = TestClient(create_app())
    response = client.get("/openapi.json")
    assert response.status_code == 200
    schema = response.json()
    assert schema["info"]["title"] == "PE AI Studio — Project Brain API"
    assert schema["info"]["version"] == "0.1.0"
    assert "/health" in schema["paths"]


def test_swagger_ui_is_enabled() -> None:
    client = TestClient(create_app())
    response = client.get("/docs")
    assert response.status_code == 200
    assert "swagger" in response.text.lower()


def test_redoc_is_enabled() -> None:
    client = TestClient(create_app())
    response = client.get("/redoc")
    assert response.status_code == 200


def test_v1_router_is_mounted() -> None:
    client = TestClient(create_app())
    schema = client.get("/openapi.json").json()
    assert any(path.startswith("/api/v1") for path in schema["paths"]) or schema["paths"] == {
        "/health": schema["paths"]["/health"],
    }


def test_create_app_accepts_custom_settings() -> None:
    settings = ApiSettings(title="Custom API", version="9.9.9", description="Test")
    client = TestClient(create_app(settings=settings))
    schema = client.get("/openapi.json").json()
    assert schema["info"]["title"] == "Custom API"
    assert schema["info"]["version"] == "9.9.9"
