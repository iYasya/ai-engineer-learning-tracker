"""Keep a category that time entries point to (RESTRICT instead of SET NULL).

Revision ID: 0002
Revises: 0001
Create Date: 2026-12-04 16:00:00

"""

from collections.abc import Sequence

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "0002"
down_revision: str | Sequence[str] | None = "0001"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

FK = "time_entries_category_id_fkey"


def upgrade() -> None:
    op.drop_constraint(FK, "time_entries", type_="foreignkey")
    op.create_foreign_key(
        FK, "time_entries", "categories", ["category_id"], ["id"], ondelete="RESTRICT"
    )


def downgrade() -> None:
    op.drop_constraint(FK, "time_entries", type_="foreignkey")
    op.create_foreign_key(
        FK, "time_entries", "categories", ["category_id"], ["id"], ondelete="SET NULL"
    )
