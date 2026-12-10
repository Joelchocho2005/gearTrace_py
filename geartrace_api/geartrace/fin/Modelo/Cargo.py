"""Cargo: clase del diagrama «FIN - Facturación y Contabilidad». Entidad ORM (tabla fin.cargo)."""
from __future__ import annotations

from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, Numeric
from sqlalchemy.orm import Mapped, backref, mapped_column, relationship

from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.fin.Modelo.Comprobante import Comprobante
    from geartrace.ser.Modelo.OrdenDeTrabajo import OrdenDeTrabajo


class Cargo(Base):
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: asociación navegable OrdenDeTrabajo → Cargo (codigoOrden es la FK y
    OrdenDeTrabajo.cargos se declara aquí como backref, para que SER no dependa de FIN);
    parte de Comprobante (agregación).
    """

    __tablename__ = "cargo"

    __table_args__ = {"schema": "fin"}

    idCargo: Mapped[int] = mapped_column(primary_key=True)
    tipo: Mapped[str | None]
    concepto: Mapped[str | None]
    monto: Mapped[Decimal] = mapped_column(Numeric(10, 2), default=Decimal("0.00"))
    codigoOrden: Mapped[str] = mapped_column(ForeignKey("ser.orden_de_trabajo.codigoOrden"))

    numeroComprobante: Mapped[str | None] = mapped_column(
        ForeignKey("fin.comprobante.numeroComprobante")
    )

    ordenDeTrabajo: Mapped[OrdenDeTrabajo] = relationship(backref=backref("cargos"))
    comprobante: Mapped[Comprobante | None] = relationship(back_populates="cargos")
