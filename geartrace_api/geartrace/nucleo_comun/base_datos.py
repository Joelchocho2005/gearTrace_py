"""Persistencia (Núcleo Común): implementa IPersistencia / IBaseDatos.

Motor PostgreSQL (Supabase en producción; local en desarrollo) creado desde
DATABASE_URL, con un esquema real por módulo (seg, cli, inv, ser, aba, fin).
Base declarativa de todas las entidades y sesión para FastAPI.
Las pruebas rápidas del Modelo usan SQLite en memoria; solo en ese caso se
activan las claves foráneas con PRAGMA. Infraestructura, no es una clase del diagrama.
"""
from __future__ import annotations

from collections.abc import Iterator
from datetime import datetime

from sqlalchemy import DateTime, Engine, create_engine, event
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from geartrace.nucleo_comun import configuracion


class Base(DeclarativeBase):
    """Base declarativa de las entidades del Modelo de los seis módulos."""

    # Date del diagrama → timestamp with time zone en PostgreSQL
    type_annotation_map = {datetime: DateTime(timezone=True)}


def _aplicar_pragmas_sqlite(conexion_dbapi, _registro) -> None:
    cursor = conexion_dbapi.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


def _aplicar_zona_horaria_postgres(conexion_dbapi, _registro) -> None:
    """Cada conexión de PostgreSQL usa la hora del taller (ver configuracion.ahora)."""
    cursor = conexion_dbapi.cursor()
    cursor.execute(f"SET TIME ZONE '{configuracion.ZONA_HORARIA_BD}'")
    cursor.close()
    conexion_dbapi.commit()


def crear_motor(url: str | None = None, **opciones) -> Engine:
    url = url or configuracion.url_bd()
    motor = create_engine(url, pool_pre_ping=True, **opciones)
    if motor.dialect.name == "sqlite":
        event.listen(motor, "connect", _aplicar_pragmas_sqlite)
    elif motor.dialect.name == "postgresql":
        event.listen(motor, "connect", _aplicar_zona_horaria_postgres)
    return motor


_motor: Engine | None = None
FabricaSesion = sessionmaker(expire_on_commit=False)


def obtenerMotor() -> Engine:
    """Motor de la aplicación, creado la primera vez que se necesita (no al importar)."""
    global _motor
    if _motor is None:
        _motor = crear_motor()
        FabricaSesion.configure(bind=_motor)
    return _motor


def obtenerSesion() -> Iterator[Session]:
    """Dependencia de FastAPI: una sesión por petición."""
    obtenerMotor()
    with FabricaSesion() as sesion:
        yield sesion
