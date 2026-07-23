"""Parametrized port contract tests for Project Brain repository adapters."""

from __future__ import annotations

from pathlib import Path

import pytest

from atlas.project_brain.domain.entities.project_brain import ProjectBrain
from atlas.project_brain.domain.ports.project_brain_repository import ProjectBrainRepository
from atlas.project_brain.domain.value_objects.client_reference import ClientReference
from atlas.project_brain.infrastructure.repositories.in_memory_project_brain_repository import (
    InMemoryProjectBrainRepository,
)
from atlas.project_brain.infrastructure.repositories.sqlite_project_brain_repository import (
    SqliteProjectBrainRepository,
)
from shared.domain.types import new_actor_id, new_project_id


def _build_project(*, project_name: str = "Harbor Tower") -> ProjectBrain:
    project = ProjectBrain.create(
        project_name=project_name,
        client=ClientReference(name="Acme Corp"),
        created_by=new_actor_id(),
        project_id=new_project_id(),
    )
    project.pull_events()
    return project


@pytest.fixture(params=["in-memory", "sqlite"])
def repository(request: pytest.FixtureRequest, tmp_path: Path) -> ProjectBrainRepository:
    if request.param == "in-memory":
        return InMemoryProjectBrainRepository()
    return SqliteProjectBrainRepository(database_path=tmp_path / f"{request.param}.db")


def test_port_contract_save_and_get_round_trip(repository: ProjectBrainRepository) -> None:
    project = _build_project()

    repository.save(project)
    loaded = repository.get_by_id(project.id)

    assert loaded is not None
    assert loaded.id == project.id
    assert loaded.identity.name == project.identity.name


def test_port_contract_get_returns_none_when_missing(repository: ProjectBrainRepository) -> None:
    assert repository.get_by_id(new_project_id()) is None


def test_port_contract_exists(repository: ProjectBrainRepository) -> None:
    project = _build_project()

    assert repository.exists(project.id) is False
    repository.save(project)
    assert repository.exists(project.id) is True


def test_port_contract_list(repository: ProjectBrainRepository) -> None:
    first = _build_project(project_name="Alpha")
    second = _build_project(project_name="Beta")
    repository.save(first)
    repository.save(second)

    aggregates = repository.list()

    assert len(aggregates) == 2
    assert {aggregate.id for aggregate in aggregates} == {first.id, second.id}


def test_port_contract_delete(repository: ProjectBrainRepository) -> None:
    project = _build_project()
    repository.save(project)

    repository.delete(project.id)

    assert repository.exists(project.id) is False
    assert repository.get_by_id(project.id) is None


def test_port_contract_delete_is_idempotent(repository: ProjectBrainRepository) -> None:
    repository.delete(new_project_id())


def test_port_contract_save_overwrites_existing_id(repository: ProjectBrainRepository) -> None:
    project_id = new_project_id()
    original = ProjectBrain.create(
        project_name="Original",
        client=ClientReference(name="Acme Corp"),
        created_by=new_actor_id(),
        project_id=project_id,
    )
    original.pull_events()
    replacement = ProjectBrain.create(
        project_name="Replacement",
        client=ClientReference(name="Acme Corp"),
        created_by=new_actor_id(),
        project_id=project_id,
    )
    replacement.pull_events()

    repository.save(original)
    repository.save(replacement)

    loaded = repository.get_by_id(project_id)
    assert loaded is not None
    assert loaded.identity.name == "Replacement"


def test_sqlite_persistence_survives_new_repository_instance(tmp_path: Path) -> None:
    database_path = tmp_path / "survival.db"
    project = _build_project()
    SqliteProjectBrainRepository(database_path=database_path).save(project)

    reloaded = SqliteProjectBrainRepository(database_path=database_path).get_by_id(project.id)

    assert reloaded is not None
    assert reloaded.identity.name == project.identity.name
