"""Base type for aggregate roots."""

from __future__ import annotations

from dataclasses import dataclass, field

from shared.domain.entity import Entity
from shared.domain.events import DomainEvent


@dataclass(kw_only=True, slots=True, eq=False)
class AggregateRoot[TAggregateId](Entity[TAggregateId]):
    """Aggregate root that records domain events raised by consistent state changes."""

    _domain_events: list[DomainEvent] = field(
        default_factory=list,
        init=False,
        repr=False,
        compare=False,
    )

    @property
    def domain_events(self) -> tuple[DomainEvent, ...]:
        return tuple(self._domain_events)

    def pull_events(self) -> list[DomainEvent]:
        events = list(self._domain_events)
        self._domain_events.clear()
        return events

    def record_event(self, event: DomainEvent) -> None:
        self._domain_events.append(event)
