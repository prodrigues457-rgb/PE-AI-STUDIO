"""API integration tests with SQLite-backed persistence."""

from __future__ import annotations

import os
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from atlas.project_brain.api import create_app
from atlas.project_brain.domain.ports.project_brain_repository import ProjectBrainRepository
from atlas.project_brain.infrastructure.repositories.sqlite_project_brain_repository import (
    SqliteProjectBrainRepository,
)


def test_api_post_get_survives_new_app_instance_with_sqlite(tmp_path: Path) -> None:
    """POST with SQLite adapter, then GET from a fresh app using the same database file."""
    database_path = tmp_path / "api_persistence.db"
    env = {
        "PE_REPOSITORY_ADAPTER": "sqlite",
        "SQLITE_DATABASE_PATH": str(database_path),
    }
    original = {key: os.environ.get(key) for key in env}
    try:
        os.environ.update(env)
        create_client = TestClient(create_app())
        create_response = create_client.post(
            "/api/v1/project-brains",
            json={
                "project_name": "Persistent Tower",
                "client_name": "Persistence Corp",
                "created_by": "architect-persist",
                "description": "SQLite persistence validation",
            },
        )
        assert create_response.status_code == 201
        project_id = create_response.json()["id"]

        get_client = TestClient(create_app())
        get_response = get_client.get(f"/api/v1/project-brains/{project_id}")
        assert get_response.status_code == 200
        loaded = get_response.json()
        assert loaded["project_name"] == "Persistent Tower"
        assert loaded["description"] == "SQLite persistence validation"
    finally:
        for key, value in original.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value


def test_create_app_uses_sqlite_when_configured(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    database_path = tmp_path / "configured.db"
    monkeypatch.setenv("PE_REPOSITORY_ADAPTER", "sqlite")
    monkeypatch.setenv("SQLITE_DATABASE_PATH", str(database_path))

    app = create_app()
    repository = app.state.container.resolve(ProjectBrainRepository)
    assert isinstance(repository, SqliteProjectBrainRepository)
