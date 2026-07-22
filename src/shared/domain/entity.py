"""Base type for domain entities."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(kw_only=True, slots=True, eq=False)
class Entity[TEntityId]:
    """Entity identified by a stable identifier within its aggregate boundary."""

    id: TEntityId

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Entity):
            return False
        return type(self) is type(other) and self.id == other.id

    def __hash__(self) -> int:
        return hash((type(self), self.id))
