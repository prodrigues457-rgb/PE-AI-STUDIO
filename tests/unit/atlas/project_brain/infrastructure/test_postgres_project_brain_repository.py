"""PostgreSQL adapter tests (optional — requires running database)."""

from __future__ import annotations

import os

import pytest

from atlas.project_brain.domain.entities.project_brain import ProjectBrain
from atlas.project_brain.domain.value_objects.client_reference import ClientReference
from atlas.project_brain.infrastructure.repositories.postgres_project_brain_repository import (
    PostgresProjectBrainRepository,
)
from shared.domain.types import new_actor_id, new_project_id


def _build_project() -> ProjectBrain:
    project = ProjectBrain.create(
        project_name="Postgres Tower",
        client=ClientReference(name="Acme Corp"),
        created_by=new_actor_id(),
        project_id=new_project_id(),
    )
    project.pull_events()
    return project


def test_postgres_adapter_requires_database_url() -> None:
    original = os.environ.pop("DATABASE_URL", None)
    try:
        with pytest.raises(ValueError, match="DATABASE_URL"):
            PostgresProjectBrainRepository()
    finally:
        if original is not None:
            os.environ["DATABASE_URL"] = original


@pytest.mark.postgres
def test_postgres_port_contract_save_and_get_round_trip() -> None:
    if not os.environ.get("DATABASE_URL"):
        pytest.skip("DATABASE_URL not set")
    repository = PostgresProjectBrainRepository()
    project = _build_project()
    repository.save(project)
    loaded = repository.get_by_id(project.id)
    assert loaded is not None
    assert loaded.identity.name == project.identity.name
