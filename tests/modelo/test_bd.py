"""Migraciones de Alembic, auditoría inalterable, secuencias y datos de demostración.

Las marcadas «postgres» necesitan DATABASE_URL_PRUEBAS (se saltan si no existe).
"""
import pytest
from sqlalchemy import exc, func, inspect, select, text
from sqlalchemy.orm import Session

from geartrace.nucleo_comun.base_datos import crear_motor
from geartrace.seg.Modelo.Gerente import Gerente
from geartrace.seg.Modelo.Usuario import Usuario
from geartrace.ser.Modelo.Mecanico import Mecanico

TABLAS_POR_ESQUEMA = {
    "seg": {"usuario", "gerente", "rol", "permiso", "sesion", "registro_auditoria"},
    "cli": {"cliente", "cuenta_cliente", "notificacion_servicio", "solicitud_reclamo"},
    "inv": {"articulo", "categoria", "caja", "inventario", "ajuste_stock", "indicador_led"},
    "ser": {"vehiculo", "cita", "orden_de_trabajo", "diagnostico", "actividad_servicio", "mecanico"},
    "aba": {"proveedor", "pedido_reposicion", "linea_pedido", "solicitud_reposicion", "proveedor_articulo"},
    "fin": {"comprobante", "cargo", "pago", "transaccion_terminal"},
}


def _conteos(s: Session) -> dict[str, int]:
    return {f"{esquema}.{tabla}": s.execute(text(f"SELECT COUNT(*) FROM {esquema}.{tabla}")).scalar()
            for esquema, tablas in TABLAS_POR_ESQUEMA.items() for tabla in tablas}


def test_motor_sqlite_de_pruebas_activa_claves_foraneas():
    motor = crear_motor("sqlite://")
    with motor.connect() as conexion:
        assert conexion.execute(text("PRAGMA foreign_keys")).scalar() == 1
    motor.dispose()


def test_herencia_gerente_usuario(sesion_demo):
    gerente = sesion_demo.scalars(select(Usuario).where(Usuario.nombreUsuario == "gerente")).one()
    assert isinstance(gerente, Gerente) and gerente.rol.nombre == "Gerente"
    assert sesion_demo.scalar(select(func.count()).select_from(Gerente)) == 1


@pytest.mark.postgres
def test_upgrade_head_crea_los_esquemas_y_sus_tablas(motor_postgres):
    inspector = inspect(motor_postgres)
    for esquema, tablas in TABLAS_POR_ESQUEMA.items():
        assert set(inspector.get_table_names(schema=esquema)) == tablas, esquema
    assert "alembic_version" in inspector.get_table_names(schema="public")


@pytest.mark.postgres
@pytest.mark.parametrize("sentencia", [
    "UPDATE seg.registro_auditoria SET accion = 'alterada'",
    "DELETE FROM seg.registro_auditoria",
])
def test_auditoria_inalterable(motor_postgres, sentencia):
    with motor_postgres.begin() as conexion:
        conexion.execute(text('INSERT INTO seg.registro_auditoria (accion, "fechaHora") '
                              "VALUES ('inicio de sesión', now())"))
    with pytest.raises(exc.DatabaseError, match="auditoría inalterable"):
        with motor_postgres.begin() as conexion:
            conexion.execute(text(sentencia))
    with motor_postgres.connect() as conexion:
        assert conexion.execute(text("SELECT accion FROM seg.registro_auditoria")).scalar() == "inicio de sesión"


@pytest.mark.postgres
def test_datos_demo_idempotentes(motor_postgres):
    import datos_demo

    with Session(motor_postgres) as s:
        datos_demo.cargar(s)
        primera = _conteos(s)
    with Session(motor_postgres) as s:
        datos_demo.cargar(s)
        assert _conteos(s) == primera
    assert primera["seg.rol"] == 6 and primera["seg.usuario"] == 6
    assert primera["inv.caja"] == 5 and primera["inv.indicador_led"] == 5
    assert primera["inv.categoria"] == 3 and primera["inv.articulo"] == 10
    assert primera["aba.proveedor"] == 3 and primera["ser.vehiculo"] == 3 and primera["cli.cliente"] == 3
    assert primera["ser.mecanico"] == 3 and primera["ser.orden_de_trabajo"] == 3


@pytest.mark.postgres
def test_secuencias_sincronizadas_tras_la_demo(motor_postgres):
    """Las altas sin id explícito no chocan con los id que puso la demo."""
    import datos_demo

    with Session(motor_postgres) as s:
        datos_demo.cargar(s)
        nuevo = Mecanico(nombre="Mecánico nuevo", especialidad="Frenos", disponible=True)
        s.add(nuevo)
        s.commit()
        assert nuevo.idMecanico == 4
