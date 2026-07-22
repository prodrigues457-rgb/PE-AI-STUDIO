"""Schedule meeting command."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from atlas.project_brain.application.commands._validation import require_non_empty
from shared.domain.errors import DomainValidationError
from shared.domain.types import ActorId, MeetingId, ProjectId


@dataclass(frozen=True, slots=True, kw_only=True)
class ScheduleMeetingCommand:
    """Payload to record a project meeting."""

    project_id: ProjectId
    held_at: datetime
    participants: tuple[ActorId, ...]
    summary: str
    action_items: tuple[str, ...] = ()
    meeting_id: MeetingId | None = None

    def __post_init__(self) -> None:
        if not self.participants:
            raise DomainValidationError("Meeting requires at least one participant")
        object.__setattr__(self, "summary", require_non_empty(self.summary, "summary"))
