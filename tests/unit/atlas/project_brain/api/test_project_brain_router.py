"""Project Brain REST endpoint tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from atlas.project_brain.api import create_app


def _client() -> TestClient:
    return TestClient(create_app())


def test_post_project_brain_creates_resource() -> None:
    client = _client()
    response = client.post(
        "/api/v1/project-brains",
        json={
            "project_name": "Harbor Tower",
            "client_name": "Acme Corp",
            "created_by": "architect-001",
        },
    )
    assert response.status_code == 201
    body = response.json()
    assert body["project_name"] == "Harbor Tower"
    assert body["client_name"] == "Acme Corp"
    assert body["created_by"] == "architect-001"
    assert body["status"]
    assert body["workflow"]["current_stage"] == "knowledge"
    assert body["documents"] == []
    project_id = body["id"]
    assert project_id

    get_response = client.get(f"/api/v1/project-brains/{project_id}")
    assert get_response.status_code == 200
    assert get_response.json()["id"] == project_id


def test_get_project_brain_returns_404_when_missing() -> None:
    client = _client()
    response = client.get("/api/v1/project-brains/00000000-0000-0000-0000-000000000099")
    assert response.status_code == 404
    body = response.json()
    assert body["error"] == "not_found"
    assert "message" in body


def test_post_project_brain_returns_422_for_invalid_payload() -> None:
    client = _client()
    response = client.post(
        "/api/v1/project-brains",
        json={"project_name": "", "client_name": "Acme Corp", "created_by": "architect-001"},
    )
    assert response.status_code == 422
    body = response.json()
    assert body["error"] == "validation_error"
    assert body["details"]


def test_post_project_brain_returns_400_for_domain_validation() -> None:
    client = _client()
    response = client.post(
        "/api/v1/project-brains",
        json={"project_name": "   ", "client_name": "Acme Corp", "created_by": "architect-001"},
    )
    assert response.status_code == 400
    body = response.json()
    assert body["error"] == "bad_request"
    assert "project_name" in body["message"]


def test_openapi_documents_project_brain_endpoints() -> None:
    client = _client()
    schema = client.get("/openapi.json").json()
    assert "/api/v1/project-brains" in schema["paths"]
    assert "post" in schema["paths"]["/api/v1/project-brains"]
    assert "/api/v1/project-brains/{project_id}" in schema["paths"]
    assert "get" in schema["paths"]["/api/v1/project-brains/{project_id}"]
    post_schema = schema["paths"]["/api/v1/project-brains"]["post"]
    response_ref = post_schema["responses"]["201"]["content"]["application/json"]["schema"]["$ref"]
    assert response_ref.endswith("ProjectBrainResponse")


def test_error_response_schema_in_openapi() -> None:
    client = _client()
    schema = client.get("/openapi.json").json()
    assert "ErrorResponse" in schema["components"]["schemas"]
