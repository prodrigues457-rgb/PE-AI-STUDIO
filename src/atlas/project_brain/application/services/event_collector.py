"""Domain event extraction helper."""

from __future__ import annotations

from atlas.project_brain.domain.entities.project_brain import ProjectBrain
from shared.domain.events import DomainEvent


class EventCollector:
    """Extracts and clears domain events raised by an aggregate."""

    @staticmethod
    def collect(aggregate: ProjectBrain) -> tuple[DomainEvent, ...]:
        return tuple(aggregate.pull_events())
