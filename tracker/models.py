"""Database schema.

Plan content (stages, weeks, sections, blocks, tasks, reference tables) is
loaded from the roadmap Markdown by the importer. Progress (task state, week
status, competency scores, tracker values, time entries, reviews) is written by
the app and survives re-imports.
"""

from __future__ import annotations

from datetime import date, datetime
from typing import Any

from sqlalchemy import (
    CheckConstraint,
    Date,
    DateTime,
    ForeignKey,
    Integer,
    Numeric,
    SmallInteger,
    Text,
    false,
    func,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

STATUSES = ("Not started", "In progress", "Blocked", "Done")
MAX_SCORE = 4

# Section roles that the app looks up.
ROLE_DOD = "dod"

# Block kinds. "tracker" and "competencies" are placeholders rendered from live data.
BLOCK_KINDS = ("paragraph", "list", "tasks", "table", "code", "quote", "tracker", "competencies")

# Keys of the settings table.
SETTING_TITLE = "title"
SETTING_SUBTITLE = "subtitle"
SETTING_REVIEW_TEMPLATE = "review_template"
SETTING_PROJECTS = "tracker.projects"
SETTING_STAGE = "tracker.stage"
EDITABLE_SETTINGS = (SETTING_PROJECTS, SETTING_STAGE)

Hours = Numeric(6, 2, asdecimal=False)


def _in(values: tuple[str, ...]) -> str:
    return "(" + ", ".join(f"'{v}'" for v in values) + ")"


class Base(DeclarativeBase):
    pass


class Setting(Base):
    __tablename__ = "settings"

    key: Mapped[str] = mapped_column(Text, primary_key=True)
    value: Mapped[str] = mapped_column(Text)


class Stage(Base):
    __tablename__ = "stages"

    id: Mapped[int] = mapped_column(primary_key=True)
    number: Mapped[int] = mapped_column(Integer, unique=True)
    title: Mapped[str] = mapped_column(Text)

    weeks: Mapped[list[Week]] = relationship(
        back_populates="stage", order_by="Week.number", passive_deletes=True, lazy="raise"
    )


class Week(Base):
    __tablename__ = "weeks"
    __table_args__ = (CheckConstraint(f"status IN {_in(STATUSES)}", name="status_valid"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    number: Mapped[int] = mapped_column(Integer, unique=True)
    stage_id: Mapped[int | None] = mapped_column(ForeignKey("stages.id", ondelete="SET NULL"))
    title: Mapped[str] = mapped_column(Text)
    plan_hours: Mapped[float] = mapped_column(Hours)
    checkpoint: Mapped[str | None] = mapped_column(Text)
    status: Mapped[str] = mapped_column(Text, default=STATUSES[0], server_default=STATUSES[0])
    status_changed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    stage: Mapped[Stage | None] = relationship(back_populates="weeks", lazy="raise")
    sections: Mapped[list[Section]] = relationship(
        back_populates="week", order_by="Section.position", passive_deletes=True, lazy="raise"
    )


class Section(Base):
    """A heading with its content. week_id is NULL for reference sections."""

    __tablename__ = "sections"

    id: Mapped[int] = mapped_column(primary_key=True)
    week_id: Mapped[int | None] = mapped_column(
        ForeignKey("weeks.id", ondelete="CASCADE"), index=True
    )
    level: Mapped[int] = mapped_column(SmallInteger)
    title: Mapped[str] = mapped_column(Text)
    role: Mapped[str | None] = mapped_column(Text)
    position: Mapped[int] = mapped_column(Integer)

    week: Mapped[Week | None] = relationship(back_populates="sections", lazy="raise")
    blocks: Mapped[list[Block]] = relationship(
        back_populates="section",
        order_by="Block.position",
        cascade="all, delete-orphan",
        passive_deletes=True,
        lazy="raise",
    )


class Block(Base):
    __tablename__ = "blocks"
    __table_args__ = (CheckConstraint(f"kind IN {_in(BLOCK_KINDS)}", name="kind_valid"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    section_id: Mapped[int] = mapped_column(
        ForeignKey("sections.id", ondelete="CASCADE"), index=True
    )
    position: Mapped[int] = mapped_column(Integer)
    kind: Mapped[str] = mapped_column(Text)
    data: Mapped[dict[str, Any]] = mapped_column(JSONB, default=dict, server_default="{}")

    section: Mapped[Section] = relationship(back_populates="blocks", lazy="raise")
    tasks: Mapped[list[Task]] = relationship(
        back_populates="block",
        order_by="Task.position",
        cascade="all, delete-orphan",
        passive_deletes=True,
        lazy="raise",
    )


class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(primary_key=True)
    block_id: Mapped[int] = mapped_column(ForeignKey("blocks.id", ondelete="CASCADE"), index=True)
    position: Mapped[int] = mapped_column(Integer)
    text: Mapped[str] = mapped_column(Text)
    done: Mapped[bool] = mapped_column(default=False, server_default=false())
    done_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    block: Mapped[Block] = relationship(back_populates="tasks", lazy="raise")


class Competency(Base):
    __tablename__ = "competencies"
    __table_args__ = (
        CheckConstraint(f"current BETWEEN 0 AND {MAX_SCORE}", name="current_range"),
        CheckConstraint(f"target BETWEEN 0 AND {MAX_SCORE}", name="target_range"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(Text, unique=True)
    current: Mapped[int] = mapped_column(SmallInteger)
    target: Mapped[int] = mapped_column(SmallInteger)
    position: Mapped[int] = mapped_column(Integer)


class ScoreLevel(Base):
    __tablename__ = "score_levels"

    level: Mapped[int] = mapped_column(SmallInteger, primary_key=True, autoincrement=False)
    meaning: Mapped[str] = mapped_column(Text)


class Category(Base):
    """Activity type for time entries, with the recommended hours per week."""

    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(Text, unique=True)
    recommended_hours: Mapped[float] = mapped_column(Hours)
    position: Mapped[int] = mapped_column(Integer)


class TimeEntry(Base):
    __tablename__ = "time_entries"
    __table_args__ = (CheckConstraint("hours > 0 AND hours <= 24", name="hours_range"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    day: Mapped[date] = mapped_column(Date)
    week_id: Mapped[int] = mapped_column(ForeignKey("weeks.id", ondelete="RESTRICT"), index=True)
    hours: Mapped[float] = mapped_column(Hours)
    category_id: Mapped[int | None] = mapped_column(
        ForeignKey("categories.id", ondelete="RESTRICT")
    )
    description: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    week: Mapped[Week] = relationship(lazy="raise")
    category: Mapped[Category | None] = relationship(lazy="raise")


class Review(Base):
    __tablename__ = "reviews"

    week_id: Mapped[int] = mapped_column(
        ForeignKey("weeks.id", ondelete="CASCADE"), primary_key=True
    )
    text: Mapped[str] = mapped_column(Text)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )
