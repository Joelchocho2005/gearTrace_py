"""auditoría inalterable: seg_registro_auditoria es de solo inserción (RNF-SEC-03)

Revisión: 0002
Anterior: 0001
"""
from typing import Sequence, Union

from alembic import op

revision: str = "0002"
down_revision: Union[str, Sequence[str], None] = "0001"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute(
        """
        CREATE TRIGGER seg_registro_auditoria_sin_update
        BEFORE UPDATE ON seg_registro_auditoria
        BEGIN
            SELECT RAISE(ABORT, 'auditoría inalterable');
        END;
        """
    )
    op.execute(
        """
        CREATE TRIGGER seg_registro_auditoria_sin_delete
        BEFORE DELETE ON seg_registro_auditoria
        BEGIN
            SELECT RAISE(ABORT, 'auditoría inalterable');
        END;
        """
    )


def downgrade() -> None:
    op.execute("DROP TRIGGER IF EXISTS seg_registro_auditoria_sin_delete")
    op.execute("DROP TRIGGER IF EXISTS seg_registro_auditoria_sin_update")
