"""Sesion: clase del diagrama «SEG - Usuarios y Seguridad». Entidad ORM (tabla seg_sesion)."""
from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.seg.Modelo.Usuario import Usuario


class Sesion(Base):
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: parte de Usuario (composición).
    """

    __tablename__ = "seg_sesion"

    idSesion: Mapped[int] = mapped_column(primary_key=True)
    token: Mapped[str]
    fechaInicio: Mapped[datetime | None]
    fechaExpiracion: Mapped[datetime | None]

    idUsuario: Mapped[int] = mapped_column(ForeignKey("seg_usuario.idUsuario"))
    usuario: Mapped[Usuario] = relationship(back_populates="sesiones")
