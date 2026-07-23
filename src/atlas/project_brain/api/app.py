"""FastAPI application factory."""

from __future__ import annotations

from fastapi import FastAPI

from atlas.project_brain.api.config import ApiSettings, get_api_settings
from atlas.project_brain.api.dependencies import create_container
from atlas.project_brain.api.errors import register_exception_handlers
from atlas.project_brain.api.routers import health_router, v1_router


def create_app(settings: ApiSettings | None = None) -> FastAPI:
    """Build and configure the Project Brain FastAPI application."""
    config = settings or get_api_settings()
    app = FastAPI(
        title=config.title,
        version=config.version,
        description=config.description,
        openapi_url="/openapi.json",
        docs_url="/docs",
        redoc_url="/redoc",
    )
    app.state.container = create_container()
    register_exception_handlers(app)
    app.include_router(health_router)
    app.include_router(v1_router, prefix="/api/v1")
    return app
