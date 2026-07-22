"""Add constraint command."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from atlas.project_brain.application.commands._validation import require_non_empty
from atlas.project_brain.application.commands.source_reference_input import SourceReferenceInput
from atlas.project_brain.domain.value_objects.constraint_category import ConstraintCategory
from atlas.project_brain.domain.value_objects.constraint_severity import ConstraintSeverity
from shared.domain.types import ActorId, ConstraintId, ProjectId


@dataclass(frozen=True, slots=True, kw_only=True)
class AddConstraintCommand:
    """Payload to append a project constraint."""

    project_id: ProjectId
    description: str
    category: ConstraintCategory
    severity: ConstraintSeverity
    source_references: tuple[SourceReferenceInput, ...]
    recorded_by: ActorId
    recorded_at: datetime | None = None
    constraint_id: ConstraintId | None = None

    def __post_init__(self) -> None:
        object.__setattr__(self, "description", require_non_empty(self.description, "description"))
        if not self.source_references:
            from shared.domain.errors import DomainValidationError

            raise DomainValidationError("Constraint requires at least one source reference")
