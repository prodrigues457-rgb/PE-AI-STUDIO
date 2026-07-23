"""Meeting creation event."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from shared.domain.events import DomainEvent
from shared.domain.types import MeetingId, ProjectId


@dataclass(frozen=True, slots=True, kw_only=True)
class MeetingRecorded(DomainEvent):
    """Raised when a meeting is appended to Project Brain."""

    project_id: ProjectId
    meeting_id: MeetingId
    held_at: datetime
