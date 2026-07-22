"""Branded identifier value object base."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Self
from uuid import UUID

from shared.domain.errors import InvalidEntityIdError
from shared.domain.value_object import ValueObject


@dataclass(frozen=True, slots=True, kw_only=True)
class BrandedId(ValueObject):
    """Non-empty string identifier with a domain-specific branded type."""

    value: str

    def __post_init__(self) -> None:
        normalized = self.value.strip()
        if not normalized:
            msg = f"{type(self).__name__} cannot be empty"
            raise InvalidEntityIdError(msg)
        if normalized != self.value:
            object.__setattr__(self, "value", normalized)

    def __str__(self) -> str:
        return self.value

    @classmethod
    def from_uuid(cls, identifier: UUID) -> Self:
        return cls(value=str(identifier))
