"""Constraint classification."""

from __future__ import annotations

from enum import StrEnum


class ConstraintCategory(StrEnum):
    """Categories of binding project constraints."""

    TECHNICAL = "technical"
    BUDGET = "budget"
    SCHEDULE = "schedule"
    BRAND = "brand"
    CONSTRUCTION = "construction"
    REGULATORY = "regulatory"
