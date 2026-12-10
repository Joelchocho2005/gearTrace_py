"""OrdenDeTrabajo: clase del diagrama «SER - Vehículos y Servicio Técnico». Entidad ORM (tabla ser.orden_de_trabajo)."""
from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, select
from sqlalchemy.orm import Mapped, Session, mapped_column, relationship

from geartrace.nucleo_comun.base_datos import Base

if TYPE_CHECKING:
    from geartrace.seg.Modelo.Gerente import Gerente
    from geartrace.ser.Modelo.ActividadServicio import ActividadServicio
    from geartrace.ser.Modelo.Diagnostico import Diagnostico
    from geartrace.ser.Modelo.Mecanico import Mecanico
    from geartrace.ser.Modelo.Vehiculo import Vehiculo

# Estados de la OT (ERS, CU-SER-04)
ESTADO_INICIAL = "En Diagnóstico"
ESTADOS_ACTIVOS = ("En Diagnóstico", "En Proceso", "En Espera de Repuestos")
ESTADO_CONCLUIDO = "Concluido"


class OrdenDeTrabajo(Base):
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: composición OrdenDeTrabajo ◆→ Diagnostico y ◆→ ActividadServicio;
    Vehiculo → OrdenDeTrabajo; OrdenDeTrabajo — Mecanico; OrdenDeTrabajo — Gerente.
    La navegación OrdenDeTrabajo → Cargo (FIN) la declara Cargo (backref «cargos»),
    para que SER no dependa de FIN.
    """

    __tablename__ = "orden_de_trabajo"

    __table_args__ = {"schema": "ser"}

    codigoOrden: Mapped[str] = mapped_column(primary_key=True)
    fechaIngreso: Mapped[datetime | None]
    kilometraje: Mapped[int | None]
    motivoIngreso: Mapped[str | None]
    estado: Mapped[str] = mapped_column(default=ESTADO_INICIAL)
    porcentajeAvance: Mapped[int] = mapped_column(default=0)
    resumenFinal: Mapped[str | None]

    # FK de las relaciones dibujadas
    placa: Mapped[str] = mapped_column(ForeignKey("ser.vehiculo.placa"))
    idMecanico: Mapped[int | None] = mapped_column(ForeignKey("ser.mecanico.idMecanico"))
    idGerente: Mapped[int | None] = mapped_column(ForeignKey("seg.gerente.idUsuario"))

    vehiculo: Mapped[Vehiculo] = relationship(back_populates="ordenesDeTrabajo")
    mecanico: Mapped[Mecanico | None] = relationship()
    gerente: Mapped[Gerente | None] = relationship()
    diagnosticos: Mapped[list[Diagnostico]] = relationship(
        back_populates="ordenDeTrabajo", cascade="all, delete-orphan"
    )
    actividadesServicio: Mapped[list[ActividadServicio]] = relationship(
        back_populates="ordenDeTrabajo", cascade="all, delete-orphan"
    )

    @classmethod
    def consultarOrdenActiva(cls, placa, sesion: Session) -> OrdenDeTrabajo | None:
        """OT del vehículo en un estado activo (EX 3.1 de CU-SER-04), o None."""
        consulta = (
            select(cls)
            .where(cls.placa == (placa or "").strip().upper(), cls.estado.in_(ESTADOS_ACTIVOS))
            .order_by(cls.fechaIngreso.desc())
        )
        return sesion.scalars(consulta).first()

    @classmethod
    def consultarUltimoKilometraje(cls, placa, sesion: Session) -> int | None:
        """Kilometraje de la OT más reciente del vehículo (ALT 7.2), o None si no tiene."""
        consulta = (
            select(cls.kilometraje)
            .where(cls.placa == (placa or "").strip().upper(), cls.kilometraje.is_not(None))
            .order_by(cls.fechaIngreso.desc())
            .limit(1)
        )
        return sesion.scalars(consulta).first()
