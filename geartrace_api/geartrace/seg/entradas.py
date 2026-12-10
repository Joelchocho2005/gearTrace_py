"""DataTypes de entrada (`datos`) de SEG. Infraestructura, no son clases del diagrama."""
from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel

from geartrace.nucleo_comun.entradas import EntradaConUsuario


class EntradaIniciarSesion(BaseModel):
    nombreUsuario: str = ""
    contrasena: str = ""


class EntradaCerrarSesion(EntradaConUsuario):
    token: str = ""


class EntradaFiltrarAuditoria(BaseModel):
    idUsuario: int | None = None
    accion: str | None = None
    desde: datetime | None = None
    hasta: datetime | None = None
