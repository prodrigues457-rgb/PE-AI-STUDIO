"""HTTP routers for Project Brain API."""

from atlas.project_brain.api.routers.health import router as health_router
from atlas.project_brain.api.routers.v1 import router as v1_router

__all__ = ["health_router", "v1_router"]
