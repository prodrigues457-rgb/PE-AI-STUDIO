"""Owned project identity facet."""

from __future__ import annotations

from dataclasses import dataclass

from shared.domain.errors import DomainValidationError
from shared.domain.value_object import ValueObject


@dataclass(frozen=True, slots=True, kw_only=True)
class ProjectIdentity(ValueObject):
    """Core project identity owned by the Project Brain aggregate."""

    name: str
    description: str | None = None
    budget: str | None = None
    schedule: str | None = None
    event_context: str | None = None

    def __post_init__(self) -> None:
        normalized_name = self.name.strip()
        if not normalized_name:
            raise DomainValidationError("Project name cannot be empty")
        if normalized_name != self.name:
            object.__setattr__(self, "name", normalized_name)

        for field_name in ("description", "budget", "schedule", "event_context"):
            value = getattr(self, field_name)
            if value is None:
                continue
            normalized = value.strip()
            if not normalized:
                raise DomainValidationError(f"{field_name} cannot be blank when provided")
            if normalized != value:
                object.__setattr__(self, field_name, normalized)
