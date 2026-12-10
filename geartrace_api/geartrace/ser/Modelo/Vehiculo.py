"""Vehiculo: clase del diagrama «SER - Vehículos y Servicio Técnico». Entidad ORM (tabla ser.vehiculo)."""
from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, Session, mapped_column, relationship

from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.ser.Modelo.OrdenDeTrabajo import OrdenDeTrabajo


class Vehiculo(Base):
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: asociación navegable Vehiculo → OrdenDeTrabajo (un vehículo, varias OT).
    cedulaPropietario es texto: no hay relación dibujada con Cliente (PENDIENTES.md).
    """

    __tablename__ = "vehiculo"

    __table_args__ = {"schema": "ser"}

    placa: Mapped[str] = mapped_column(primary_key=True)
    marca: Mapped[str | None]
    modelo: Mapped[str | None]
    anio: Mapped[int | None]
    cedulaPropietario: Mapped[str | None]

    ordenesDeTrabajo: Mapped[list[OrdenDeTrabajo]] = relationship(back_populates="vehiculo")

    @classmethod
    def consultarPorPlaca(cls, placa, sesion: Session) -> Vehiculo | None:
        """Vehículo por placa (sin distinguir mayúsculas ni espacios alrededor)."""
        return sesion.get(cls, (placa or "").strip().upper())
