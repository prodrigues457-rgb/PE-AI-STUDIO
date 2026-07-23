"""Decision DTO."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from atlas.project_brain.application.dto.source_reference_dto import SourceReferenceDTO


@dataclass(frozen=True, slots=True, kw_only=True)
class DecisionDTO:
    id: str
    project_id: str
    author_id: str
    assisted_by_ai: bool
    recorded_at: datetime
    question: str
    rationale: str
    alternatives_considered: tuple[str, ...]
    outcome: str
    source_references: tuple[SourceReferenceDTO, ...]
    supersedes: str | None
