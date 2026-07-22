"""Record decision use case."""

from __future__ import annotations

from atlas.project_brain.application.commands.record_decision import RecordDecisionCommand
from atlas.project_brain.application.dto.decision_dto import DecisionDTO
from atlas.project_brain.application.ports.project_brain_repository import ProjectBrainRepository
from atlas.project_brain.application.services.event_collector import EventCollector
from atlas.project_brain.application.services.project_brain_mapper import ProjectBrainMapper
from atlas.project_brain.application.use_cases._loader import load_project_brain


class RecordDecisionUseCase:
    """Records an immutable human decision on Project Brain."""

    def __init__(self, repository: ProjectBrainRepository) -> None:
        self._repository = repository

    def execute(self, command: RecordDecisionCommand) -> DecisionDTO:
        aggregate = load_project_brain(self._repository, command.project_id)
        source_references = tuple(reference.to_domain() for reference in command.source_references)
        decision = aggregate.record_decision(
            author_id=command.author_id,
            question=command.question,
            rationale=command.rationale,
            alternatives_considered=command.alternatives_considered,
            outcome=command.outcome,
            recorded_at=command.recorded_at,
            source_references=source_references,
            assisted_by_ai=command.assisted_by_ai,
            supersedes=command.supersedes,
            decision_id=command.decision_id,
        )
        self._repository.save(aggregate)
        EventCollector.collect(aggregate)
        return ProjectBrainMapper.to_decision_dto(aggregate.id, decision)
