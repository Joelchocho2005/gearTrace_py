"""Categoria: clase del diagrama «INV - Inventario y Almacén». Entidad ORM (tabla inv.categoria)."""
from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship

from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.inv.Modelo.Articulo import Articulo


class Categoria(Base):
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: agregación Categoria ◇→ Articulo.
    """

    __tablename__ = "categoria"

    __table_args__ = {"schema": "inv"}

    idCategoria: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(unique=True)
    descripcion: Mapped[str | None]

    # agregación: Categoria agrega a Articulo
    articulos: Mapped[list[Articulo]] = relationship(back_populates="categoria")
