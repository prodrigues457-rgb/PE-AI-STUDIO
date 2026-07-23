"""Command input for source references."""

from __future__ import annotations

from dataclasses import dataclass

from atlas.project_brain.domain.value_objects.source_reference import SourceReference
from shared.domain.errors import DomainValidationError
from shared.domain.types import DocumentId


@dataclass(frozen=True, slots=True, kw_only=True)
class SourceReferenceInput:
    """Immutable source reference payload for commands."""

    document_id: DocumentId | None = None
    label: str | None = None

    def __post_init__(self) -> None:
        if self.document_id is None and self.label is None:
            raise DomainValidationError("Source reference requires a document id or label")

    def to_domain(self) -> SourceReference:
        return SourceReference(document_id=self.document_id, label=self.label)
