"""Shared domain kernel — primitives used by all bounded contexts."""

from shared.domain.aggregate_root import AggregateRoot
from shared.domain.entity import Entity
from shared.domain.errors import (
    BusinessRuleViolationError,
    DomainError,
    DomainValidationError,
    InvalidEntityIdError,
    InvariantViolationError,
)
from shared.domain.events import DomainEvent
from shared.domain.types import (
    ActorId,
    BrandedId,
    ConstraintId,
    DecisionId,
    DocumentId,
    GeometryId,
    MeetingId,
    ProjectId,
    TaskId,
    new_actor_id,
    new_constraint_id,
    new_decision_id,
    new_document_id,
    new_geometry_id,
    new_meeting_id,
    new_project_id,
    new_task_id,
)
from shared.domain.value_object import ValueObject

__all__ = [
    "ActorId",
    "ConstraintId",
    "AggregateRoot",
    "BrandedId",
    "BusinessRuleViolationError",
    "DecisionId",
    "DocumentId",
    "DomainError",
    "DomainEvent",
    "DomainValidationError",
    "Entity",
    "GeometryId",
    "MeetingId",
    "InvalidEntityIdError",
    "TaskId",
    "InvariantViolationError",
    "ProjectId",
    "ValueObject",
    "new_actor_id",
    "new_constraint_id",
    "new_decision_id",
    "new_document_id",
    "new_geometry_id",
    "new_meeting_id",
    "new_project_id",
    "new_task_id",
]
