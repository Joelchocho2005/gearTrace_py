"""código del pedido en cascada: el borrador cambia BOR-... por PED-YYYY-NNN al emitirse

Las FK que apuntan a aba.pedido_reposicion."codigoPedido" pasan a ON UPDATE CASCADE
(PENDIENTES.md, fase 3).

Revisión: 0004
Anterior: 0003
"""
from typing import Sequence, Union

from alembic import op

revision: str = "0004"
down_revision: Union[str, Sequence[str], None] = "0003"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

TABLAS = ("linea_pedido", "solicitud_reposicion")


def _recrear(onupdate: str | None) -> None:
    for tabla in TABLAS:
        nombre = f"{tabla}_codigoPedido_fkey"
        op.drop_constraint(nombre, tabla, schema="aba", type_="foreignkey")
        op.create_foreign_key(nombre, tabla, "pedido_reposicion", ["codigoPedido"], ["codigoPedido"],
                              source_schema="aba", referent_schema="aba", onupdate=onupdate)


def upgrade() -> None:
    _recrear("CASCADE")


def downgrade() -> None:
    _recrear(None)
