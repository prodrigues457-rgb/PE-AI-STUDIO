"""Create project brain command."""

from __future__ import annotations

from dataclasses import dataclass

from atlas.project_brain.application.commands._validation import require_non_empty
from shared.domain.types import ActorId, ProjectId


@dataclass(frozen=True, slots=True, kw_only=True)
class CreateProjectBrainCommand:
    """Payload to instantiate a new Project Brain aggregate."""

    project_name: str
    client_name: str
    created_by: ActorId
    client_external_reference: str | None = None
    description: str | None = None
    budget: str | None = None
    schedule: str | None = None
    event_context: str | None = None
    project_id: ProjectId | None = None

    def __post_init__(self) -> None:
        object.__setattr__(
            self, "project_name", require_non_empty(self.project_name, "project_name")
        )
        object.__setattr__(self, "client_name", require_non_empty(self.client_name, "client_name"))
