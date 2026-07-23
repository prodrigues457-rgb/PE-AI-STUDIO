"""Tests for Constraint entity."""

from __future__ import annotations

from datetime import UTC, datetime

import pytest

from atlas.project_brain.domain.entities.constraint import Constraint
from atlas.project_brain.domain.value_objects.constraint_category import ConstraintCategory
from atlas.project_brain.domain.value_objects.constraint_severity import ConstraintSeverity
from atlas.project_brain.domain.value_objects.source_reference import SourceReference
from shared.domain.errors import DomainValidationError
from shared.domain.types import new_actor_id, new_constraint_id, new_document_id


def test_constraint_requires_source_references() -> None:
    with pytest.raises(DomainValidationError, match="source reference"):
        Constraint(
            id=new_constraint_id(),
            description="Max height 120m",
            category=ConstraintCategory.TECHNICAL,
            severity=ConstraintSeverity.HARD,
            source_references=(),
            recorded_by=new_actor_id(),
            recorded_at=datetime(2026, 7, 22, tzinfo=UTC),
        )


def test_constraint_is_immutable_and_identity_based() -> None:
    constraint_id = new_constraint_id()
    recorded_by = new_actor_id()
    recorded_at = datetime(2026, 7, 22, tzinfo=UTC)
    sources = (SourceReference(label="Zoning code"),)

    first = Constraint(
        id=constraint_id,
        description="Budget cap",
        category=ConstraintCategory.BUDGET,
        severity=ConstraintSeverity.SOFT,
        source_references=sources,
        recorded_by=recorded_by,
        recorded_at=recorded_at,
    )
    second = Constraint(
        id=constraint_id,
        description="Different text",
        category=ConstraintCategory.SCHEDULE,
        severity=ConstraintSeverity.HARD,
        source_references=sources,
        recorded_by=recorded_by,
        recorded_at=recorded_at,
    )

    assert first == second

    with pytest.raises(AttributeError):
        first.description = "Changed"  # type: ignore[misc]


def test_constraint_normalizes_description() -> None:
    constraint = Constraint(
        id=new_constraint_id(),
        description="  Fire egress width minimum  ",
        category=ConstraintCategory.REGULATORY,
        severity=ConstraintSeverity.HARD,
        source_references=(SourceReference(document_id=new_document_id()),),
        recorded_by=new_actor_id(),
        recorded_at=datetime(2026, 7, 22, tzinfo=UTC),
    )

    assert constraint.description == "Fire egress width minimum"
