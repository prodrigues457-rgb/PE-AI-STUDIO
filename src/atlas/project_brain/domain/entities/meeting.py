"""Append-only meeting entity."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from shared.domain.errors import DomainValidationError
from shared.domain.types import ActorId, MeetingId


@dataclass(frozen=True, kw_only=True, slots=True, eq=False)
class Meeting:
    """Recorded meeting with participants and action items."""

    id: MeetingId
    held_at: datetime
    participants: tuple[ActorId, ...]
    summary: str
    action_items: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not self.participants:
            raise DomainValidationError("Meeting requires at least one participant")
        normalized_summary = self.summary.strip()
        if not normalized_summary:
            raise DomainValidationError("Meeting summary cannot be empty")
        if normalized_summary != self.summary:
            object.__setattr__(self, "summary", normalized_summary)
        normalized_actions = tuple(item.strip() for item in self.action_items if item.strip())
        object.__setattr__(self, "action_items", normalized_actions)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Meeting):
            return False
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)
