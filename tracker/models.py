"""Database schema.

Content (directions, skills, targets, skill tasks, quiz questions, portfolio
projects and their checklists) is loaded from skills/*.md and portfolio/*.md.
Progress (task and checklist state, quiz attempts, skill projects and
explanations, repository links, the main direction), the activity log and
journal notes are written by the app and survive re-imports.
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
    SmallInteger,
    Text,
    false,
    func,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

MAX_LEVEL = 4
QUIZ_KINDS = ("basic", "advanced")

# Portfolio checklist kinds: a project's own requirement, a requirement shared by
# every project (copied into each), and the job search checklist (no project).
ITEM_REQUIREMENT = "requirement"
ITEM_COMMON = "common"
ITEM_JOB = "job"
ITEM_KINDS = (ITEM_REQUIREMENT, ITEM_COMMON, ITEM_JOB)

# Activity log kinds, written by the app on every progress change.
ACT_SKILL_TASK = "skill_task"  # data: done
ACT_QUIZ = "quiz"  # data: kind, correct, total, passed
ACT_PROJECT = "project"  # data: done, url
ACT_EXPLANATION = "explanation"  # data: length
ACT_LEVEL = "level"  # data: from, to
ACT_PORTFOLIO_ITEM = "portfolio_item"  # data: done
ACT_PORTFOLIO_REPO = "portfolio_repo"  # data: url
ACTIVITY_KINDS = (
    ACT_SKILL_TASK,
    ACT_QUIZ,
    ACT_PROJECT,
    ACT_EXPLANATION,
    ACT_LEVEL,
    ACT_PORTFOLIO_ITEM,
    ACT_PORTFOLIO_REPO,
)


def _in(values: tuple[str, ...]) -> str:
    return "(" + ", ".join(f"'{v}'" for v in values) + ")"


class Base(DeclarativeBase):
    pass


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


class Preferences(Base):
    """The one row of user choices; main_direction_id is NULL until a direction is picked."""

    __tablename__ = "preferences"
    __table_args__ = (CheckConstraint("id = 1", name="single_row"),)

    id: Mapped[int] = mapped_column(SmallInteger, primary_key=True)
    main_direction_id: Mapped[int | None] = mapped_column(
        ForeignKey("directions.id", ondelete="SET NULL")
    )


# --- portfolio ---------------------------------------------------------------------


class PortfolioProject(Base):
    __tablename__ = "portfolio_projects"

    id: Mapped[int] = mapped_column(primary_key=True)
    slug: Mapped[str] = mapped_column(Text, unique=True)
    title: Mapped[I18n] = mapped_column(JSONB)
    description: Mapped[I18n] = mapped_column(JSONB)
    # [{"slug": skill slug, "level": the level the project needs to be unlocked}]
    skills: Mapped[list[dict[str, Any]]] = mapped_column(JSONB)
    position: Mapped[int] = mapped_column(Integer)
    # Progress.
    repo_url: Mapped[str | None] = mapped_column(Text)


class PortfolioItem(Base):
    """A checklist item of a project, or of the job search when project_id is NULL."""

    __tablename__ = "portfolio_items"
    __table_args__ = (
        CheckConstraint(f"kind IN {_in(ITEM_KINDS)}", name="kind_valid"),
        CheckConstraint(f"(project_id IS NULL) = (kind = '{ITEM_JOB}')", name="owner_valid"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    project_id: Mapped[int | None] = mapped_column(
        ForeignKey("portfolio_projects.id", ondelete="CASCADE"), index=True
    )
    kind: Mapped[str] = mapped_column(Text)
    position: Mapped[int] = mapped_column(Integer)
    text: Mapped[I18n] = mapped_column(JSONB)
    done: Mapped[bool] = mapped_column(default=False, server_default=false())
    done_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


# --- journal -----------------------------------------------------------------------


class Activity(Base):
    """One progress change. subject keeps the bilingual title of what changed, so an
    entry stays readable after a re-import replaces or removes the skill or task."""

    __tablename__ = "activity"
    __table_args__ = (CheckConstraint(f"kind IN {_in(ACTIVITY_KINDS)}", name="kind_valid"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), index=True
    )
    kind: Mapped[str] = mapped_column(Text)
    skill_id: Mapped[int | None] = mapped_column(
        ForeignKey("skills.id", ondelete="SET NULL"), index=True
    )
    project_id: Mapped[int | None] = mapped_column(
        ForeignKey("portfolio_projects.id", ondelete="SET NULL"), index=True
    )
    subject: Mapped[I18n] = mapped_column(JSONB)
    data: Mapped[dict[str, Any]] = mapped_column(JSONB, default=dict, server_default="{}")


class JournalNote(Base):
    __tablename__ = "journal_notes"

    id: Mapped[int] = mapped_column(primary_key=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), index=True
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )
    text: Mapped[str] = mapped_column(Text)
    skills: Mapped[list[str]] = mapped_column(JSONB, default=list, server_default="[]")
