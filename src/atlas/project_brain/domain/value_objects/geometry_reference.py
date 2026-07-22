"""Opaque pointer to external geometry artifacts."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from atlas.project_brain.domain.value_objects.execution_engine import ExecutionEngine
from shared.domain.errors import DomainValidationError
from shared.domain.types import ActorId, GeometryId
from shared.domain.value_object import ValueObject


@dataclass(frozen=True, slots=True, kw_only=True)
class GeometryReference(ValueObject):
    """Metadata reference to geometry owned by an execution engine."""

    id: GeometryId
    execution_engine: ExecutionEngine
    artifact_ref: str
    version: str
    created_at: datetime
    created_by: ActorId

    def __post_init__(self) -> None:
        artifact = self.artifact_ref.strip()
        version = self.version.strip()
        if not artifact:
            raise DomainValidationError("Geometry artifact reference cannot be empty")
        if not version:
            raise DomainValidationError("Geometry version cannot be empty")
        if artifact != self.artifact_ref:
            object.__setattr__(self, "artifact_ref", artifact)
        if version != self.version:
            object.__setattr__(self, "version", version)
