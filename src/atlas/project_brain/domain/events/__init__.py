"""Project Brain domain events."""

from atlas.project_brain.domain.events.constraint_added import ConstraintAdded
from atlas.project_brain.domain.events.decision_recorded import DecisionRecorded
from atlas.project_brain.domain.events.document_registered import DocumentRegistered
from atlas.project_brain.domain.events.geometry_reference_registered import (
    GeometryReferenceRegistered,
)
from atlas.project_brain.domain.events.meeting_recorded import MeetingRecorded
from atlas.project_brain.domain.events.project_brain_created import ProjectBrainCreated
from atlas.project_brain.domain.events.project_stage_blocked import ProjectStageBlocked
from atlas.project_brain.domain.events.task_created import TaskCreated
from atlas.project_brain.domain.events.workflow_advanced import WorkflowAdvanced
from shared.domain.events import DomainEvent

PROJECT_BRAIN_DOMAIN_EVENTS: tuple[type[DomainEvent], ...] = (
    ProjectBrainCreated,
    DocumentRegistered,
    DecisionRecorded,
    ConstraintAdded,
    TaskCreated,
    MeetingRecorded,
    WorkflowAdvanced,
    GeometryReferenceRegistered,
)

__all__ = [
    "ConstraintAdded",
    "DecisionRecorded",
    "DocumentRegistered",
    "DomainEvent",
    "GeometryReferenceRegistered",
    "MeetingRecorded",
    "PROJECT_BRAIN_DOMAIN_EVENTS",
    "ProjectBrainCreated",
    "ProjectStageBlocked",
    "TaskCreated",
    "WorkflowAdvanced",
]
