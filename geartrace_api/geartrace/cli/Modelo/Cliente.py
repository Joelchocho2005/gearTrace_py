"""Cliente: clase del diagrama «CLI - Clientes». Entidad ORM (tabla cli.cliente)."""
from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship

from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.cli.Modelo.CuentaCliente import CuentaCliente
    from geartrace.cli.Modelo.NotificacionServicio import NotificacionServicio
    from geartrace.cli.Modelo.SolicitudReclamo import SolicitudReclamo


class Cliente(Base):
    """
    Módulo: Gestión de Clientes (CLI)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: composición Cliente ◆→ CuentaCliente; agregación Cliente ◇→ SolicitudReclamo
    y ◇→ NotificacionServicio.
    """

    __tablename__ = "cliente"

    __table_args__ = {"schema": "cli"}

    cedulaRuc: Mapped[str] = mapped_column(primary_key=True)
    nombresCompletos: Mapped[str]
    telefono: Mapped[str | None]
    direccion: Mapped[str | None]
    correo: Mapped[str | None]

    cuentasCliente: Mapped[list[CuentaCliente]] = relationship(
        back_populates="cliente", cascade="all, delete-orphan"
    )
    solicitudesReclamo: Mapped[list[SolicitudReclamo]] = relationship(back_populates="cliente")
    notificacionesServicio: Mapped[list[NotificacionServicio]] = relationship(back_populates="cliente")
