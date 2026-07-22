"""Fixtures for Project Brain application layer tests."""

from __future__ import annotations

from atlas.project_brain.domain.entities.project_brain import ProjectBrain
from atlas.project_brain.domain.value_objects.client_reference import ClientReference
from shared.domain.types import new_actor_id, new_project_id


class InMemoryProjectBrainRepository:
    """Test double for ProjectBrainRepository."""

    def __init__(self) -> None:
        self._store: dict[str, ProjectBrain] = {}

    def save(self, aggregate: ProjectBrain) -> None:
        self._store[str(aggregate.id)] = aggregate

    def get_by_id(self, project_id: object) -> ProjectBrain | None:
        return self._store.get(str(project_id))

    def exists(self, project_id: object) -> bool:
        return str(project_id) in self._store

    def list(self) -> tuple[ProjectBrain, ...]:
        return tuple(self._store.values())

    def delete(self, project_id: object) -> None:
        self._store.pop(str(project_id), None)


def build_project(*, project_name: str = "Harbor Tower") -> ProjectBrain:
    project = ProjectBrain.create(
        project_name=project_name,
        client=ClientReference(name="Acme Corp"),
        created_by=new_actor_id(),
        project_id=new_project_id(),
    )
    project.pull_events()
    return project
