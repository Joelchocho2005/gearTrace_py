"""IndicadorLED: clase del diagrama «INV - Inventario y Almacén». Entidad ORM (tabla inv.indicador_led)."""
from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, select
from sqlalchemy.orm import Mapped, Session, mapped_column, relationship

from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.inv.Modelo.Caja import Caja


class IndicadorLED(Base):
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: parte de Caja (composición). tiempoLimite en segundos.
    fechaEncendido: hora local del taller en que la Raspberry confirmó el encendido (None si está
    apagado); el Planificador cuenta tiempoLimite desde ahí (cambio D2 del diagrama, PENDIENTES.md).
    """

    __tablename__ = "indicador_led"

    __table_args__ = {"schema": "inv"}

    indiceLed: Mapped[int] = mapped_column(primary_key=True, autoincrement=False)
    colorHex: Mapped[str] = mapped_column(default="#FFFFFF")
    encendido: Mapped[bool] = mapped_column(default=False)
    tiempoLimite: Mapped[int] = mapped_column(default=30)
    fechaEncendido: Mapped[datetime | None]

    # FK de la composición Caja → IndicadorLED
    codigoCaja: Mapped[str] = mapped_column(ForeignKey("inv.caja.codigoCaja"))
    caja: Mapped[Caja] = relationship(back_populates="indicadoresLED")

    @classmethod
    def consultarPorCaja(cls, codigoCaja, sesion: Session) -> IndicadorLED | None:
        """Indicador LED de la caja (el de menor índice si hubiera varios)."""
        consulta = select(cls).where(cls.codigoCaja == codigoCaja).order_by(cls.indiceLed)
        return sesion.scalars(consulta).first()
