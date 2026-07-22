"""Append-only constraint entity."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from atlas.project_brain.domain.value_objects.constraint_category import ConstraintCategory
from atlas.project_brain.domain.value_objects.constraint_severity import ConstraintSeverity
from atlas.project_brain.domain.value_objects.source_reference import SourceReference
from shared.domain.errors import DomainValidationError
from shared.domain.types import ActorId, ConstraintId


@dataclass(frozen=True, kw_only=True, slots=True, eq=False)
class Constraint:
    """Binding project rule with traceable sources."""

    id: ConstraintId
    description: str
    category: ConstraintCategory
    severity: ConstraintSeverity
    source_references: tuple[SourceReference, ...]
    recorded_by: ActorId
    recorded_at: datetime

    def __post_init__(self) -> None:
        normalized = self.description.strip()
        if not normalized:
            raise DomainValidationError("Constraint description cannot be empty")
        if normalized != self.description:
            object.__setattr__(self, "description", normalized)
        if not self.source_references:
            raise DomainValidationError("Constraint requires at least one source reference")

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Constraint):
            return False
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)
