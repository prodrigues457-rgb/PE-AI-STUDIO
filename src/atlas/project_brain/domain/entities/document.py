"""Document entity owned by Project Brain."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from atlas.project_brain.domain.value_objects.document_type import DocumentType
from atlas.project_brain.domain.value_objects.ingestion_status import IngestionStatus
from shared.domain.entity import Entity
from shared.domain.errors import DomainValidationError, InvariantViolationError
from shared.domain.types import ActorId, DocumentId

_ALLOWED_INGESTION_TRANSITIONS: dict[IngestionStatus, frozenset[IngestionStatus]] = {
    IngestionStatus.PENDING: frozenset(
        {IngestionStatus.PARSING, IngestionStatus.FAILED, IngestionStatus.REQUIRES_REVIEW}
    ),
    IngestionStatus.PARSING: frozenset(
        {
            IngestionStatus.PARSED,
            IngestionStatus.FAILED,
            IngestionStatus.REQUIRES_REVIEW,
        }
    ),
    IngestionStatus.PARSED: frozenset({IngestionStatus.REQUIRES_REVIEW}),
    IngestionStatus.FAILED: frozenset({IngestionStatus.PENDING, IngestionStatus.REQUIRES_REVIEW}),
    IngestionStatus.REQUIRES_REVIEW: frozenset({IngestionStatus.PARSING, IngestionStatus.FAILED}),
}


@dataclass(kw_only=True, slots=True, eq=False)
class Document(Entity[DocumentId]):
    """Metadata for an ingested project document."""

    document_type: DocumentType
    title: str
    uploaded_by: ActorId
    ingested_at: datetime
    ingestion_status: IngestionStatus
    raw_content_reference: str | None = None
    parsed_content_reference: str | None = None

    def __post_init__(self) -> None:
        normalized_title = self.title.strip()
        if not normalized_title:
            raise DomainValidationError("Document title cannot be empty")
        if normalized_title != self.title:
            object.__setattr__(self, "title", normalized_title)
        object.__setattr__(
            self,
            "raw_content_reference",
            self._normalize_optional_reference(self.raw_content_reference, "raw_content_reference"),
        )
        object.__setattr__(
            self,
            "parsed_content_reference",
            self._normalize_optional_reference(
                self.parsed_content_reference,
                "parsed_content_reference",
            ),
        )

    @staticmethod
    def _normalize_optional_reference(value: str | None, field_name: str) -> str | None:
        if value is None:
            return None
        normalized = value.strip()
        if not normalized:
            raise DomainValidationError(f"{field_name} cannot be blank when provided")
        return normalized

    def transition_ingestion_status(self, new_status: IngestionStatus) -> None:
        allowed = _ALLOWED_INGESTION_TRANSITIONS.get(self.ingestion_status, frozenset())
        if new_status not in allowed:
            msg = (
                f"Cannot transition document {self.id} from {self.ingestion_status} to {new_status}"
            )
            raise InvariantViolationError(msg)
        object.__setattr__(self, "ingestion_status", new_status)
