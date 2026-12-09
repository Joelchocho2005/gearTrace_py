"""Proveedor: clase del diagrama «ABA - Proveedores y Abastecimiento». Entidad ORM (tabla aba_proveedor)."""
from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import Column, ForeignKey, Table
from sqlalchemy.orm import Mapped, mapped_column, relationship

from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.inv.Modelo.Articulo import Articulo

# Tabla de asociación (sin clase propia) que implementa la asociación navegable
# Proveedor → Articulo: el catálogo del proveedor (PENDIENTES.md, decisión 8).
proveedor_articulo = Table(
    "aba_proveedor_articulo",
    Base.metadata,
    Column("ruc", ForeignKey("aba_proveedor.ruc"), primary_key=True),
    Column("codigoArticulo", ForeignKey("inv_articulo.codigo"), primary_key=True),
)


class Proveedor(Base):
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: asociación navegable Proveedor → Articulo (catálogo, aba_proveedor_articulo);
    asociación Proveedor — PedidoReposicion (la FK está en el pedido).
    """

    __tablename__ = "aba_proveedor"

    ruc: Mapped[str] = mapped_column(primary_key=True)
    razonSocial: Mapped[str]
    correoContacto: Mapped[str | None]
    telefono: Mapped[str | None]
    activo: Mapped[bool] = mapped_column(default=True)

    articulos: Mapped[list[Articulo]] = relationship(secondary=proveedor_articulo)
