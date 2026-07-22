"""Document registration event."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from atlas.project_brain.domain.value_objects.document_type import DocumentType
from shared.domain.events import DomainEvent
from shared.domain.types import ActorId, DocumentId, ProjectId


@dataclass(frozen=True, slots=True, kw_only=True)
class DocumentRegistered(DomainEvent):
    """Raised when document metadata is registered on Project Brain."""

    project_id: ProjectId
    document_id: DocumentId
    document_type: DocumentType
    title: str
    uploaded_by: ActorId
    registered_at: datetime
