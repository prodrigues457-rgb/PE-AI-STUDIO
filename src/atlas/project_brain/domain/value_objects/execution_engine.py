"""Supported geometry execution engines."""

from __future__ import annotations

from enum import StrEnum


class ExecutionEngine(StrEnum):
    """External engine that owns geometry artifacts."""

    RHINO = "rhino"
    REVIT = "revit"
    BLENDER = "blender"
    UNREAL = "unreal"
    HOUDINI = "houdini"
    WEB_VIEWER = "web_viewer"
    CLOUD = "cloud"
