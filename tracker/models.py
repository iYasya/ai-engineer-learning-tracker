"""Database schema.

Plan content (stages, weeks, sections, blocks, tasks, reference tables) is
loaded from the roadmap Markdown, the skill tree (directions, skills, targets,
skill tasks, quiz questions) from skills/*.md. Progress (task state, week
status, tracker values, reviews, quiz attempts, skill projects and
explanations) is written by the app and survives re-imports.
"""

from __future__ import annotations

from datetime import datetime
from typing import Any

from sqlalchemy import (
    Boolean,
    CheckConstraint,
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
MAX_LEVEL = 4
QUIZ_KINDS = ("basic", "advanced")

# Section roles that the app looks up.
ROLE_DOD = "dod"

# Block kinds. "tracker" is a placeholder rendered from live data.
BLOCK_KINDS = ("paragraph", "list", "tasks", "table", "code", "quote", "tracker")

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


class Review(Base):
    __tablename__ = "reviews"

    week_id: Mapped[int] = mapped_column(
        ForeignKey("weeks.id", ondelete="CASCADE"), primary_key=True
    )
    text: Mapped[str] = mapped_column(Text)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )


# --- skill tree ------------------------------------------------------------------

# A bilingual text: {"uk": ..., "en": ...}.
I18n = dict[str, str]


class Direction(Base):
    """A group of skills from one skills/*.md file; the core trunk is the one with is_core."""

    __tablename__ = "directions"

    id: Mapped[int] = mapped_column(primary_key=True)
    slug: Mapped[str] = mapped_column(Text, unique=True)
    title: Mapped[I18n] = mapped_column(JSONB)
    summary: Mapped[I18n | None] = mapped_column(JSONB)
    is_core: Mapped[bool] = mapped_column(Boolean)
    position: Mapped[int] = mapped_column(Integer)

    targets: Mapped[list[DirectionTarget]] = relationship(
        back_populates="direction",
        order_by="DirectionTarget.position",
        cascade="all, delete-orphan",
        passive_deletes=True,
        lazy="raise",
    )


class Skill(Base):
    __tablename__ = "skills"

    id: Mapped[int] = mapped_column(primary_key=True)
    slug: Mapped[str] = mapped_column(Text, unique=True)
    direction_id: Mapped[int] = mapped_column(
        ForeignKey("directions.id", ondelete="RESTRICT"), index=True
    )
    title: Mapped[I18n] = mapped_column(JSONB)
    description: Mapped[I18n] = mapped_column(JSONB)
    project: Mapped[I18n] = mapped_column(JSONB)
    sources: Mapped[list[dict[str, str]]] = mapped_column(JSONB)
    position: Mapped[int] = mapped_column(Integer)
    # Progress.
    project_url: Mapped[str | None] = mapped_column(Text)
    project_done_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    explanation: Mapped[str | None] = mapped_column(Text)
    explanation_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    direction: Mapped[Direction] = relationship(lazy="raise")
    tasks: Mapped[list[SkillTask]] = relationship(
        back_populates="skill",
        order_by="SkillTask.position",
        cascade="all, delete-orphan",
        passive_deletes=True,
        lazy="raise",
    )


class SkillPrerequisite(Base):
    __tablename__ = "skill_prerequisites"
    __table_args__ = (CheckConstraint("skill_id <> requires_id", name="not_self"),)

    skill_id: Mapped[int] = mapped_column(
        ForeignKey("skills.id", ondelete="CASCADE"), primary_key=True
    )
    requires_id: Mapped[int] = mapped_column(
        ForeignKey("skills.id", ondelete="CASCADE"), primary_key=True, index=True
    )
    position: Mapped[int] = mapped_column(Integer)


class DirectionTarget(Base):
    __tablename__ = "direction_targets"
    __table_args__ = (
        CheckConstraint(
            f"middle >= 0 AND middle <= senior AND senior BETWEEN 1 AND {MAX_LEVEL}",
            name="levels_valid",
        ),
    )

    direction_id: Mapped[int] = mapped_column(
        ForeignKey("directions.id", ondelete="CASCADE"), primary_key=True
    )
    skill_id: Mapped[int] = mapped_column(
        ForeignKey("skills.id", ondelete="CASCADE"), primary_key=True, index=True
    )
    middle: Mapped[int] = mapped_column(SmallInteger)
    senior: Mapped[int] = mapped_column(SmallInteger)
    position: Mapped[int] = mapped_column(Integer)

    direction: Mapped[Direction] = relationship(back_populates="targets", lazy="raise")


class SkillTask(Base):
    __tablename__ = "skill_tasks"

    id: Mapped[int] = mapped_column(primary_key=True)
    skill_id: Mapped[int] = mapped_column(ForeignKey("skills.id", ondelete="CASCADE"), index=True)
    position: Mapped[int] = mapped_column(Integer)
    text: Mapped[I18n] = mapped_column(JSONB)
    done: Mapped[bool] = mapped_column(default=False, server_default=false())
    done_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    skill: Mapped[Skill] = relationship(back_populates="tasks", lazy="raise")


class QuizQuestion(Base):
    __tablename__ = "quiz_questions"
    __table_args__ = (CheckConstraint(f"kind IN {_in(QUIZ_KINDS)}", name="kind_valid"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    skill_id: Mapped[int] = mapped_column(ForeignKey("skills.id", ondelete="CASCADE"), index=True)
    kind: Mapped[str] = mapped_column(Text)
    position: Mapped[int] = mapped_column(Integer)
    text: Mapped[I18n] = mapped_column(JSONB)
    # [{"text": {"uk": ..., "en": ...}, "correct": bool}, ...]
    options: Mapped[list[dict[str, Any]]] = mapped_column(JSONB)
    why: Mapped[I18n | None] = mapped_column(JSONB)


class QuizAttempt(Base):
    __tablename__ = "quiz_attempts"
    __table_args__ = (
        CheckConstraint(f"kind IN {_in(QUIZ_KINDS)}", name="kind_valid"),
        CheckConstraint("correct BETWEEN 0 AND total AND total > 0", name="score_valid"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    skill_id: Mapped[int] = mapped_column(ForeignKey("skills.id", ondelete="CASCADE"), index=True)
    kind: Mapped[str] = mapped_column(Text)
    correct: Mapped[int] = mapped_column(SmallInteger)
    total: Mapped[int] = mapped_column(SmallInteger)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
