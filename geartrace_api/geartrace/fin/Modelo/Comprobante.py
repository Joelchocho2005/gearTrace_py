"""Comprobante: clase del diagrama «FIN - Facturación y Contabilidad». Entidad ORM (tabla fin.comprobante)."""
from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import Numeric, select
from sqlalchemy.orm import Mapped, Session, mapped_column, relationship

from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.fin.Modelo.Cargo import Cargo
    from geartrace.fin.Modelo.Pago import Pago

ESTADO_PENDIENTE_COBRO = "Pendiente de Cobro"
ESTADO_ANULADO = "Anulado"


class Comprobante(Base):
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: agregación Comprobante ◇→ Cargo; composición Comprobante ◆→ Pago.
    codigoOrden y cedulaCliente son texto: no hay relación dibujada con OT ni Cliente.
    """

    __tablename__ = "comprobante"

    __table_args__ = {"schema": "fin"}

    numeroComprobante: Mapped[str] = mapped_column(primary_key=True)
    fechaEmision: Mapped[datetime | None]
    total: Mapped[Decimal] = mapped_column(Numeric(10, 2), default=Decimal("0.00"))
    estado: Mapped[str | None]
    numeroAutorizacion: Mapped[str | None]
    motivoAnulacion: Mapped[str | None]
    codigoOrden: Mapped[str | None]
    cedulaCliente: Mapped[str | None]

    cargos: Mapped[list[Cargo]] = relationship(back_populates="comprobante")
    pagos: Mapped[list[Pago]] = relationship(
        back_populates="comprobante", cascade="all, delete-orphan"
    )

    @classmethod
    def obtenerOrdenesFacturadas(cls, sesion: Session) -> set[str]:
        """Códigos de OT que ya tienen un comprobante no anulado."""
        consulta = select(cls.codigoOrden).where(
            cls.codigoOrden.is_not(None), cls.estado != ESTADO_ANULADO
        )
        return set(sesion.scalars(consulta))

    def consolidarCargos(self, cargos) -> Decimal:
        """Asocia los cargos al comprobante y calcula el total (paso 7 de CU-FIN-01)."""
        for cargo in cargos:
            if cargo not in self.cargos:
                self.cargos.append(cargo)
        self.total = sum((c.monto or Decimal("0")) for c in self.cargos) or Decimal("0.00")
        return self.total

    def guardar(self, sesion: Session) -> None:
        """Persiste el comprobante con sus cargos. Si falla, deshace y relanza."""
        try:
            sesion.add(self)
            sesion.commit()
        except Exception:
            sesion.rollback()
            raise
