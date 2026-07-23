"""HTTP request models."""

from __future__ import annotations

from pydantic import BaseModel, Field


class CreateProjectBrainRequest(BaseModel):
    """Payload to create a Project Brain."""

    project_name: str = Field(min_length=1, examples=["Harbor Tower"])
    client_name: str = Field(min_length=1, examples=["Acme Corp"])
    created_by: str = Field(min_length=1, examples=["architect-001"])
    client_external_reference: str | None = None
    description: str | None = None
    budget: str | None = None
    schedule: str | None = None
    event_context: str | None = None
