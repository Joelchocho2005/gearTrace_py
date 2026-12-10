"""Códigos correlativos por año: OT-YYYY-NNN, PED-YYYY-NNN, FAC-YYYY-NNN (PENDIENTES.md, decisión 12).

Infraestructura compartida (no es una operación del diagrama): busca el mayor código del
año con ese prefijo y devuelve el siguiente.
"""
from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from geartrace.nucleo_comun import configuracion


def siguiente_codigo(sesion: Session, columna, prefijo: str, anio: int | None = None) -> str:
    anio = anio or configuracion.ahora().year
    base = f"{prefijo}-{anio}-"
    codigos = sesion.scalars(select(columna).where(columna.like(f"{base}%")))
    numeros = [int(c[len(base):]) for c in codigos if c[len(base):].isdigit()]
    return f"{base}{max(numeros, default=0) + 1:03d}"
