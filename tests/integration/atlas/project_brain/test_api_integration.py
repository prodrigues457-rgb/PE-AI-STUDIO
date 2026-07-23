"""End-to-end API integration tests for Project Brain."""

from __future__ import annotations

from fastapi.testclient import TestClient

from atlas.project_brain.api import create_app
from atlas.project_brain.application.use_cases import (
    CreateProjectBrainUseCase,
    GetProjectBrainUseCase,
)
from atlas.project_brain.domain.ports.project_brain_repository import ProjectBrainRepository
from atlas.project_brain.infrastructure.repositories import InMemoryProjectBrainRepository
from shared.di import Container


def _client() -> TestClient:
    return TestClient(create_app())


def test_health_endpoint_integration() -> None:
    response = _client().get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_full_stack_post_get_persists_through_infrastructure() -> None:
    """HTTP -> FastAPI -> Use Case -> Domain -> InMemory Repository -> GET."""
    client = _client()
    create_response = client.post(
        "/api/v1/project-brains",
        json={
            "project_name": "Integration Tower",
            "client_name": "Integration Corp",
            "created_by": "architect-integration",
            "description": "Full stack validation",
        },
    )
    assert create_response.status_code == 201
    created = create_response.json()
    project_id = created["id"]
    assert created["project_name"] == "Integration Tower"
    assert created["description"] == "Full stack validation"
    assert created["workflow"]["current_stage"] == "knowledge"

    get_response = client.get(f"/api/v1/project-brains/{project_id}")
    assert get_response.status_code == 200
    loaded = get_response.json()
    assert loaded["id"] == project_id
    assert loaded["project_name"] == "Integration Tower"
    assert loaded["client_name"] == "Integration Corp"
    assert loaded["created_by"] == "architect-integration"


def test_dependency_injection_wires_repository_and_use_cases() -> None:
    app = create_app()
    container: Container = app.state.container
    repository = container.resolve(ProjectBrainRepository)  # type: ignore[type-abstract]
    assert isinstance(repository, InMemoryProjectBrainRepository)

    create_use_case = container.resolve(CreateProjectBrainUseCase)
    get_use_case = container.resolve(GetProjectBrainUseCase)
    assert create_use_case._repository is repository
    assert get_use_case._repository is repository


def test_repository_is_shared_across_http_requests_in_same_app() -> None:
    app = create_app()
    client = TestClient(app)
    first = client.post(
        "/api/v1/project-brains",
        json={
            "project_name": "Shared Repo A",
            "client_name": "Acme Corp",
            "created_by": "architect-001",
        },
    )
    second = client.post(
        "/api/v1/project-brains",
        json={
            "project_name": "Shared Repo B",
            "client_name": "Acme Corp",
            "created_by": "architect-002",
        },
    )
    assert first.status_code == 201
    assert second.status_code == 201
    assert first.json()["id"] != second.json()["id"]

    repository = app.state.container.resolve(ProjectBrainRepository)
    assert len(repository.list()) == 2


def test_openapi_and_swagger_are_available() -> None:
    client = _client()
    openapi = client.get("/openapi.json")
    assert openapi.status_code == 200
    schema = openapi.json()
    assert schema["info"]["title"] == "PE AI Studio — Project Brain API"
    assert "/health" in schema["paths"]
    assert "/api/v1/project-brains" in schema["paths"]

    docs = client.get("/docs")
    assert docs.status_code == 200
    assert "swagger" in docs.text.lower()

    redoc = client.get("/redoc")
    assert redoc.status_code == 200


def test_validation_errors_return_consistent_envelope() -> None:
    client = _client()
    missing_fields = client.post("/api/v1/project-brains", json={})
    assert missing_fields.status_code == 422
    body = missing_fields.json()
    assert body["error"] == "validation_error"
    assert body["message"]
    assert body["details"]

    not_found = client.get("/api/v1/project-brains/does-not-exist")
    assert not_found.status_code == 404
    assert not_found.json()["error"] == "not_found"
