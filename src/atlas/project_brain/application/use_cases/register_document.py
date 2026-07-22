"""Register document use case."""

from __future__ import annotations

from atlas.project_brain.application.commands.register_document import RegisterDocumentCommand
from atlas.project_brain.application.dto.document_dto import DocumentDTO
from atlas.project_brain.application.ports.project_brain_repository import ProjectBrainRepository
from atlas.project_brain.application.services.event_collector import EventCollector
from atlas.project_brain.application.services.project_brain_mapper import ProjectBrainMapper
from atlas.project_brain.application.use_cases._loader import load_project_brain


class RegisterDocumentUseCase:
    """Registers document metadata on an existing Project Brain."""

    def __init__(self, repository: ProjectBrainRepository) -> None:
        self._repository = repository

    def execute(self, command: RegisterDocumentCommand) -> DocumentDTO:
        aggregate = load_project_brain(self._repository, command.project_id)
        document = aggregate.register_document(
            document_type=command.document_type,
            title=command.title,
            uploaded_by=command.uploaded_by,
            ingested_at=command.ingested_at,
            ingestion_status=command.ingestion_status,
            raw_content_reference=command.raw_content_reference,
            parsed_content_reference=command.parsed_content_reference,
            document_id=command.document_id,
        )
        self._repository.save(aggregate)
        EventCollector.collect(aggregate)
        return ProjectBrainMapper.to_document_dto(aggregate.id, document)
