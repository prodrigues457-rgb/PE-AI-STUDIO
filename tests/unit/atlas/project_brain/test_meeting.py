"""Tests for Meeting entity."""

from __future__ import annotations

from datetime import UTC, datetime

import pytest

from atlas.project_brain.domain.entities.meeting import Meeting
from shared.domain.errors import DomainValidationError
from shared.domain.types import new_actor_id, new_meeting_id


def test_meeting_requires_participants() -> None:
    with pytest.raises(DomainValidationError, match="participant"):
        Meeting(
            id=new_meeting_id(),
            held_at=datetime(2026, 7, 22, tzinfo=UTC),
            participants=(),
            summary="Kickoff",
        )


def test_meeting_normalizes_summary_and_action_items() -> None:
    meeting = Meeting(
        id=new_meeting_id(),
        held_at=datetime(2026, 7, 22, tzinfo=UTC),
        participants=(new_actor_id(),),
        summary="  Design review  ",
        action_items=("  Send notes ", "", "Update model"),
    )

    assert meeting.summary == "Design review"
    assert meeting.action_items == ("Send notes", "Update model")


def test_meeting_identity_equality() -> None:
    meeting_id = new_meeting_id()
    held_at = datetime(2026, 7, 22, tzinfo=UTC)
    participant = new_actor_id()

    first = Meeting(
        id=meeting_id,
        held_at=held_at,
        participants=(participant,),
        summary="A",
    )
    second = Meeting(
        id=meeting_id,
        held_at=held_at,
        participants=(participant,),
        summary="B",
    )

    assert first == second
