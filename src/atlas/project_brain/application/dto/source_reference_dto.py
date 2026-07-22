"""Source reference DTO."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True, kw_only=True)
class SourceReferenceDTO:
    document_id: str | None
    label: str | None
