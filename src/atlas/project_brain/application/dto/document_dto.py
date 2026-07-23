"""Document DTO."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True, slots=True, kw_only=True)
class DocumentDTO:
    id: str
    project_id: str
    document_type: str
    title: str
    uploaded_by: str
    ingested_at: datetime
    ingestion_status: str
    raw_content_reference: str | None
    parsed_content_reference: str | None
