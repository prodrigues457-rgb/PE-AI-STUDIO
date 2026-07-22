"""Task lifecycle status."""

from __future__ import annotations

from enum import StrEnum


class TaskStatus(StrEnum):
    """Status of a project task."""

    OPEN = "open"
    IN_PROGRESS = "in_progress"
    BLOCKED = "blocked"
    DONE = "done"
