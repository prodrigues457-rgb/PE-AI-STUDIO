"""Client reference value object."""

from __future__ import annotations

from dataclasses import dataclass

from shared.domain.errors import DomainValidationError
from shared.domain.value_object import ValueObject


@dataclass(frozen=True, slots=True, kw_only=True)
class ClientReference(ValueObject):
    """Pointer to the commissioning client without owning client aggregate state."""

    name: str
    external_reference: str | None = None

    def __post_init__(self) -> None:
        normalized_name = self.name.strip()
        if not normalized_name:
            raise DomainValidationError("Client name cannot be empty")
        if normalized_name != self.name:
            object.__setattr__(self, "name", normalized_name)
        if self.external_reference is not None:
            normalized_reference = self.external_reference.strip()
            if not normalized_reference:
                raise DomainValidationError("Client external reference cannot be blank")
            if normalized_reference != self.external_reference:
                object.__setattr__(self, "external_reference", normalized_reference)
