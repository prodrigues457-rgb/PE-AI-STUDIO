"""Project Brain lifecycle states."""

from __future__ import annotations

from enum import StrEnum


class ProjectLifecycleStatus(StrEnum):
    """Lifecycle state of a Project Brain aggregate."""

    ACTIVE = "active"
    ARCHIVED = "archived"
