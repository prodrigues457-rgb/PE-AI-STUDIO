"""Branded identifiers shared across bounded contexts."""

from __future__ import annotations

from dataclasses import dataclass
from uuid import UUID, uuid4

from shared.domain.types.branded_id import BrandedId


@dataclass(frozen=True, slots=True, kw_only=True)
class ProjectId(BrandedId):
    """Identifier for a Project Brain aggregate."""


@dataclass(frozen=True, slots=True, kw_only=True)
class DecisionId(BrandedId):
    """Identifier for an immutable Decision entity."""


@dataclass(frozen=True, slots=True, kw_only=True)
class DocumentId(BrandedId):
    """Identifier for a Document entity."""


@dataclass(frozen=True, slots=True, kw_only=True)
class GeometryId(BrandedId):
    """Identifier for a GeometryReference value object."""


@dataclass(frozen=True, slots=True, kw_only=True)
class ConstraintId(BrandedId):
    """Identifier for a Constraint entity."""


@dataclass(frozen=True, slots=True, kw_only=True)
class TaskId(BrandedId):
    """Identifier for a Task entity."""


@dataclass(frozen=True, slots=True, kw_only=True)
class MeetingId(BrandedId):
    """Identifier for a Meeting entity."""


@dataclass(frozen=True, slots=True, kw_only=True)
class ActorId(BrandedId):
    """Identifier for a Human Actor reference."""


def new_project_id(identifier: UUID | None = None) -> ProjectId:
    return ProjectId(value=str(identifier or uuid4()))


def new_decision_id(identifier: UUID | None = None) -> DecisionId:
    return DecisionId(value=str(identifier or uuid4()))


def new_document_id(identifier: UUID | None = None) -> DocumentId:
    return DocumentId(value=str(identifier or uuid4()))


def new_geometry_id(identifier: UUID | None = None) -> GeometryId:
    return GeometryId(value=str(identifier or uuid4()))


def new_constraint_id(identifier: UUID | None = None) -> ConstraintId:
    return ConstraintId(value=str(identifier or uuid4()))


def new_task_id(identifier: UUID | None = None) -> TaskId:
    return TaskId(value=str(identifier or uuid4()))


def new_meeting_id(identifier: UUID | None = None) -> MeetingId:
    return MeetingId(value=str(identifier or uuid4()))


def new_actor_id(identifier: UUID | None = None) -> ActorId:
    return ActorId(value=str(identifier or uuid4()))
