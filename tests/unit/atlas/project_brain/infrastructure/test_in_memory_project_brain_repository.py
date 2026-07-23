"""In-memory repository adapter tests."""

from __future__ import annotations

from atlas.project_brain.domain.entities.project_brain import ProjectBrain
from atlas.project_brain.domain.value_objects.client_reference import ClientReference
from atlas.project_brain.infrastructure.repositories.in_memory_project_brain_repository import (
    InMemoryProjectBrainRepository,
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


def test_save_and_get_by_id_preserve_aggregate_identity() -> None:
    repository = InMemoryProjectBrainRepository()
    project = _build_project()

    repository.save(project)
    loaded = repository.get_by_id(project.id)

    assert loaded is project
    assert loaded is not None
    assert loaded.id == project.id
    assert loaded.identity.name == "Harbor Tower"


def test_exists_returns_false_for_unknown_project() -> None:
    repository = InMemoryProjectBrainRepository()

    assert repository.exists(new_project_id()) is False


def test_exists_returns_true_after_save() -> None:
    repository = InMemoryProjectBrainRepository()
    project = _build_project()

    repository.save(project)

    assert repository.exists(project.id) is True


def test_delete_removes_aggregate() -> None:
    repository = InMemoryProjectBrainRepository()
    project = _build_project()
    repository.save(project)

    repository.delete(project.id)

    assert repository.exists(project.id) is False
    assert repository.get_by_id(project.id) is None


def test_delete_is_idempotent_for_missing_project() -> None:
    repository = InMemoryProjectBrainRepository()

    repository.delete(new_project_id())


def test_list_returns_all_persisted_aggregates() -> None:
    repository = InMemoryProjectBrainRepository()
    first = _build_project(project_name="Alpha")
    second = _build_project(project_name="Beta")
    repository.save(first)
    repository.save(second)

    aggregates = repository.list()

    assert len(aggregates) == 2
    assert {aggregate.id for aggregate in aggregates} == {first.id, second.id}


def test_save_overwrites_existing_aggregate_for_same_id() -> None:
    repository = InMemoryProjectBrainRepository()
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
    assert loaded is replacement
    assert loaded is not None
    assert loaded.identity.name == "Replacement"
