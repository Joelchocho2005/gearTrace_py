"""esquemas de los seis módulos: seg, cli, inv, ser, aba, fin

Revisión: 0001
Anterior: ninguna
"""
from typing import Sequence, Union

from alembic import op

revision: str = "0001"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

ESQUEMAS = ("seg", "cli", "inv", "ser", "aba", "fin")


def upgrade() -> None:
    for esquema in ESQUEMAS:
        op.execute(f"CREATE SCHEMA IF NOT EXISTS {esquema}")


def downgrade() -> None:
    for esquema in reversed(ESQUEMAS):
        op.execute(f"DROP SCHEMA IF EXISTS {esquema}")
