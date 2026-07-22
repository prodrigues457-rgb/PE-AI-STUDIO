"""Shared command field validation."""

from __future__ import annotations

from shared.domain.errors import DomainValidationError


def require_non_empty(value: str, field_name: str) -> str:
    normalized = value.strip()
    if not normalized:
        raise DomainValidationError(f"{field_name} cannot be empty")
    return normalized
