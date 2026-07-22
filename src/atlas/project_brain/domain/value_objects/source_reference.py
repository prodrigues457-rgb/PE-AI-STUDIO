"""Reference to an originating project artifact."""

from __future__ import annotations

from dataclasses import dataclass

from shared.domain.errors import DomainValidationError
from shared.domain.types import DocumentId
from shared.domain.value_object import ValueObject


@dataclass(frozen=True, slots=True, kw_only=True)
class SourceReference(ValueObject):
    """Link to a document or descriptive source for traceability."""

    document_id: DocumentId | None = None
    label: str | None = None

    def __post_init__(self) -> None:
        if self.document_id is None and self.label is None:
            raise DomainValidationError("Source reference requires a document id or label")
        if self.label is not None:
            normalized = self.label.strip()
            if not normalized:
                raise DomainValidationError("Source reference label cannot be blank")
            if normalized != self.label:
                object.__setattr__(self, "label", normalized)
