"""Project Brain REST endpoints."""

from __future__ import annotations

from typing import Annotated, Any

from fastapi import APIRouter, Depends, status

from atlas.project_brain.api.dependencies import (
    get_create_project_brain_use_case,
    get_get_project_brain_use_case,
)
from atlas.project_brain.api.mappers.response_mapper import ResponseMapper
from atlas.project_brain.api.models.requests import CreateProjectBrainRequest
from atlas.project_brain.api.models.responses import ErrorResponse, ProjectBrainResponse
from atlas.project_brain.application.commands.create_project_brain import CreateProjectBrainCommand
from atlas.project_brain.application.queries.get_project_brain import GetProjectBrainByIdQuery
from atlas.project_brain.application.use_cases.create_project_brain import CreateProjectBrainUseCase
from atlas.project_brain.application.use_cases.get_project_brain import GetProjectBrainUseCase
from shared.domain.types import ActorId, ProjectId

router = APIRouter(prefix="/project-brains", tags=["project-brains"])

COMMON_ERROR_RESPONSES: dict[int | str, dict[str, Any]] = {
    400: {"model": ErrorResponse, "description": "Domain validation or business rule failure"},
    422: {"model": ErrorResponse, "description": "Request validation failure"},
    500: {"model": ErrorResponse, "description": "Unexpected server error"},
}


@router.post(
    "",
    response_model=ProjectBrainResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a Project Brain",
    responses=COMMON_ERROR_RESPONSES,
)
def create_project_brain(
    payload: CreateProjectBrainRequest,
    use_case: Annotated[CreateProjectBrainUseCase, Depends(get_create_project_brain_use_case)],
) -> ProjectBrainResponse:
    command = CreateProjectBrainCommand(
        project_name=payload.project_name,
        client_name=payload.client_name,
        created_by=ActorId(value=payload.created_by),
        client_external_reference=payload.client_external_reference,
        description=payload.description,
        budget=payload.budget,
        schedule=payload.schedule,
        event_context=payload.event_context,
    )
    dto = use_case.execute(command)
    return ResponseMapper.to_project_brain_response(dto)


@router.get(
    "/{project_id}",
    response_model=ProjectBrainResponse,
    summary="Get a Project Brain by id",
    responses={
        **COMMON_ERROR_RESPONSES,
        404: {"model": ErrorResponse, "description": "Project Brain not found"},
    },
)
def get_project_brain(
    project_id: str,
    use_case: Annotated[GetProjectBrainUseCase, Depends(get_get_project_brain_use_case)],
) -> ProjectBrainResponse:
    query = GetProjectBrainByIdQuery(project_id=ProjectId(value=project_id))
    dto = use_case.execute(query)
    return ResponseMapper.to_project_brain_response(dto)
