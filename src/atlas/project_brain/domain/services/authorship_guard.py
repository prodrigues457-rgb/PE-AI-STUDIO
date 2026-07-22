"""Domain rules preserving human authorship."""

from __future__ import annotations

from atlas.project_brain.domain.value_objects.authorship_attribution import AuthorshipAttribution
from shared.domain.errors import BusinessRuleViolationError
from shared.domain.types import ActorId

AI_ACTOR_PREFIX = "ai:"


class AuthorshipGuard:
    """Ensures creative and strategic records remain human-authored."""

    @staticmethod
    def ensure_human_author(
        author_id: ActorId,
        *,
        assisted_by_ai: bool = False,
    ) -> AuthorshipAttribution:
        if str(author_id).lower().startswith(AI_ACTOR_PREFIX):
            raise BusinessRuleViolationError("AI cannot be listed as decision author")
        return AuthorshipAttribution(author_id=author_id, assisted_by_ai=assisted_by_ai)
