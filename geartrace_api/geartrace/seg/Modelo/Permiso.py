"""Permiso: clase del diagrama «SEG - Usuarios y Seguridad». Entidad ORM (tabla seg.permiso)."""
from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.seg.Modelo.Rol import Rol


class Permiso(Base):
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: parte de Rol (agregación).
    """

    __tablename__ = "permiso"

    __table_args__ = {"schema": "seg"}

    idPermiso: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str]
    descripcion: Mapped[str | None]

    idRol: Mapped[int | None] = mapped_column(ForeignKey("seg.rol.idRol"))
    rol: Mapped[Rol | None] = relationship(back_populates="permisos")
