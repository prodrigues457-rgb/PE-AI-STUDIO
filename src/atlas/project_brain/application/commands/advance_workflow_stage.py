"""Advance workflow stage command."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from shared.domain.types import ProjectId


@dataclass(frozen=True, slots=True, kw_only=True)
class AdvanceWorkflowStageCommand:
    """Payload to advance Project Brain workflow by one stage."""

    project_id: ProjectId
    occurred_at: datetime | None = None
