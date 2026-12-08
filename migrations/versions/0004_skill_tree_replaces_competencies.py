"""Skill tree replaces the competency tracker.

Directions, skills, targets, skill tasks and quiz questions come from
skills/*.md; levels follow from quiz attempts, tasks, projects and
explanations instead of hand-set competency scores.

Revision ID: 0004
Revises: 0003
Create Date: 2026-12-08 23:24:14

"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = "0004"
down_revision: str | Sequence[str] | None = "0003"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

OLD_KINDS = "('paragraph', 'list', 'tasks', 'table', 'code', 'quote', 'tracker', 'competencies')"
NEW_KINDS = "('paragraph', 'list', 'tasks', 'table', 'code', 'quote', 'tracker')"


def upgrade() -> None:
    op.create_table(
        "directions",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("slug", sa.Text(), nullable=False),
        sa.Column("title", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column("summary", postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.Column("is_core", sa.Boolean(), nullable=False),
        sa.Column("position", sa.Integer(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("slug"),
    )
    op.create_table(
        "skills",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("slug", sa.Text(), nullable=False),
        sa.Column("direction_id", sa.Integer(), nullable=False),
        sa.Column("title", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column("description", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column("project", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column("sources", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column("position", sa.Integer(), nullable=False),
        sa.Column("project_url", sa.Text(), nullable=True),
        sa.Column("project_done_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("explanation", sa.Text(), nullable=True),
        sa.Column("explanation_at", sa.DateTime(timezone=True), nullable=True),
        sa.ForeignKeyConstraint(["direction_id"], ["directions.id"], ondelete="RESTRICT"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("slug"),
    )
    op.create_index(op.f("ix_skills_direction_id"), "skills", ["direction_id"], unique=False)
    op.create_table(
        "direction_targets",
        sa.Column("direction_id", sa.Integer(), nullable=False),
        sa.Column("skill_id", sa.Integer(), nullable=False),
        sa.Column("middle", sa.SmallInteger(), nullable=False),
        sa.Column("senior", sa.SmallInteger(), nullable=False),
        sa.Column("position", sa.Integer(), nullable=False),
        sa.CheckConstraint(
            "middle >= 0 AND middle <= senior AND senior BETWEEN 1 AND 4", name="levels_valid"
        ),
        sa.ForeignKeyConstraint(["direction_id"], ["directions.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["skill_id"], ["skills.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("direction_id", "skill_id"),
    )
    op.create_index(
        op.f("ix_direction_targets_skill_id"), "direction_targets", ["skill_id"], unique=False
    )
    op.create_table(
        "quiz_attempts",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("skill_id", sa.Integer(), nullable=False),
        sa.Column("kind", sa.Text(), nullable=False),
        sa.Column("correct", sa.SmallInteger(), nullable=False),
        sa.Column("total", sa.SmallInteger(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.CheckConstraint("kind IN ('basic', 'advanced')", name="kind_valid"),
        sa.CheckConstraint("correct BETWEEN 0 AND total AND total > 0", name="score_valid"),
        sa.ForeignKeyConstraint(["skill_id"], ["skills.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_quiz_attempts_skill_id"), "quiz_attempts", ["skill_id"], unique=False)
    op.create_table(
        "quiz_questions",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("skill_id", sa.Integer(), nullable=False),
        sa.Column("kind", sa.Text(), nullable=False),
        sa.Column("position", sa.Integer(), nullable=False),
        sa.Column("text", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column("options", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column("why", postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.CheckConstraint("kind IN ('basic', 'advanced')", name="kind_valid"),
        sa.ForeignKeyConstraint(["skill_id"], ["skills.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(
        op.f("ix_quiz_questions_skill_id"), "quiz_questions", ["skill_id"], unique=False
    )
    op.create_table(
        "skill_prerequisites",
        sa.Column("skill_id", sa.Integer(), nullable=False),
        sa.Column("requires_id", sa.Integer(), nullable=False),
        sa.Column("position", sa.Integer(), nullable=False),
        sa.CheckConstraint("skill_id <> requires_id", name="not_self"),
        sa.ForeignKeyConstraint(["requires_id"], ["skills.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["skill_id"], ["skills.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("skill_id", "requires_id"),
    )
    op.create_index(
        op.f("ix_skill_prerequisites_requires_id"),
        "skill_prerequisites",
        ["requires_id"],
        unique=False,
    )
    op.create_table(
        "skill_tasks",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("skill_id", sa.Integer(), nullable=False),
        sa.Column("position", sa.Integer(), nullable=False),
        sa.Column("text", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column("done", sa.Boolean(), server_default=sa.text("false"), nullable=False),
        sa.Column("done_at", sa.DateTime(timezone=True), nullable=True),
        sa.ForeignKeyConstraint(["skill_id"], ["skills.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_skill_tasks_skill_id"), "skill_tasks", ["skill_id"], unique=False)
    op.drop_table("score_levels")
    op.drop_table("competencies")
    # The competency table block is gone from the roadmap; `tracker import` rebuilds sections.
    op.execute("DELETE FROM blocks WHERE kind = 'competencies'")
    op.drop_constraint("kind_valid", "blocks", type_="check")
    op.create_check_constraint("kind_valid", "blocks", f"kind IN {NEW_KINDS}")


def downgrade() -> None:
    # Recreates the empty competency tables; run `tracker import` with a roadmap that
    # still has the competency tracker to refill them.
    op.drop_constraint("kind_valid", "blocks", type_="check")
    op.create_check_constraint("kind_valid", "blocks", f"kind IN {OLD_KINDS}")
    op.create_table(
        "competencies",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("name", sa.Text(), nullable=False),
        sa.Column("current", sa.SmallInteger(), nullable=False),
        sa.Column("target", sa.SmallInteger(), nullable=False),
        sa.Column("position", sa.Integer(), nullable=False),
        sa.CheckConstraint("current BETWEEN 0 AND 4", name="current_range"),
        sa.CheckConstraint("target BETWEEN 0 AND 4", name="target_range"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("name"),
    )
    op.create_table(
        "score_levels",
        sa.Column("level", sa.SmallInteger(), autoincrement=False, nullable=False),
        sa.Column("meaning", sa.Text(), nullable=False),
        sa.PrimaryKeyConstraint("level"),
    )
    op.drop_index(op.f("ix_skill_tasks_skill_id"), table_name="skill_tasks")
    op.drop_table("skill_tasks")
    op.drop_index(op.f("ix_skill_prerequisites_requires_id"), table_name="skill_prerequisites")
    op.drop_table("skill_prerequisites")
    op.drop_index(op.f("ix_quiz_questions_skill_id"), table_name="quiz_questions")
    op.drop_table("quiz_questions")
    op.drop_index(op.f("ix_quiz_attempts_skill_id"), table_name="quiz_attempts")
    op.drop_table("quiz_attempts")
    op.drop_index(op.f("ix_direction_targets_skill_id"), table_name="direction_targets")
    op.drop_table("direction_targets")
    op.drop_index(op.f("ix_skills_direction_id"), table_name="skills")
    op.drop_table("skills")
    op.drop_table("directions")
