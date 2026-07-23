"""SQLAlchemy ORM models for Project Brain persistence."""

from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, Integer, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.types import JSON


class Base(DeclarativeBase):
    """Declarative base for Project Brain infrastructure persistence."""


class ProjectBrainRow(Base):
    """Whole-aggregate snapshot storage row."""

    __tablename__ = "project_brains"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    snapshot_version: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    aggregate_data: Mapped[dict[str, object]] = mapped_column(JSON, nullable=False)
