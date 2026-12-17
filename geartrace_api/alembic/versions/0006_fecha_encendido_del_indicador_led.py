"""fecha de encendido del indicador LED: el apagado automático cuenta tiempoLimite desde el encendido real

IndicadorLED.fechaEncendido (cambio 2 del diagrama de INV, PENDIENTES.md). Así el plazo no se
reinicia si la API se reinicia (antes contaba desde que el Planificador veía el LED encendido).

Revisión: 0006
Anterior: 0005
"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "0006"
down_revision: Union[str, Sequence[str], None] = "0005"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("indicador_led", sa.Column("fechaEncendido", sa.DateTime(timezone=True), nullable=True), schema="inv")


def downgrade() -> None:
    op.drop_column("indicador_led", "fechaEncendido", schema="inv")
