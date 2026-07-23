"""Tests for AggregateRoot base."""

from __future__ import annotations

from dataclasses import dataclass

from shared.domain import AggregateRoot, DomainEvent
from shared.domain.types import ProjectId, new_project_id


@dataclass(frozen=True, slots=True, kw_only=True)
class SampleCreated(DomainEvent):
    project_id: ProjectId


@dataclass(kw_only=True, slots=True, eq=False)
class SampleAggregate(AggregateRoot[ProjectId]):
    name: str

    @classmethod
    def create(cls, name: str) -> SampleAggregate:
        project_id = new_project_id()
        aggregate = cls(id=project_id, name=name)
        aggregate.record_event(SampleCreated(project_id=project_id))
        return aggregate


def test_aggregate_root_records_and_pulls_events() -> None:
    aggregate = SampleAggregate.create(name="Tower")

    assert len(aggregate.domain_events) == 1
    event = aggregate.domain_events[0]
    assert isinstance(event, SampleCreated)
    assert event.project_id == aggregate.id

    pulled = aggregate.pull_events()
    assert len(pulled) == 1
    assert len(aggregate.domain_events) == 0


def test_pull_events_returns_a_copy_and_clears_internal_buffer() -> None:
    aggregate = SampleAggregate.create(name="Bridge")
    pulled = aggregate.pull_events()
    pulled.clear()
    assert len(aggregate.domain_events) == 0
