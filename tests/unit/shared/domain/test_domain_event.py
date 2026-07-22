"""Tests for DomainEvent base."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime
from uuid import uuid4

from shared.domain.events import DomainEvent


@dataclass(frozen=True, slots=True, kw_only=True)
class SampleEvent(DomainEvent):
    detail: str


def test_domain_event_exposes_type_name() -> None:
    event = SampleEvent(detail="ready")
    assert event.event_type == "SampleEvent"


def test_domain_event_carries_identity_and_timestamp() -> None:
    event_id = uuid4()
    occurred_at = datetime(2026, 7, 22, 12, 0, tzinfo=UTC)
    event = SampleEvent(event_id=event_id, occurred_at=occurred_at, detail="ready")

    assert event.event_id == event_id
    assert event.occurred_at == occurred_at
    assert event.occurred_at.tzinfo is UTC


def test_domain_event_defaults_are_generated() -> None:
    event = SampleEvent(detail="generated")
    assert event.event_id is not None
    assert event.occurred_at.tzinfo is UTC
