"""Canonical read model for the Project Brain aggregate root."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import TYPE_CHECKING

from atlas.project_brain.domain.value_objects.brand_profile import BrandProfile
from atlas.project_brain.domain.value_objects.client_reference import ClientReference
from atlas.project_brain.domain.value_objects.geometry_reference import GeometryReference
from atlas.project_brain.domain.value_objects.project_identity import ProjectIdentity
from atlas.project_brain.domain.value_objects.project_lifecycle_status import (
    ProjectLifecycleStatus,
)
from atlas.project_brain.domain.value_objects.workflow_state import WorkflowState
from shared.domain.types import ActorId, ProjectId
from shared.domain.value_object import ValueObject

if TYPE_CHECKING:
    from atlas.project_brain.domain.entities.constraint import Constraint
    from atlas.project_brain.domain.entities.decision import Decision
    from atlas.project_brain.domain.entities.document import Document
    from atlas.project_brain.domain.entities.meeting import Meeting
    from atlas.project_brain.domain.entities.task import Task


@dataclass(frozen=True, slots=True, kw_only=True)
class ProjectBrainSnapshot(ValueObject):
    """Immutable canonical view of aggregate-owned state."""

    project_id: ProjectId
    identity: ProjectIdentity
    client: ClientReference
    created_by: ActorId
    created_at: datetime
    status: ProjectLifecycleStatus
    workflow_state: WorkflowState
    brand_profile: BrandProfile | None
    documents: tuple[Document, ...]
    decisions: tuple[Decision, ...]
    constraints: tuple[Constraint, ...]
    tasks: tuple[Task, ...]
    meetings: tuple[Meeting, ...]
    geometry_references: tuple[GeometryReference, ...]
