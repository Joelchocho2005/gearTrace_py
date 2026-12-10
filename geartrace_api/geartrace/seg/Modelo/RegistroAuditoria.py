"""RegistroAuditoria: clase del diagrama «SEG - Usuarios y Seguridad». Entidad ORM (tabla seg.registro_auditoria)."""
from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from geartrace.nucleo_comun import configuracion
from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.seg.Modelo.Usuario import Usuario


class RegistroAuditoria(Base):
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: asociación RegistroAuditoria — Usuario.
    Solo inserción: triggers BEFORE UPDATE / BEFORE DELETE en la migración (RNF-SEC-03).
    """

    __tablename__ = "registro_auditoria"

    __table_args__ = {"schema": "seg"}

    idRegistro: Mapped[int] = mapped_column(primary_key=True)
    accion: Mapped[str]
    fechaHora: Mapped[datetime] = mapped_column(default=configuracion.ahora)
    detalle: Mapped[str | None]

    idUsuario: Mapped[int | None] = mapped_column(ForeignKey("seg.usuario.idUsuario"))
    usuario: Mapped[Usuario | None] = relationship()
