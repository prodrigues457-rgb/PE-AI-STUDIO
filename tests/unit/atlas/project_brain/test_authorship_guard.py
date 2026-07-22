"""Tests for AuthorshipGuard."""

from __future__ import annotations

import pytest

from atlas.project_brain.domain.services.authorship_guard import AuthorshipGuard
from shared.domain.errors import BusinessRuleViolationError
from shared.domain.types import ActorId


def test_authorship_guard_accepts_human_author() -> None:
    attribution = AuthorshipGuard.ensure_human_author(
        ActorId(value="architect-001"),
        assisted_by_ai=True,
    )

    assert str(attribution.author_id) == "architect-001"
    assert attribution.assisted_by_ai is True


def test_authorship_guard_rejects_ai_author_prefix() -> None:
    with pytest.raises(BusinessRuleViolationError, match="AI cannot"):
        AuthorshipGuard.ensure_human_author(ActorId(value="ai:assistant-1"))
