"""PedidoReposicion: clase del diagrama «ABA - Proveedores y Abastecimiento». Entidad ORM (tabla aba.pedido_reposicion)."""
from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, Numeric
from sqlalchemy.orm import Mapped, Session, mapped_column, relationship

from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.aba.Modelo.LineaPedido import LineaPedido
    from geartrace.aba.Modelo.Proveedor import Proveedor

ESTADO_GENERADO = "Generado"


class PedidoReposicion(Base):
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: composición PedidoReposicion ◆→ LineaPedido; asociación con Proveedor.
    """

    __tablename__ = "pedido_reposicion"

    __table_args__ = {"schema": "aba"}

    codigoPedido: Mapped[str] = mapped_column(primary_key=True)
    fechaEmision: Mapped[datetime | None]
    fechaEntregaEstimada: Mapped[datetime | None]
    estado: Mapped[str | None]
    total: Mapped[Decimal] = mapped_column(Numeric(10, 2), default=Decimal("0.00"))

    # FK de la asociación Proveedor — PedidoReposicion
    ruc: Mapped[str] = mapped_column(ForeignKey("aba.proveedor.ruc"))
    proveedor: Mapped[Proveedor] = relationship()

    # composición: PedidoReposicion compone a LineaPedido
    lineasPedido: Mapped[list[LineaPedido]] = relationship(
        back_populates="pedidoReposicion", cascade="all, delete-orphan"
    )

    def calcularTotal(self) -> Decimal:
        """total = suma de los subtotales de las líneas."""
        self.total = sum((linea.subtotal or Decimal("0")) for linea in self.lineasPedido) or Decimal("0.00")
        return self.total

    def tieneLineas(self) -> bool:
        """EX 5.1 de CU-ABA-05: no se emite un pedido sin líneas."""
        return len(self.lineasPedido) > 0

    def emitir(self) -> None:
        """Pasa el pedido a «Generado» con fecha y hora de emisión."""
        self.estado = ESTADO_GENERADO
        self.fechaEmision = datetime.now()

    def guardar(self, sesion: Session) -> None:
        """Persiste el pedido y sus líneas. Si falla, deshace y relanza (EX 7.1)."""
        try:
            sesion.add(self)
            sesion.commit()
        except Exception:
            sesion.rollback()
            raise
