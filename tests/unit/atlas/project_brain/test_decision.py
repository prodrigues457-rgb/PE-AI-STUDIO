"""Tests for Decision entity."""

from __future__ import annotations

from datetime import UTC, datetime

import pytest

from atlas.project_brain.domain.entities.decision import Decision
from atlas.project_brain.domain.value_objects.authorship_attribution import AuthorshipAttribution
from atlas.project_brain.domain.value_objects.source_reference import SourceReference
from shared.domain.errors import DomainValidationError
from shared.domain.types import ActorId, new_decision_id, new_document_id


def test_decision_is_immutable() -> None:
    decision = Decision(
        id=new_decision_id(),
        authorship=AuthorshipAttribution(author_id=ActorId(value="architect-1")),
        recorded_at=datetime(2026, 7, 22, tzinfo=UTC),
        question="Which facade system?",
        rationale="Cost and maintenance profile",
        alternatives_considered=("Unitized curtain wall", "Stick system"),
        outcome="Stick system selected",
    )

    with pytest.raises(AttributeError):
        decision.outcome = "Changed"  # type: ignore[misc]


def test_decision_normalizes_text_fields() -> None:
    decision = Decision(
        id=new_decision_id(),
        authorship=AuthorshipAttribution(author_id=ActorId(value="architect-1")),
        recorded_at=datetime(2026, 7, 22, tzinfo=UTC),
        question="  Material choice?  ",
        rationale="  Durability  ",
        alternatives_considered=("  Steel  ",),
        outcome="  Steel  ",
    )

    assert decision.question == "Material choice?"
    assert decision.alternatives_considered == ("Steel",)


def test_decision_equality_by_identity() -> None:
    decision_id = new_decision_id()
    authorship = AuthorshipAttribution(author_id=ActorId(value="architect-1"))
    recorded_at = datetime(2026, 7, 22, tzinfo=UTC)

    first = Decision(
        id=decision_id,
        authorship=authorship,
        recorded_at=recorded_at,
        question="Q1",
        rationale="R1",
        alternatives_considered=(),
        outcome="O1",
    )
    second = Decision(
        id=decision_id,
        authorship=authorship,
        recorded_at=recorded_at,
        question="Q2",
        rationale="R2",
        alternatives_considered=("Alt",),
        outcome="O2",
    )

    assert first == second


def test_decision_supports_superseding_reference() -> None:
    original_id = new_decision_id()
    decision = Decision(
        id=new_decision_id(),
        authorship=AuthorshipAttribution(author_id=ActorId(value="architect-1")),
        recorded_at=datetime(2026, 7, 22, tzinfo=UTC),
        question="Revised question",
        rationale="Updated context",
        alternatives_considered=(),
        outcome="Updated outcome",
        supersedes=original_id,
        source_references=(SourceReference(document_id=new_document_id()),),
    )

    assert decision.supersedes == original_id
    assert len(decision.source_references) == 1


def test_decision_rejects_empty_question() -> None:
    with pytest.raises(DomainValidationError, match="question"):
        Decision(
            id=new_decision_id(),
            authorship=AuthorshipAttribution(author_id=ActorId(value="architect-1")),
            recorded_at=datetime(2026, 7, 22, tzinfo=UTC),
            question="   ",
            rationale="Valid",
            alternatives_considered=(),
            outcome="Valid",
        )
