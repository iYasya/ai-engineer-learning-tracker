"""A portfolio project lists the level it needs of each skill: skills becomes a list of
{"slug", "level"}. Existing rows get level 2 until the next `tracker import`.

Revision ID: 0007
Revises: 0006
Create Date: 2026-12-12 18:00:00

"""

from collections.abc import Sequence

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "0007"
down_revision: str | Sequence[str] | None = "0006"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.execute(
        "UPDATE portfolio_projects SET skills = COALESCE("
        "(SELECT jsonb_agg(jsonb_build_object('slug', s, 'level', 2) ORDER BY n) "
        "FROM jsonb_array_elements_text(skills) WITH ORDINALITY AS e(s, n)), '[]'::jsonb)"
    )


def downgrade() -> None:
    op.execute(
        "UPDATE portfolio_projects SET skills = COALESCE("
        "(SELECT jsonb_agg(e.value->'slug' ORDER BY n) "
        "FROM jsonb_array_elements(skills) WITH ORDINALITY AS e(value, n)), '[]'::jsonb)"
    )
