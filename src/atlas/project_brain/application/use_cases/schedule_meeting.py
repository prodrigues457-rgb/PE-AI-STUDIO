"""Schedule meeting use case."""

from __future__ import annotations

from atlas.project_brain.application.commands.schedule_meeting import ScheduleMeetingCommand
from atlas.project_brain.application.dto.meeting_dto import MeetingDTO
from atlas.project_brain.application.ports.project_brain_repository import ProjectBrainRepository
from atlas.project_brain.application.services.event_collector import EventCollector
from atlas.project_brain.application.services.project_brain_mapper import ProjectBrainMapper
from atlas.project_brain.application.use_cases._loader import load_project_brain


class ScheduleMeetingUseCase:
    """Records a meeting on Project Brain."""

    def __init__(self, repository: ProjectBrainRepository) -> None:
        self._repository = repository

    def execute(self, command: ScheduleMeetingCommand) -> MeetingDTO:
        aggregate = load_project_brain(self._repository, command.project_id)
        meeting = aggregate.record_meeting(
            held_at=command.held_at,
            participants=command.participants,
            summary=command.summary,
            action_items=command.action_items,
            meeting_id=command.meeting_id,
        )
        self._repository.save(aggregate)
        EventCollector.collect(aggregate)
        return ProjectBrainMapper.to_meeting_dto(aggregate.id, meeting)
