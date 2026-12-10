"""Fixtures comunes de las pruebas.

- Pruebas rápidas del Modelo: SQLite en memoria; los esquemas reales (seg, cli, inv, ser,
  aba, fin) se traducen a «sin esquema» con schema_translate_map.
- Pruebas marcadas «postgres» (migraciones desde cero, trigger de auditoría, secuencias):
  corren contra DATABASE_URL_PRUEBAS, que se borra y se migra en cada prueba. Si la
  variable no existe, se saltan.
"""
from __future__ import annotations

from pathlib import Path

import pytest
from sqlalchemy import text
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from geartrace.nucleo_comun import configuracion
from geartrace.nucleo_comun.base_datos import crear_motor
from geartrace.nucleo_comun.registro_modelos import metadata

RAIZ_API = Path(__file__).resolve().parents[1] / "geartrace_api"
SIN_ESQUEMAS = {esquema: None for esquema in configuracion.ESQUEMAS}


@pytest.fixture(autouse=True)
def bcrypt_rapido(monkeypatch):
    """En pruebas, bcrypt con costo 4 (el costo real es el de bcrypt.gensalt())."""
    import bcrypt
    import datos_demo

    monkeypatch.setattr(datos_demo, "_cifrar",
                        lambda c: bcrypt.hashpw(c.encode(), bcrypt.gensalt(rounds=4)).decode())


@pytest.fixture
def motor():
    """SQLite en memoria con todas las tablas (sin esquemas)."""
    motor = crear_motor("sqlite://", poolclass=StaticPool, connect_args={"check_same_thread": False},
                        execution_options={"schema_translate_map": SIN_ESQUEMAS})
    metadata.create_all(motor)
    yield motor
    motor.dispose()


@pytest.fixture
def sesion(motor):
    with Session(motor, expire_on_commit=False) as s:
        yield s


@pytest.fixture
def sesion_demo(sesion):
    import datos_demo

    datos_demo.cargar(sesion)
    return sesion


@pytest.fixture
def motor_postgres():
    """PostgreSQL de pruebas vacío y migrado con `alembic upgrade head`."""
    from alembic import command
    from alembic.config import Config

    url = configuracion.url_bd_pruebas()
    if not url:
        pytest.skip("DATABASE_URL_PRUEBAS no está definida: se saltan las pruebas de PostgreSQL")
    motor = crear_motor(url)
    with motor.begin() as conexion:
        conexion.execute(text(f"DROP SCHEMA IF EXISTS {', '.join(configuracion.ESQUEMAS)} CASCADE"))
        conexion.execute(text("DROP TABLE IF EXISTS public.alembic_version"))
    config = Config(str(RAIZ_API / "alembic.ini"))
    config.attributes["url"] = url
    command.upgrade(config, "head")
    yield motor
    motor.dispose()
