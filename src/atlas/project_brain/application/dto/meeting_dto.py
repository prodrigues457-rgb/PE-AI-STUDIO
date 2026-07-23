"""Meeting DTO."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True, slots=True, kw_only=True)
class MeetingDTO:
    id: str
    project_id: str
    held_at: datetime
    participants: tuple[str, ...]
    summary: str
    action_items: tuple[str, ...]
