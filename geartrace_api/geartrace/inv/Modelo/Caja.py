"""Caja: clase del diagrama «INV - Inventario y Almacén». Entidad ORM (tabla inv.caja)."""
from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import select
from sqlalchemy.orm import Mapped, Session, mapped_column, relationship

from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.inv.Modelo.IndicadorLED import IndicadorLED


class Caja(Base):
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: composición Caja ◆→ IndicadorLED.
    """

    __tablename__ = "caja"

    __table_args__ = {"schema": "inv"}

    codigoCaja: Mapped[str] = mapped_column(primary_key=True)
    estante: Mapped[str]
    descripcion: Mapped[str | None]

    # composición: Caja compone a IndicadorLED
    indicadoresLED: Mapped[list[IndicadorLED]] = relationship(
        back_populates="caja", cascade="all, delete-orphan"
    )

    @classmethod
    def consultarPorArticulo(cls, codigoArticulo, sesion: Session) -> Caja | None:
        """Caja donde está guardado el artículo (asociación Articulo → Caja)."""
        from geartrace.inv.Modelo.Articulo import Articulo

        consulta = select(cls).join(Articulo, Articulo.codigoCaja == cls.codigoCaja).where(
            Articulo.codigo == codigoArticulo
        )
        return sesion.scalars(consulta).first()
