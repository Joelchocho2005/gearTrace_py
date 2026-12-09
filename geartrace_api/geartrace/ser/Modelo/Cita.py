"""Cita: clase del diagrama «SER - Vehículos y Servicio Técnico». Entidad ORM (tabla ser_cita)."""
from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.seg.Modelo.Gerente import Gerente
    from geartrace.ser.Modelo.Vehiculo import Vehiculo


class Cita(Base):
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: asociación Cita — Vehiculo y Cita — Gerente.
    """

    __tablename__ = "ser_cita"

    idCita: Mapped[int] = mapped_column(primary_key=True)
    fechaPreferida: Mapped[datetime | None]
    fechaProgramada: Mapped[datetime | None]
    motivo: Mapped[str | None]
    estado: Mapped[str | None]

    # FK de las relaciones dibujadas
    placa: Mapped[str | None] = mapped_column(ForeignKey("ser_vehiculo.placa"))
    idGerente: Mapped[int | None] = mapped_column(ForeignKey("seg_gerente.idUsuario"))

    vehiculo: Mapped[Vehiculo | None] = relationship()
    gerente: Mapped[Gerente | None] = relationship()
