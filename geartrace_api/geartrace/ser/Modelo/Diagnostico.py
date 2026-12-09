"""Diagnostico: clase del diagrama «SER - Vehículos y Servicio Técnico». Entidad ORM (tabla ser_diagnostico)."""
from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.ser.Modelo.OrdenDeTrabajo import OrdenDeTrabajo


class Diagnostico(Base):
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: parte de OrdenDeTrabajo (composición).
    """

    __tablename__ = "ser_diagnostico"

    idDiagnostico: Mapped[int] = mapped_column(primary_key=True)
    hallazgosTecnicos: Mapped[str | None]
    observaciones: Mapped[str | None]
    fecha: Mapped[datetime | None]

    codigoOrden: Mapped[str] = mapped_column(ForeignKey("ser_orden_de_trabajo.codigoOrden"))
    ordenDeTrabajo: Mapped[OrdenDeTrabajo] = relationship(back_populates="diagnosticos")
