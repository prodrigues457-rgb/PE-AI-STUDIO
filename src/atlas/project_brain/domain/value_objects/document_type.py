"""Supported project document types."""

from __future__ import annotations

from enum import StrEnum


class DocumentType(StrEnum):
    """Document categories accepted by Project Brain."""

    BRIEFING = "briefing"
    MANUAL = "manual"
    BRANDBOOK = "brandbook"
    DWG = "dwg"
    IMAGE = "image"
    PDF = "pdf"
    EXCEL = "excel"
    EMAIL = "email"
    NOTES = "notes"
