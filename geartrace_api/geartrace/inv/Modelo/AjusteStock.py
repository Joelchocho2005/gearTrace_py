"""AjusteStock: clase del diagrama «INV - Inventario y Almacén». Entidad ORM (tabla inv.ajuste_stock)."""
from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.inv.Modelo.Articulo import Articulo


class AjusteStock(Base):
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: asociación AjusteStock — Articulo (por codigoArticulo).
    """

    __tablename__ = "ajuste_stock"

    __table_args__ = {"schema": "inv"}

    idAjuste: Mapped[int] = mapped_column(primary_key=True)
    codigoArticulo: Mapped[str] = mapped_column(ForeignKey("inv.articulo.codigo"))
    cantidadAnterior: Mapped[int | None]
    cantidadContada: Mapped[int | None]
    motivo: Mapped[str | None]
    fechaHora: Mapped[datetime | None]
    usuarioResponsable: Mapped[str | None]

    articulo: Mapped[Articulo] = relationship()
