"""Drop the time log: progress is tracked by tasks, not by hours spent.

Revision ID: 0003
Revises: 0002
Create Date: 2026-12-04 18:00:00

"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = "0003"
down_revision: str | Sequence[str] | None = "0002"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

Hours = sa.Numeric(precision=6, scale=2, asdecimal=False)


def upgrade() -> None:
    op.drop_index(op.f("ix_time_entries_week_id"), table_name="time_entries")
    op.drop_table("time_entries")
    op.drop_table("categories")


def downgrade() -> None:
    # Recreates the empty tables as revision 0002 left them; run `tracker import`
    # with a roadmap that still has the typical-week table to refill categories.
    op.create_table(
        "categories",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("name", sa.Text(), nullable=False),
        sa.Column("recommended_hours", Hours, nullable=False),
        sa.Column("position", sa.Integer(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("name"),
    )
    op.create_table(
        "time_entries",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("day", sa.Date(), nullable=False),
        sa.Column("week_id", sa.Integer(), nullable=False),
        sa.Column("hours", Hours, nullable=False),
        sa.Column("category_id", sa.Integer(), nullable=True),
        sa.Column("description", sa.Text(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.CheckConstraint("hours > 0 AND hours <= 24", name="hours_range"),
        sa.ForeignKeyConstraint(["category_id"], ["categories.id"], ondelete="RESTRICT"),
        sa.ForeignKeyConstraint(["week_id"], ["weeks.id"], ondelete="RESTRICT"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_time_entries_week_id"), "time_entries", ["week_id"], unique=False)
