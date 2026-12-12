"""The main direction the dashboard plans around, kept in a one-row preferences table.

Revision ID: 0006
Revises: 0005
Create Date: 2026-12-12 12:00:00

"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = "0006"
down_revision: str | Sequence[str] | None = "0005"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "preferences",
        sa.Column("id", sa.SmallInteger(), nullable=False),
        sa.Column("main_direction_id", sa.Integer(), nullable=True),
        sa.CheckConstraint("id = 1", name="single_row"),
        sa.ForeignKeyConstraint(["main_direction_id"], ["directions.id"], ondelete="SET NULL"),
        sa.PrimaryKeyConstraint("id"),
    )


def downgrade() -> None:
    op.drop_table("preferences")
