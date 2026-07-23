"""Project Brain repository port."""

from __future__ import annotations

from typing import Protocol

from atlas.project_brain.domain.entities.project_brain import ProjectBrain
from shared.domain.types import ProjectId


class ProjectBrainRepository(Protocol):
    """Persistence port for the Project Brain aggregate."""

    def save(self, aggregate: ProjectBrain) -> None:
        """Persist aggregate state."""

    def get_by_id(self, project_id: ProjectId) -> ProjectBrain | None:
        """Load aggregate by id or return None when missing."""

    def exists(self, project_id: ProjectId) -> bool:
        """Return True when an aggregate exists for the id."""

    def list(self) -> tuple[ProjectBrain, ...]:
        """Return all persisted aggregates."""

    def delete(self, project_id: ProjectId) -> None:
        """Remove aggregate by id."""
