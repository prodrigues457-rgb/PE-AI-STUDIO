"""Decision creation event."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from shared.domain.events import DomainEvent
from shared.domain.types import ActorId, DecisionId, ProjectId


@dataclass(frozen=True, slots=True, kw_only=True)
class DecisionRecorded(DomainEvent):
    """Raised when an immutable decision is appended."""

    project_id: ProjectId
    decision_id: DecisionId
    author_id: ActorId
    recorded_at: datetime
    supersedes: DecisionId | None = None
