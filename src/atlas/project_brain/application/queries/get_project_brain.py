"""Read-side query objects."""

from __future__ import annotations

from dataclasses import dataclass

from shared.domain.types import ProjectId


@dataclass(frozen=True, slots=True, kw_only=True)
class GetProjectBrainByIdQuery:
    """Query to load a Project Brain read model by id."""

    project_id: ProjectId
