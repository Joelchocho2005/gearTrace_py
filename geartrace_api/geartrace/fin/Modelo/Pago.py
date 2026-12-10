"""Pago: clase del diagrama «FIN - Facturación y Contabilidad». Entidad ORM (tabla fin.pago)."""
from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.fin.Modelo.Comprobante import Comprobante
    from geartrace.fin.Modelo.TransaccionTerminal import TransaccionTerminal


class Pago(Base):
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: parte de Comprobante (composición); asociación navegable Pago → TransaccionTerminal.
    """

    __tablename__ = "pago"

    __table_args__ = {"schema": "fin"}

    idPago: Mapped[int] = mapped_column(primary_key=True)
    monto: Mapped[Decimal] = mapped_column(Numeric(10, 2), default=Decimal("0.00"))
    metodoPago: Mapped[str | None]
    fechaPago: Mapped[datetime | None]

    numeroComprobante: Mapped[str] = mapped_column(ForeignKey("fin.comprobante.numeroComprobante"))
    idTransaccionTerminal: Mapped[int | None] = mapped_column(ForeignKey("fin.transaccion_terminal.id"))

    comprobante: Mapped[Comprobante] = relationship(back_populates="pagos")
    transaccionTerminal: Mapped[TransaccionTerminal | None] = relationship()
