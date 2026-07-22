"""Project Brain aggregate root."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime

from atlas.project_brain.domain.entities.constraint import Constraint
from atlas.project_brain.domain.entities.decision import Decision
from atlas.project_brain.domain.entities.document import Document
from atlas.project_brain.domain.entities.meeting import Meeting
from atlas.project_brain.domain.entities.task import Task
from atlas.project_brain.domain.events import (
    ConstraintAdded,
    DecisionRecorded,
    DocumentRegistered,
    GeometryReferenceRegistered,
    MeetingRecorded,
    ProjectBrainCreated,
    ProjectStageBlocked,
    TaskCreated,
    WorkflowAdvanced,
)
from atlas.project_brain.domain.services.authorship_guard import AuthorshipGuard
from atlas.project_brain.domain.value_objects.brand_profile import BrandProfile
from atlas.project_brain.domain.value_objects.client_reference import ClientReference
from atlas.project_brain.domain.value_objects.constraint_category import ConstraintCategory
from atlas.project_brain.domain.value_objects.constraint_severity import ConstraintSeverity
from atlas.project_brain.domain.value_objects.document_type import DocumentType
from atlas.project_brain.domain.value_objects.execution_engine import ExecutionEngine
from atlas.project_brain.domain.value_objects.geometry_reference import GeometryReference
from atlas.project_brain.domain.value_objects.ingestion_status import IngestionStatus
from atlas.project_brain.domain.value_objects.project_brain_snapshot import ProjectBrainSnapshot
from atlas.project_brain.domain.value_objects.project_identity import ProjectIdentity
from atlas.project_brain.domain.value_objects.project_lifecycle_status import (
    ProjectLifecycleStatus,
)
from atlas.project_brain.domain.value_objects.source_reference import SourceReference
from atlas.project_brain.domain.value_objects.task_status import TaskStatus
from atlas.project_brain.domain.value_objects.workflow_stage import WorkflowStage
from atlas.project_brain.domain.value_objects.workflow_state import WorkflowState
from shared.domain.aggregate_root import AggregateRoot
from shared.domain.errors import BusinessRuleViolationError, InvariantViolationError
from shared.domain.types import (
    ActorId,
    ConstraintId,
    DecisionId,
    DocumentId,
    GeometryId,
    MeetingId,
    ProjectId,
    TaskId,
    new_constraint_id,
    new_decision_id,
    new_document_id,
    new_geometry_id,
    new_meeting_id,
    new_project_id,
    new_task_id,
)


@dataclass(kw_only=True, slots=True, eq=False)
class ProjectBrain(AggregateRoot[ProjectId]):
    """Canonical aggregate root for one architectural project."""

    identity: ProjectIdentity
    client: ClientReference
    created_by: ActorId
    created_at: datetime
    status: ProjectLifecycleStatus
    workflow_state: WorkflowState = field(default_factory=WorkflowState)
    brand_profile: BrandProfile | None = None
    _documents: list[Document] = field(default_factory=list, init=False, repr=False, compare=False)
    _decisions: list[Decision] = field(default_factory=list, init=False, repr=False, compare=False)
    _constraints: list[Constraint] = field(
        default_factory=list,
        init=False,
        repr=False,
        compare=False,
    )
    _tasks: list[Task] = field(default_factory=list, init=False, repr=False, compare=False)
    _meetings: list[Meeting] = field(default_factory=list, init=False, repr=False, compare=False)
    _geometry_references: list[GeometryReference] = field(
        default_factory=list,
        init=False,
        repr=False,
        compare=False,
    )

    @property
    def documents(self) -> tuple[Document, ...]:
        return tuple(self._documents)

    @property
    def decisions(self) -> tuple[Decision, ...]:
        return tuple(self._decisions)

    @property
    def constraints(self) -> tuple[Constraint, ...]:
        return tuple(self._constraints)

    @property
    def tasks(self) -> tuple[Task, ...]:
        return tuple(self._tasks)

    @property
    def meetings(self) -> tuple[Meeting, ...]:
        return tuple(self._meetings)

    @property
    def geometry_references(self) -> tuple[GeometryReference, ...]:
        return tuple(self._geometry_references)

    @classmethod
    def create(
        cls,
        *,
        project_name: str,
        client: ClientReference,
        created_by: ActorId,
        description: str | None = None,
        budget: str | None = None,
        schedule: str | None = None,
        event_context: str | None = None,
        project_id: ProjectId | None = None,
        created_at: datetime | None = None,
    ) -> ProjectBrain:
        identity = ProjectIdentity(
            name=project_name,
            description=description,
            budget=budget,
            schedule=schedule,
            event_context=event_context,
        )
        aggregate = cls(
            id=project_id or new_project_id(),
            identity=identity,
            client=client,
            created_by=created_by,
            created_at=created_at or datetime.now(tz=UTC),
            status=ProjectLifecycleStatus.ACTIVE,
        )
        aggregate.record_event(
            ProjectBrainCreated(
                project_id=aggregate.id,
                project_name=identity.name,
                client=client,
                created_by=created_by,
            )
        )
        return aggregate

    def register_document(
        self,
        *,
        document_type: DocumentType,
        title: str,
        uploaded_by: ActorId,
        ingested_at: datetime | None = None,
        ingestion_status: IngestionStatus = IngestionStatus.PENDING,
        raw_content_reference: str | None = None,
        parsed_content_reference: str | None = None,
        document_id: DocumentId | None = None,
    ) -> Document:
        self.ensure_active()
        document = Document(
            id=document_id or new_document_id(),
            document_type=document_type,
            title=title,
            uploaded_by=uploaded_by,
            ingested_at=ingested_at or datetime.now(tz=UTC),
            ingestion_status=ingestion_status,
            raw_content_reference=raw_content_reference,
            parsed_content_reference=parsed_content_reference,
        )
        self._ensure_unique_document_id(document.id)
        self._documents.append(document)
        self.record_event(
            DocumentRegistered(
                project_id=self.id,
                document_id=document.id,
                document_type=document.document_type,
                title=document.title,
                uploaded_by=document.uploaded_by,
                registered_at=document.ingested_at,
            )
        )
        return document

    def update_document_ingestion_status(
        self,
        document_id: DocumentId,
        new_status: IngestionStatus,
    ) -> None:
        self.ensure_active()
        document = self._get_document(document_id)
        document.transition_ingestion_status(new_status)

    def record_decision(
        self,
        *,
        author_id: ActorId,
        question: str,
        rationale: str,
        alternatives_considered: tuple[str, ...],
        outcome: str,
        recorded_at: datetime | None = None,
        source_references: tuple[SourceReference, ...] = (),
        assisted_by_ai: bool = False,
        supersedes: DecisionId | None = None,
        decision_id: DecisionId | None = None,
    ) -> Decision:
        self.ensure_active()
        authorship = AuthorshipGuard.ensure_human_author(
            author_id,
            assisted_by_ai=assisted_by_ai,
        )
        if supersedes is not None:
            self._get_decision(supersedes)
        decision = Decision(
            id=decision_id or new_decision_id(),
            authorship=authorship,
            recorded_at=recorded_at or datetime.now(tz=UTC),
            question=question,
            rationale=rationale,
            alternatives_considered=alternatives_considered,
            outcome=outcome,
            source_references=source_references,
            supersedes=supersedes,
        )
        self._ensure_unique_decision_id(decision.id)
        self._decisions.append(decision)
        self.record_event(
            DecisionRecorded(
                project_id=self.id,
                decision_id=decision.id,
                author_id=authorship.author_id,
                recorded_at=decision.recorded_at,
                supersedes=supersedes,
            )
        )
        return decision

    def add_constraint(
        self,
        *,
        description: str,
        category: ConstraintCategory,
        severity: ConstraintSeverity,
        source_references: tuple[SourceReference, ...],
        recorded_by: ActorId,
        recorded_at: datetime | None = None,
        constraint_id: ConstraintId | None = None,
    ) -> Constraint:
        self.ensure_active()
        constraint = Constraint(
            id=constraint_id or new_constraint_id(),
            description=description,
            category=category,
            severity=severity,
            source_references=source_references,
            recorded_by=recorded_by,
            recorded_at=recorded_at or datetime.now(tz=UTC),
        )
        self._ensure_unique_constraint_id(constraint.id)
        self._constraints.append(constraint)
        self.record_event(
            ConstraintAdded(
                project_id=self.id,
                constraint_id=constraint.id,
                category=constraint.category,
                severity=constraint.severity,
                recorded_by=constraint.recorded_by,
                recorded_at=constraint.recorded_at,
            )
        )
        return constraint

    def create_task(
        self,
        *,
        title: str,
        assignee: ActorId,
        workflow_stage: WorkflowStage,
        linked_decision_id: DecisionId | None = None,
        linked_constraint_id: ConstraintId | None = None,
        status: TaskStatus = TaskStatus.OPEN,
        blocked_by: tuple[TaskId, ...] = (),
        task_id: TaskId | None = None,
    ) -> Task:
        self.ensure_active()
        task = Task(
            id=task_id or new_task_id(),
            title=title,
            assignee=assignee,
            workflow_stage=workflow_stage,
            status=status,
            linked_decision_id=linked_decision_id,
            linked_constraint_id=linked_constraint_id,
            blocked_by=blocked_by,
        )
        self._ensure_unique_task_id(task.id)
        self._tasks.append(task)
        self.record_event(
            TaskCreated(
                project_id=self.id,
                task_id=task.id,
                assignee=task.assignee,
                workflow_stage=task.workflow_stage,
                status=task.status,
            )
        )
        return task

    def update_task_status(self, task_id: TaskId, new_status: TaskStatus) -> None:
        self.ensure_active()
        task = self._get_task(task_id)
        task.transition_status(new_status)

    def record_meeting(
        self,
        *,
        held_at: datetime,
        participants: tuple[ActorId, ...],
        summary: str,
        action_items: tuple[str, ...] = (),
        meeting_id: MeetingId | None = None,
    ) -> Meeting:
        self.ensure_active()
        meeting = Meeting(
            id=meeting_id or new_meeting_id(),
            held_at=held_at,
            participants=participants,
            summary=summary,
            action_items=action_items,
        )
        self._ensure_unique_meeting_id(meeting.id)
        self._meetings.append(meeting)
        self.record_event(
            MeetingRecorded(
                project_id=self.id,
                meeting_id=meeting.id,
                held_at=meeting.held_at,
            )
        )
        return meeting

    def register_geometry_reference(
        self,
        *,
        execution_engine: ExecutionEngine,
        artifact_ref: str,
        version: str,
        created_by: ActorId,
        created_at: datetime | None = None,
        geometry_id: GeometryId | None = None,
    ) -> GeometryReference:
        self.ensure_active()
        if self.workflow_state.current_stage.comes_before(WorkflowStage.GEOMETRY):
            reason = (
                "Geometry references require the workflow to reach the Geometry stage "
                "(Constitution: knowledge before geometry)"
            )
            self.record_event(
                ProjectStageBlocked(
                    project_id=self.id,
                    from_stage=self.workflow_state.current_stage,
                    attempted_stage=WorkflowStage.GEOMETRY,
                    reason=reason,
                )
            )
            raise BusinessRuleViolationError(reason)
        reference = GeometryReference(
            id=geometry_id or new_geometry_id(),
            execution_engine=execution_engine,
            artifact_ref=artifact_ref,
            version=version,
            created_at=created_at or datetime.now(tz=UTC),
            created_by=created_by,
        )
        self._ensure_unique_geometry_id(reference.id)
        self._geometry_references.append(reference)
        self.record_event(
            GeometryReferenceRegistered(
                project_id=self.id,
                geometry_id=reference.id,
                execution_engine=reference.execution_engine,
                artifact_ref=reference.artifact_ref,
                created_by=reference.created_by,
                created_at=reference.created_at,
            )
        )
        return reference

    def set_brand_profile(self, brand_profile: BrandProfile) -> None:
        self.ensure_active()
        self.brand_profile = brand_profile

    def update_brand_profile(
        self,
        *,
        brand_name: str | None = None,
        color_palette: tuple[str, ...] | None = None,
        typography: str | None = None,
        tone_of_voice: str | None = None,
        spatial_guidelines: str | None = None,
    ) -> None:
        self.ensure_active()
        if self.brand_profile is None:
            msg = f"Brand profile is not set on Project Brain {self.id}"
            raise InvariantViolationError(msg)
        self.brand_profile = self.brand_profile.update(
            brand_name=brand_name,
            color_palette=color_palette,
            typography=typography,
            tone_of_voice=tone_of_voice,
            spatial_guidelines=spatial_guidelines,
        )

    def advance_workflow_stage(self, *, occurred_at: datetime | None = None) -> None:
        self.ensure_active()
        current_stage = self.workflow_state.current_stage
        next_stage = current_stage.next_stage()
        if next_stage is None:
            msg = f"Workflow is already at final stage {current_stage}"
            raise InvariantViolationError(msg)
        reason = self._workflow_prerequisite_violation(next_stage)
        if reason is not None:
            self.record_event(
                ProjectStageBlocked(
                    project_id=self.id,
                    from_stage=current_stage,
                    attempted_stage=next_stage,
                    reason=reason,
                )
            )
            raise BusinessRuleViolationError(reason)
        timestamp = occurred_at or datetime.now(tz=UTC)
        new_state = self.workflow_state.advance(occurred_at=timestamp)
        self.workflow_state = new_state
        transition = new_state.history[-1]
        self.record_event(
            WorkflowAdvanced(
                project_id=self.id,
                from_stage=transition.from_stage,
                to_stage=transition.to_stage,
            )
        )

    def to_canonical_view(self) -> ProjectBrainSnapshot:
        return ProjectBrainSnapshot(
            project_id=self.id,
            identity=self.identity,
            client=self.client,
            created_by=self.created_by,
            created_at=self.created_at,
            status=self.status,
            workflow_state=self.workflow_state,
            brand_profile=self.brand_profile,
            documents=self.documents,
            decisions=self.decisions,
            constraints=self.constraints,
            tasks=self.tasks,
            meetings=self.meetings,
            geometry_references=self.geometry_references,
        )

    def ensure_active(self) -> None:
        if self.status != ProjectLifecycleStatus.ACTIVE:
            msg = f"Project Brain {self.id} is not active"
            raise InvariantViolationError(msg)

    def _workflow_prerequisite_violation(self, target_stage: WorkflowStage) -> str | None:
        if target_stage is WorkflowStage.UNDERSTANDING:
            if not any(
                document.ingestion_status is IngestionStatus.PARSED for document in self._documents
            ):
                return "At least one document ingested with Parsed status is required"
        elif target_stage is WorkflowStage.PLANNING:
            if not self._constraints:
                return "At least one constraint is required before Planning"
        elif target_stage is WorkflowStage.ARCHITECTURE:
            if not self._decisions:
                return "At least one human decision is required before Architecture"
        elif target_stage is WorkflowStage.PARAMETRIC_STRATEGY:
            if not self._decisions:
                return (
                    "An approved architectural plan decision is required "
                    "before Parametric Strategy"
                )
        elif target_stage is WorkflowStage.GEOMETRY:
            if not self._decisions:
                return "An approved parametric strategy decision is required before Geometry"
        elif target_stage is WorkflowStage.DOCUMENTATION and not self._geometry_references:
            return "At least one geometry reference is required before Documentation"
        elif target_stage is WorkflowStage.PRESENTATION and not self._geometry_references:
            return "Documentation requirements must be met before Presentation"
        return None

    def _get_document(self, document_id: DocumentId) -> Document:
        for document in self._documents:
            if document.id == document_id:
                return document
        msg = f"Document {document_id} not found on Project Brain {self.id}"
        raise InvariantViolationError(msg)

    def _get_decision(self, decision_id: DecisionId) -> Decision:
        for decision in self._decisions:
            if decision.id == decision_id:
                return decision
        msg = f"Decision {decision_id} not found on Project Brain {self.id}"
        raise InvariantViolationError(msg)

    def _get_task(self, task_id: TaskId) -> Task:
        for task in self._tasks:
            if task.id == task_id:
                return task
        msg = f"Task {task_id} not found on Project Brain {self.id}"
        raise InvariantViolationError(msg)

    def _ensure_unique_document_id(self, document_id: DocumentId) -> None:
        if any(document.id == document_id for document in self._documents):
            msg = f"Document {document_id} already exists on Project Brain {self.id}"
            raise InvariantViolationError(msg)

    def _ensure_unique_decision_id(self, decision_id: DecisionId) -> None:
        if any(decision.id == decision_id for decision in self._decisions):
            msg = f"Decision {decision_id} already exists on Project Brain {self.id}"
            raise InvariantViolationError(msg)

    def _ensure_unique_constraint_id(self, constraint_id: ConstraintId) -> None:
        if any(constraint.id == constraint_id for constraint in self._constraints):
            msg = f"Constraint {constraint_id} already exists on Project Brain {self.id}"
            raise InvariantViolationError(msg)

    def _ensure_unique_task_id(self, task_id: TaskId) -> None:
        if any(task.id == task_id for task in self._tasks):
            msg = f"Task {task_id} already exists on Project Brain {self.id}"
            raise InvariantViolationError(msg)

    def _ensure_unique_meeting_id(self, meeting_id: MeetingId) -> None:
        if any(meeting.id == meeting_id for meeting in self._meetings):
            msg = f"Meeting {meeting_id} already exists on Project Brain {self.id}"
            raise InvariantViolationError(msg)

    def _ensure_unique_geometry_id(self, geometry_id: GeometryId) -> None:
        if any(reference.id == geometry_id for reference in self._geometry_references):
            msg = f"Geometry reference {geometry_id} already exists on Project Brain {self.id}"
            raise InvariantViolationError(msg)
