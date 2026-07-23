"""Version 1 API routes."""

from __future__ import annotations

from fastapi import APIRouter

from atlas.project_brain.api.routers.project_brain import router as project_brain_router

router = APIRouter()
router.include_router(project_brain_router)
