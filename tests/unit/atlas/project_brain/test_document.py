"""Tests for Document entity."""

from __future__ import annotations

from datetime import UTC, datetime

import pytest

from atlas.project_brain.domain.entities.document import Document
from atlas.project_brain.domain.value_objects.document_type import DocumentType
from atlas.project_brain.domain.value_objects.ingestion_status import IngestionStatus
from shared.domain.errors import DomainValidationError, InvariantViolationError
from shared.domain.types import new_actor_id, new_document_id


def test_document_normalizes_title_and_references() -> None:
    document = Document(
        id=new_document_id(),
        document_type=DocumentType.PDF,
        title="  Briefing Pack  ",
        uploaded_by=new_actor_id(),
        ingested_at=datetime(2026, 7, 22, tzinfo=UTC),
        ingestion_status=IngestionStatus.PENDING,
        raw_content_reference="  s3://raw/brief.pdf  ",
    )

    assert document.title == "Briefing Pack"
    assert document.raw_content_reference == "s3://raw/brief.pdf"


def test_document_rejects_empty_title() -> None:
    with pytest.raises(DomainValidationError, match="title"):
        Document(
            id=new_document_id(),
            document_type=DocumentType.PDF,
            title="   ",
            uploaded_by=new_actor_id(),
            ingested_at=datetime(2026, 7, 22, tzinfo=UTC),
            ingestion_status=IngestionStatus.PENDING,
        )


def test_document_entities_are_equal_by_id_only() -> None:
    document_id = new_document_id()
    uploaded_by = new_actor_id()
    ingested_at = datetime(2026, 7, 22, tzinfo=UTC)

    first = Document(
        id=document_id,
        document_type=DocumentType.PDF,
        title="Alpha",
        uploaded_by=uploaded_by,
        ingested_at=ingested_at,
        ingestion_status=IngestionStatus.PENDING,
    )
    second = Document(
        id=document_id,
        document_type=DocumentType.NOTES,
        title="Beta",
        uploaded_by=uploaded_by,
        ingested_at=ingested_at,
        ingestion_status=IngestionStatus.PARSED,
    )

    assert first == second


def test_document_ingestion_status_transitions() -> None:
    document = Document(
        id=new_document_id(),
        document_type=DocumentType.PDF,
        title="Spec",
        uploaded_by=new_actor_id(),
        ingested_at=datetime(2026, 7, 22, tzinfo=UTC),
        ingestion_status=IngestionStatus.PENDING,
    )

    document.transition_ingestion_status(IngestionStatus.PARSING)
    document.transition_ingestion_status(IngestionStatus.PARSED)
    assert document.ingestion_status is IngestionStatus.PARSED


def test_document_rejects_invalid_status_transition() -> None:
    document = Document(
        id=new_document_id(),
        document_type=DocumentType.PDF,
        title="Spec",
        uploaded_by=new_actor_id(),
        ingested_at=datetime(2026, 7, 22, tzinfo=UTC),
        ingestion_status=IngestionStatus.PENDING,
    )

    with pytest.raises(InvariantViolationError):
        document.transition_ingestion_status(IngestionStatus.PARSED)
