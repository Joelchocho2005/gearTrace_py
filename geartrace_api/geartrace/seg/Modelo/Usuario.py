"""Usuario: clase del diagrama «SEG - Usuarios y Seguridad». Entidad ORM (tabla seg.usuario)."""
from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.seg.Modelo.Rol import Rol
    from geartrace.seg.Modelo.Sesion import Sesion


class Usuario(Base):
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: asociación Rol — Usuario (un rol por cuenta); composición Usuario ◆→ Sesion;
    superclase de Gerente (herencia de tabla unida, discriminador tipoUsuario).
    """

    __tablename__ = "usuario"

    __table_args__ = {"schema": "seg"}

    idUsuario: Mapped[int] = mapped_column(primary_key=True)
    nombreUsuario: Mapped[str] = mapped_column(unique=True)
    correo: Mapped[str | None]
    contrasenaCifrada: Mapped[str]
    activo: Mapped[bool] = mapped_column(default=True)

    # FK de la asociación Rol — Usuario
    idRol: Mapped[int | None] = mapped_column(ForeignKey("seg.rol.idRol"))
    # Discriminador de la herencia Gerente → Usuario
    tipoUsuario: Mapped[str] = mapped_column(default="usuario")

    rol: Mapped[Rol | None] = relationship()
    sesiones: Mapped[list[Sesion]] = relationship(
        back_populates="usuario", cascade="all, delete-orphan"
    )

    __mapper_args__ = {"polymorphic_on": "tipoUsuario", "polymorphic_identity": "usuario"}
