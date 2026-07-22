"""Geometry reference registration event."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from atlas.project_brain.domain.value_objects.execution_engine import ExecutionEngine
from shared.domain.events import DomainEvent
from shared.domain.types import ActorId, GeometryId, ProjectId


@dataclass(frozen=True, slots=True, kw_only=True)
class GeometryReferenceRegistered(DomainEvent):
    """Raised when geometry metadata is registered on Project Brain."""

    project_id: ProjectId
    geometry_id: GeometryId
    execution_engine: ExecutionEngine
    artifact_ref: str
    created_by: ActorId
    created_at: datetime
