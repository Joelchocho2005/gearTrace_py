"""Persistencia (Núcleo Común): implementa IPersistencia / IBaseDatos.

Motor SQLite único (geartrace.db) con foreign_keys=ON y journal_mode=WAL en cada
conexión, Base declarativa de todas las entidades y sesión para FastAPI.
Infraestructura, no es una clase del diagrama.
"""
from __future__ import annotations

from collections.abc import Iterator

from sqlalchemy import Engine, create_engine, event
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from geartrace.nucleo_comun import configuracion


class Base(DeclarativeBase):
    """Base declarativa de las entidades del Modelo de los seis módulos."""


def _aplicar_pragmas(conexion_dbapi, _registro) -> None:
    cursor = conexion_dbapi.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.execute("PRAGMA journal_mode=WAL")
    cursor.close()


def crear_motor(url: str | None = None) -> Engine:
    motor = create_engine(url or configuracion.url_bd())
    event.listen(motor, "connect", _aplicar_pragmas)
    return motor


motor = crear_motor()
FabricaSesion = sessionmaker(bind=motor, expire_on_commit=False)


def obtenerSesion() -> Iterator[Session]:
    """Dependencia de FastAPI: una sesión por petición."""
    with FabricaSesion() as sesion:
        yield sesion
