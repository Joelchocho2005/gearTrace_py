"""CuentaCliente: clase del diagrama «CLI - Clientes». Entidad ORM (tabla cli.cuenta_cliente)."""
from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.cli.Modelo.Cliente import Cliente


class CuentaCliente(Base):
    """
    Módulo: Gestión de Clientes (CLI)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: parte de Cliente (composición).
    """

    __tablename__ = "cuenta_cliente"

    __table_args__ = {"schema": "cli"}

    correo: Mapped[str] = mapped_column(primary_key=True)
    contrasenaCifrada: Mapped[str]
    fechaRegistro: Mapped[datetime | None]
    activa: Mapped[bool] = mapped_column(default=True)

    cedulaRuc: Mapped[str] = mapped_column(ForeignKey("cli.cliente.cedulaRuc"))
    cliente: Mapped[Cliente] = relationship(back_populates="cuentasCliente")
