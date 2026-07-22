"""Constraint severity levels."""

from __future__ import annotations

from enum import StrEnum


class ConstraintSeverity(StrEnum):
    """Hard constraints cannot be waived without a human decision."""

    HARD = "hard"
    SOFT = "soft"
