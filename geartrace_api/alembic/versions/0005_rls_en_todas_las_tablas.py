"""RLS en todas las tablas: Supabase no expone ningún dato por su API REST (PostgREST)

GearTrace no usa la API de datos de Supabase: solo geartrace_api se conecta, con el usuario dueño de
las tablas (postgres), que no queda sujeto a RLS. Activar RLS sin políticas cierra el acceso a los
roles `anon` y `authenticated` de Supabase aunque alguien exponga estos esquemas por error, y quita
los avisos del Security Advisor. La auditoría inalterable (0003) sigue igual.

Revisión: 0005
Anterior: 0004
"""
from typing import Sequence, Union

from alembic import op

revision: str = "0005"
down_revision: Union[str, Sequence[str], None] = "0004"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

TABLAS = {
    "seg": ("usuario", "gerente", "rol", "permiso", "sesion", "registro_auditoria"),
    "cli": ("cliente", "cuenta_cliente", "notificacion_servicio", "solicitud_reclamo"),
    "inv": ("articulo", "categoria", "caja", "inventario", "ajuste_stock", "indicador_led"),
    "ser": ("vehiculo", "cita", "orden_de_trabajo", "diagnostico", "actividad_servicio", "mecanico"),
    "aba": ("proveedor", "pedido_reposicion", "linea_pedido", "solicitud_reposicion", "proveedor_articulo"),
    "fin": ("comprobante", "cargo", "pago", "transaccion_terminal"),
}


def _cambiar_rls(accion: str) -> None:
    for esquema, tablas in TABLAS.items():
        for tabla in tablas:
            op.execute(f"ALTER TABLE {esquema}.{tabla} {accion} ROW LEVEL SECURITY")


def upgrade() -> None:
    _cambiar_rls("ENABLE")


def downgrade() -> None:
    _cambiar_rls("DISABLE")
