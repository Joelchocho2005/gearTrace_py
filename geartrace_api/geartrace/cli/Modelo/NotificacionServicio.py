"""NotificacionServicio: clase del diagrama «CLI - Clientes». Entidad ORM (tabla cli.notificacion_servicio)."""
from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.cli.Modelo.Cliente import Cliente


class NotificacionServicio(Base):
    """
    Módulo: Gestión de Clientes (CLI)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: parte de Cliente (agregación). Alertas solo dentro de la app.
    """

    __tablename__ = "notificacion_servicio"

    __table_args__ = {"schema": "cli"}

    idNotificacion: Mapped[int] = mapped_column(primary_key=True)
    mensaje: Mapped[str]
    fechaEnvio: Mapped[datetime | None]
    leida: Mapped[bool] = mapped_column(default=False)

    cedulaRuc: Mapped[str | None] = mapped_column(ForeignKey("cli.cliente.cedulaRuc"))
    cliente: Mapped[Cliente | None] = relationship(back_populates="notificacionesServicio")
