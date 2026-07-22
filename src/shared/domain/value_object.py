"""Base type for immutable domain value objects."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True, kw_only=True)
class ValueObject:
    """Immutable value object compared by structure, not identity."""
