"""Constraint DTO."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from atlas.project_brain.application.dto.source_reference_dto import SourceReferenceDTO


@dataclass(frozen=True, slots=True, kw_only=True)
class ConstraintDTO:
    id: str
    project_id: str
    description: str
    category: str
    severity: str
    source_references: tuple[SourceReferenceDTO, ...]
    recorded_by: str
    recorded_at: datetime
