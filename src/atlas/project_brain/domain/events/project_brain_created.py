"""Project Brain creation event."""

from __future__ import annotations

from dataclasses import dataclass

from atlas.project_brain.domain.value_objects.client_reference import ClientReference
from shared.domain.events import DomainEvent
from shared.domain.types import ActorId, ProjectId


@dataclass(frozen=True, slots=True, kw_only=True)
class ProjectBrainCreated(DomainEvent):
    """Raised when a new Project Brain aggregate is instantiated."""

    project_id: ProjectId
    project_name: str
    client: ClientReference
    created_by: ActorId
