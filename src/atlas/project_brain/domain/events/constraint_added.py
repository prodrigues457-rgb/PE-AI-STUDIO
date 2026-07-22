"""Constraint creation event."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from atlas.project_brain.domain.value_objects.constraint_category import ConstraintCategory
from atlas.project_brain.domain.value_objects.constraint_severity import ConstraintSeverity
from shared.domain.events import DomainEvent
from shared.domain.types import ActorId, ConstraintId, ProjectId


@dataclass(frozen=True, slots=True, kw_only=True)
class ConstraintAdded(DomainEvent):
    """Raised when a constraint is appended to Project Brain."""

    project_id: ProjectId
    constraint_id: ConstraintId
    category: ConstraintCategory
    severity: ConstraintSeverity
    recorded_by: ActorId
    recorded_at: datetime
