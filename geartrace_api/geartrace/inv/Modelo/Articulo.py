"""Articulo: clase del diagrama «INV - Inventario y Almacén». Entidad ORM (tabla inv.articulo)."""
from __future__ import annotations

from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, Numeric, func, or_, select
from sqlalchemy.orm import Mapped, Session, mapped_column, relationship

from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.inv.Modelo.Caja import Caja
    from geartrace.inv.Modelo.Categoria import Categoria
    from geartrace.inv.Modelo.Inventario import Inventario


class Articulo(Base):
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: parte de Inventario (composición) y de Categoria (agregación);
    asociación navegable Articulo → Caja.
    """

    __tablename__ = "articulo"

    __table_args__ = {"schema": "inv"}

    codigo: Mapped[str] = mapped_column(primary_key=True)
    nombre: Mapped[str]
    descripcion: Mapped[str | None]
    stockActual: Mapped[int] = mapped_column(default=0)
    stockMinimo: Mapped[int] = mapped_column(default=0)
    precioUnitario: Mapped[Decimal] = mapped_column(Numeric(10, 2), default=Decimal("0.00"))
    activo: Mapped[bool] = mapped_column(default=True)

    # FK de las relaciones dibujadas
    idInventario: Mapped[int] = mapped_column(ForeignKey("inv.inventario.idInventario"))
    idCategoria: Mapped[int | None] = mapped_column(ForeignKey("inv.categoria.idCategoria"))
    codigoCaja: Mapped[str | None] = mapped_column(ForeignKey("inv.caja.codigoCaja"))

    inventario: Mapped[Inventario] = relationship(back_populates="articulos")
    categoria: Mapped[Categoria | None] = relationship(back_populates="articulos")
    caja: Mapped[Caja | None] = relationship()

    @classmethod
    def consultarCoincidencias(cls, criterio, sesion: Session) -> list[Articulo]:
        """Artículos activos cuyo código coincide exactamente o cuyo nombre contiene el
        criterio, sin distinguir mayúsculas. Primero la coincidencia exacta de código."""
        termino = (criterio or "").strip()
        if not termino:
            return []
        consulta = (
            select(cls)
            .where(
                cls.activo.is_(True),
                or_(
                    func.lower(cls.codigo) == termino.lower(),
                    func.lower(cls.nombre).contains(termino.lower(), autoescape=True),
                ),
            )
            .order_by((func.lower(cls.codigo) != termino.lower()), cls.nombre)
        )
        return list(sesion.scalars(consulta))

    def esStockBajo(self) -> bool:
        """Inventario crítico: stockActual ≤ stockMinimo (ALT 3.2 de CU-INV-07)."""
        return (self.stockActual or 0) <= (self.stockMinimo or 0)
