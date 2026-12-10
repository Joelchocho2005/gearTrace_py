"""Rol: clase del diagrama «SEG - Usuarios y Seguridad». Entidad ORM (tabla seg.rol)."""
from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship

from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.seg.Modelo.Permiso import Permiso


class Rol(Base):
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: agregación Rol ◇→ Permiso; asociación Rol — Usuario (FK en Usuario).
    """

    __tablename__ = "rol"

    __table_args__ = {"schema": "seg"}

    idRol: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(unique=True)
    descripcion: Mapped[str | None]

    permisos: Mapped[list[Permiso]] = relationship(back_populates="rol")
