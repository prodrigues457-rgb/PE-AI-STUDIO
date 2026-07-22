"""Register document command."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from atlas.project_brain.application.commands._validation import require_non_empty
from atlas.project_brain.domain.value_objects.document_type import DocumentType
from atlas.project_brain.domain.value_objects.ingestion_status import IngestionStatus
from shared.domain.types import ActorId, DocumentId, ProjectId


@dataclass(frozen=True, slots=True, kw_only=True)
class RegisterDocumentCommand:
    """Payload to register document metadata on Project Brain."""

    project_id: ProjectId
    document_type: DocumentType
    title: str
    uploaded_by: ActorId
    ingested_at: datetime | None = None
    ingestion_status: IngestionStatus = IngestionStatus.PENDING
    raw_content_reference: str | None = None
    parsed_content_reference: str | None = None
    document_id: DocumentId | None = None

    def __post_init__(self) -> None:
        object.__setattr__(self, "title", require_non_empty(self.title, "title"))
