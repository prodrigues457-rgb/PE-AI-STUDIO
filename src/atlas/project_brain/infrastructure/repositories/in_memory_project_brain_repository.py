"""In-memory adapter for ProjectBrainRepository."""

from __future__ import annotations

from atlas.project_brain.domain.entities.project_brain import ProjectBrain
from shared.domain.types import ProjectId


class InMemoryProjectBrainRepository:
    """Persists Project Brain aggregates in process memory."""

    def __init__(self) -> None:
        self._store: dict[ProjectId, ProjectBrain] = {}

    def save(self, aggregate: ProjectBrain) -> None:
        self._store[aggregate.id] = aggregate

    def get_by_id(self, project_id: ProjectId) -> ProjectBrain | None:
        return self._store.get(project_id)

    def exists(self, project_id: ProjectId) -> bool:
        return project_id in self._store

    def list(self) -> tuple[ProjectBrain, ...]:
        return tuple(self._store.values())

    def delete(self, project_id: ProjectId) -> None:
        self._store.pop(project_id, None)
