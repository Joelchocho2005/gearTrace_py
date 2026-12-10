"""Mecanico: clase del diagrama «SER - Vehículos y Servicio Técnico». Entidad ORM (tabla ser.mecanico)."""
from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Mapped, Session, mapped_column

from geartrace.nucleo_comun.base_datos import Base


class Mecanico(Base):
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: asociación Mecanico — OrdenDeTrabajo (la FK está en la OT).
    """

    __tablename__ = "mecanico"

    __table_args__ = {"schema": "ser"}

    idMecanico: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str]
    especialidad: Mapped[str | None]
    disponible: Mapped[bool] = mapped_column(default=True)

    @classmethod
    def consultarDisponibles(cls, sesion: Session) -> list[Mecanico]:
        """Mecánicos con disponible = True, por nombre."""
        consulta = select(cls).where(cls.disponible.is_(True)).order_by(cls.nombre)
        return list(sesion.scalars(consulta))
