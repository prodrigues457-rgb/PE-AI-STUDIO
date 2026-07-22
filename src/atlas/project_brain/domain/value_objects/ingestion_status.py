"""Document ingestion lifecycle states."""

from __future__ import annotations

from enum import StrEnum


class IngestionStatus(StrEnum):
    """Processing state for an ingested document."""

    PENDING = "pending"
    PARSING = "parsing"
    PARSED = "parsed"
    FAILED = "failed"
    REQUIRES_REVIEW = "requires_review"
