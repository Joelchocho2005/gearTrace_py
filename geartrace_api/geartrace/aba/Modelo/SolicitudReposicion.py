"""SolicitudReposicion: clase del diagrama «ABA - Proveedores y Abastecimiento». Entidad ORM (tabla aba.solicitud_reposicion)."""
from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.aba.Modelo.PedidoReposicion import PedidoReposicion


class SolicitudReposicion(Base):
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: asociación SolicitudReposicion — PedidoReposicion.
    codigoArticulo es texto: no hay relación dibujada con Articulo.
    """

    __tablename__ = "solicitud_reposicion"

    __table_args__ = {"schema": "aba"}

    idSolicitud: Mapped[int] = mapped_column(primary_key=True)
    codigoArticulo: Mapped[str | None]
    cantidadSugerida: Mapped[int | None]
    fechaSolicitud: Mapped[datetime | None]
    estado: Mapped[str | None]
    observacion: Mapped[str | None]

    codigoPedido: Mapped[str | None] = mapped_column(ForeignKey("aba.pedido_reposicion.codigoPedido", onupdate="CASCADE"))
    pedidoReposicion: Mapped[PedidoReposicion | None] = relationship()
