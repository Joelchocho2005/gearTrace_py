"""LineaPedido: clase del diagrama «ABA - Proveedores y Abastecimiento». Entidad ORM (tabla aba_linea_pedido)."""
from __future__ import annotations

from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.aba.Modelo.PedidoReposicion import PedidoReposicion
    from geartrace.inv.Modelo.Articulo import Articulo


class LineaPedido(Base):
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: parte de PedidoReposicion (composición); asociación navegable
    LineaPedido → Articulo (por codigoArticulo).
    El diagrama no da identificador: se usa `id` autoincremental (PENDIENTES.md).
    """

    __tablename__ = "aba_linea_pedido"

    id: Mapped[int] = mapped_column(primary_key=True)
    codigoArticulo: Mapped[str] = mapped_column(ForeignKey("inv_articulo.codigo"))
    cantidad: Mapped[int] = mapped_column(default=0)
    precioUnitario: Mapped[Decimal] = mapped_column(Numeric(10, 2), default=Decimal("0.00"))
    subtotal: Mapped[Decimal] = mapped_column(Numeric(10, 2), default=Decimal("0.00"))

    codigoPedido: Mapped[str] = mapped_column(ForeignKey("aba_pedido_reposicion.codigoPedido"))
    pedidoReposicion: Mapped[PedidoReposicion] = relationship(back_populates="lineasPedido")
    articulo: Mapped[Articulo] = relationship()

    def sumarCantidad(self, cantidad) -> None:
        """ALT 3.2 de CU-ABA-05: artículo repetido suma cantidad y recalcula el subtotal."""
        self.cantidad = (self.cantidad or 0) + int(cantidad)
        self.subtotal = Decimal(self.cantidad) * Decimal(self.precioUnitario or 0)
