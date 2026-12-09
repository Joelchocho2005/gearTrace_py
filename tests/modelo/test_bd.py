"""Migraciones de Alembic, auditoría inalterable, pragmas y datos de demostración."""
from pathlib import Path

import pytest
from alembic import command
from alembic.config import Config
from sqlalchemy import exc, func, inspect, select, text
from sqlalchemy.orm import Session

from geartrace.nucleo_comun.base_datos import crear_motor
from geartrace.seg.Modelo.Gerente import Gerente
from geartrace.seg.Modelo.Usuario import Usuario

RAIZ_API = Path(__file__).resolve().parents[2] / "geartrace_api"


@pytest.fixture
def motor_migrado(url_temporal):
    config = Config(str(RAIZ_API / "alembic.ini"))
    config.attributes["url"] = url_temporal
    command.upgrade(config, "head")
    motor = crear_motor(url_temporal)
    yield motor
    motor.dispose()


def test_upgrade_head_crea_las_tablas_por_esquema(motor_migrado):
    tablas = set(inspect(motor_migrado).get_table_names())
    esperadas = {
        "seg_usuario", "seg_gerente", "seg_rol", "seg_permiso", "seg_sesion", "seg_registro_auditoria",
        "cli_cliente", "cli_cuenta_cliente", "cli_notificacion_servicio", "cli_solicitud_reclamo",
        "inv_articulo", "inv_categoria", "inv_caja", "inv_inventario", "inv_ajuste_stock", "inv_indicador_led",
        "ser_vehiculo", "ser_cita", "ser_orden_de_trabajo", "ser_diagnostico", "ser_actividad_servicio",
        "ser_mecanico",
        "aba_proveedor", "aba_pedido_reposicion", "aba_linea_pedido", "aba_solicitud_reposicion",
        "aba_proveedor_articulo",
        "fin_comprobante", "fin_cargo", "fin_pago", "fin_transaccion_terminal",
    }
    assert esperadas <= tablas


def test_pragmas_en_cada_conexion(motor_migrado):
    with motor_migrado.connect() as conexion:
        assert conexion.execute(text("PRAGMA foreign_keys")).scalar() == 1
        assert conexion.execute(text("PRAGMA journal_mode")).scalar() == "wal"


@pytest.mark.parametrize("sentencia", [
    "UPDATE seg_registro_auditoria SET accion = 'alterada'",
    "DELETE FROM seg_registro_auditoria",
])
def test_auditoria_inalterable(motor_migrado, sentencia):
    with motor_migrado.begin() as conexion:
        conexion.execute(text("INSERT INTO seg_registro_auditoria (accion, fechaHora) "
                              "VALUES ('inicio de sesión', '2026-12-09 10:00:00')"))
    with pytest.raises(exc.DatabaseError, match="auditoría inalterable"):
        with motor_migrado.begin() as conexion:
            conexion.execute(text(sentencia))
    with motor_migrado.connect() as conexion:
        assert conexion.execute(text("SELECT accion FROM seg_registro_auditoria")).scalar() == "inicio de sesión"


def test_datos_demo_idempotentes(motor_migrado):
    import datos_demo

    def conteos(s):
        return {t: s.execute(text(f"SELECT COUNT(*) FROM {t}")).scalar()
                for t in inspect(motor_migrado).get_table_names() if t != "alembic_version"}

    with Session(motor_migrado) as s:
        datos_demo.cargar(s)
        primera = conteos(s)
    with Session(motor_migrado) as s:
        datos_demo.cargar(s)
        assert conteos(s) == primera
    assert primera["seg_rol"] == 6 and primera["seg_usuario"] == 6
    assert primera["inv_caja"] == 5 and primera["inv_indicador_led"] == 5
    assert primera["inv_categoria"] == 3 and primera["inv_articulo"] == 10
    assert primera["aba_proveedor"] == 3 and primera["ser_vehiculo"] == 3 and primera["cli_cliente"] == 3
    assert primera["ser_mecanico"] == 3 and primera["ser_orden_de_trabajo"] == 3


def test_herencia_gerente_usuario(motor_migrado):
    import datos_demo

    with Session(motor_migrado) as s:
        datos_demo.cargar(s)
        gerente = s.scalars(select(Usuario).where(Usuario.nombreUsuario == "gerente")).one()
        assert isinstance(gerente, Gerente) and gerente.rol.nombre == "Gerente"
        assert s.scalar(select(func.count()).select_from(Gerente)) == 1
