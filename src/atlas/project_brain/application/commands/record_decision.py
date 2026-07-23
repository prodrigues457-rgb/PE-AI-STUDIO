"""Record decision command."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from atlas.project_brain.application.commands._validation import require_non_empty
from atlas.project_brain.application.commands.source_reference_input import SourceReferenceInput
from shared.domain.types import ActorId, DecisionId, ProjectId


@dataclass(frozen=True, slots=True, kw_only=True)
class RecordDecisionCommand:
    """Payload to append an immutable decision."""

    project_id: ProjectId
    author_id: ActorId
    question: str
    rationale: str
    alternatives_considered: tuple[str, ...]
    outcome: str
    recorded_at: datetime | None = None
    source_references: tuple[SourceReferenceInput, ...] = ()
    assisted_by_ai: bool = False
    supersedes: DecisionId | None = None
    decision_id: DecisionId | None = None

    def __post_init__(self) -> None:
        object.__setattr__(self, "question", require_non_empty(self.question, "question"))
        object.__setattr__(self, "rationale", require_non_empty(self.rationale, "rationale"))
        object.__setattr__(self, "outcome", require_non_empty(self.outcome, "outcome"))
