"""Immutable decision entity."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from atlas.project_brain.domain.value_objects.authorship_attribution import AuthorshipAttribution
from atlas.project_brain.domain.value_objects.source_reference import SourceReference
from shared.domain.errors import DomainValidationError
from shared.domain.types import DecisionId


@dataclass(frozen=True, kw_only=True, slots=True, eq=False)
class Decision:
    """Human-authored immutable decision record."""

    id: DecisionId
    authorship: AuthorshipAttribution
    recorded_at: datetime
    question: str
    rationale: str
    alternatives_considered: tuple[str, ...]
    outcome: str
    source_references: tuple[SourceReference, ...] = ()
    supersedes: DecisionId | None = None

    def __post_init__(self) -> None:
        object.__setattr__(self, "question", self._normalize_text("question", self.question))
        object.__setattr__(self, "rationale", self._normalize_text("rationale", self.rationale))
        object.__setattr__(
            self,
            "outcome",
            self._normalize_text("outcome", self.outcome),
        )
        normalized_alternatives = tuple(
            self._normalize_text("alternative", alternative)
            for alternative in self.alternatives_considered
        )
        object.__setattr__(self, "alternatives_considered", normalized_alternatives)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Decision):
            return False
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    @staticmethod
    def _normalize_text(field_name: str, value: str) -> str:
        normalized = value.strip()
        if not normalized:
            raise DomainValidationError(f"Decision {field_name} cannot be empty")
        return normalized
