"""Human authorship metadata for traceable records."""

from __future__ import annotations

from dataclasses import dataclass

from shared.domain.types import ActorId
from shared.domain.value_object import ValueObject


@dataclass(frozen=True, slots=True, kw_only=True)
class AuthorshipAttribution(ValueObject):
    """Human author with optional AI assistance flag."""

    author_id: ActorId
    assisted_by_ai: bool = False
