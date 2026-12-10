"""Inventario: clase del diagrama «INV - Inventario y Almacén». Entidad ORM (tabla inv.inventario)."""
from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship

from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.inv.Modelo.Articulo import Articulo


class Inventario(Base):
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: composición Inventario ◆→ Articulo.
    """

    __tablename__ = "inventario"

    __table_args__ = {"schema": "inv"}

    idInventario: Mapped[int] = mapped_column(primary_key=True)
    fechaActualizacion: Mapped[datetime | None]
    totalArticulos: Mapped[int | None]

    # composición: Inventario compone a Articulo
    articulos: Mapped[list[Articulo]] = relationship(
        back_populates="inventario", cascade="all, delete-orphan"
    )
