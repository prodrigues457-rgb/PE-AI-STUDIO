"""Mapper and application service tests."""

from __future__ import annotations

from atlas.project_brain.application.services.event_collector import EventCollector
from atlas.project_brain.application.services.project_brain_mapper import ProjectBrainMapper
from atlas.project_brain.domain.events import ProjectBrainCreated
from atlas.project_brain.domain.value_objects.client_reference import ClientReference
from atlas.project_brain.domain.value_objects.workflow_stage import WorkflowStage
from shared.domain.types import new_actor_id, new_project_id


def test_project_brain_mapper_maps_aggregate_to_dto() -> None:
    from atlas.project_brain.domain.entities.project_brain import ProjectBrain

    project = ProjectBrain.create(
        project_name="Harbor Tower",
        client=ClientReference(name="Acme Corp"),
        created_by=new_actor_id(),
        project_id=new_project_id(),
    )
    dto = ProjectBrainMapper.to_project_brain_dto(project)
    assert dto.project_name == "Harbor Tower"
    assert dto.client_name == "Acme Corp"
    assert dto.workflow.current_stage == WorkflowStage.KNOWLEDGE.value


def test_event_collector_drains_domain_events() -> None:
    from atlas.project_brain.domain.entities.project_brain import ProjectBrain

    project = ProjectBrain.create(
        project_name="Harbor Tower",
        client=ClientReference(name="Acme Corp"),
        created_by=new_actor_id(),
    )
    events = EventCollector.collect(project)
    assert len(events) == 1
    assert isinstance(events[0], ProjectBrainCreated)
    assert project.domain_events == ()
