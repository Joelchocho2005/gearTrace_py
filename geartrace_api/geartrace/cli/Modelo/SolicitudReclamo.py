"""SolicitudReclamo: clase del diagrama «CLI - Clientes». Entidad ORM (tabla cli.solicitud_reclamo)."""
from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.cli.Modelo.Cliente import Cliente


class SolicitudReclamo(Base):
    """
    Módulo: Gestión de Clientes (CLI)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: parte de Cliente (agregación).
    """

    __tablename__ = "solicitud_reclamo"

    __table_args__ = {"schema": "cli"}

    idSolicitud: Mapped[int] = mapped_column(primary_key=True)
    tipo: Mapped[str | None]
    asunto: Mapped[str | None]
    descripcion: Mapped[str | None]
    estado: Mapped[str | None]
    respuesta: Mapped[str | None]

    cedulaRuc: Mapped[str | None] = mapped_column(ForeignKey("cli.cliente.cedulaRuc"))
    cliente: Mapped[Cliente | None] = relationship(back_populates="solicitudesReclamo")
