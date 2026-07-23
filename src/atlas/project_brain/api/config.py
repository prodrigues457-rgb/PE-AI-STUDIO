"""API configuration for Project Brain."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ApiSettings:
    """Presentation-layer settings for the FastAPI application."""

    title: str = "PE AI Studio — Project Brain API"
    version: str = "0.1.0"
    description: str = (
        "Presentation layer for the Project Brain bounded context. Knowledge before geometry."
    )


def get_api_settings() -> ApiSettings:
    """Return default API settings."""
    return ApiSettings()
