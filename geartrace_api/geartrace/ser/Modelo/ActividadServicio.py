"""ActividadServicio: clase del diagrama «SER - Vehículos y Servicio Técnico». Entidad ORM (tabla ser.actividad_servicio)."""
from __future__ import annotations

from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.inv.Modelo.Articulo import Articulo
    from geartrace.ser.Modelo.OrdenDeTrabajo import OrdenDeTrabajo


class ActividadServicio(Base):
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: parte de OrdenDeTrabajo (composición); asociación navegable
    ActividadServicio → Articulo (por codigoRepuesto). tiempoInvertido en horas.
    """

    __tablename__ = "actividad_servicio"

    __table_args__ = {"schema": "ser"}

    idActividad: Mapped[int] = mapped_column(primary_key=True)
    descripcion: Mapped[str | None]
    tiempoInvertido: Mapped[Decimal] = mapped_column(Numeric(10, 2), default=Decimal("0.00"))
    codigoRepuesto: Mapped[str | None] = mapped_column(ForeignKey("inv.articulo.codigo"))
    cantidadRepuesto: Mapped[int] = mapped_column(default=0)

    codigoOrden: Mapped[str] = mapped_column(ForeignKey("ser.orden_de_trabajo.codigoOrden"))
    ordenDeTrabajo: Mapped[OrdenDeTrabajo] = relationship(back_populates="actividadesServicio")
    articulo: Mapped[Articulo | None] = relationship()
