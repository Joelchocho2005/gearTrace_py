"""auditoría inalterable: seg.registro_auditoria es de solo inserción (RNF-SEC-03)

Revisión: 0003
Anterior: 0002
"""
from typing import Sequence, Union

from alembic import op

revision: str = "0003"
down_revision: Union[str, Sequence[str], None] = "0002"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute(
        """
        CREATE OR REPLACE FUNCTION seg.impedir_cambio_auditoria() RETURNS trigger
        LANGUAGE plpgsql AS $$
        BEGIN
            RAISE EXCEPTION 'auditoría inalterable';
        END;
        $$
        """
    )
    op.execute(
        """
        CREATE TRIGGER registro_auditoria_inalterable
        BEFORE UPDATE OR DELETE ON seg.registro_auditoria
        FOR EACH ROW EXECUTE FUNCTION seg.impedir_cambio_auditoria()
        """
    )


def downgrade() -> None:
    op.execute("DROP TRIGGER IF EXISTS registro_auditoria_inalterable ON seg.registro_auditoria")
    op.execute("DROP FUNCTION IF EXISTS seg.impedir_cambio_auditoria()")
