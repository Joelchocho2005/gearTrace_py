"""Proveedor: clase del diagrama «ABA - Proveedores y Abastecimiento». Entidad ORM (tabla aba.proveedor)."""
from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import Column, ForeignKey, Table
from sqlalchemy.orm import Mapped, mapped_column, relationship

from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.inv.Modelo.Articulo import Articulo

# Tabla de asociación (sin clase propia) que implementa la asociación navegable
# Proveedor → Articulo: el catálogo del proveedor (DECISIONES.md, decisión 8).
proveedor_articulo = Table(
    "proveedor_articulo",
    Base.metadata,
    Column("ruc", ForeignKey("aba.proveedor.ruc"), primary_key=True),
    Column("codigoArticulo", ForeignKey("inv.articulo.codigo"), primary_key=True),
    schema="aba",
)


class Proveedor(Base):
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: asociación navegable Proveedor → Articulo (catálogo, aba.proveedor_articulo);
    asociación Proveedor — PedidoReposicion (la FK está en el pedido).
    """

    __tablename__ = "proveedor"

    __table_args__ = {"schema": "aba"}

    ruc: Mapped[str] = mapped_column(primary_key=True)
    razonSocial: Mapped[str]
    correoContacto: Mapped[str | None]
    telefono: Mapped[str | None]
    activo: Mapped[bool] = mapped_column(default=True)

    articulos: Mapped[list[Articulo]] = relationship(secondary=proveedor_articulo)
