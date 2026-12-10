"""ControladorConsultarAvanceServicio: clase del diagrama «SER - Vehículos y Servicio Técnico». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import select

if TYPE_CHECKING:
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.ser.Modelo.OrdenDeTrabajo import OrdenDeTrabajo
    from geartrace.ser.Modelo.Vehiculo import Vehiculo


class ControladorConsultarAvanceServicio:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self, validarRol: ControladorValidarRol | None = None) -> None:
        self.vehiculo: Vehiculo | None = None
        self.ordenDeTrabajo: OrdenDeTrabajo | None = None
        self.validarRol = validarRol

    def consultarAvance(self):
        raise NotImplementedError("Fase 8")

    def obtenerAvance(self, codigoOrden, sesion):
        """La OT con su estado y porcentaje de avance, o None si no existe. Lo usa FIN (CU-FIN-01)."""
        from geartrace.ser.Modelo.OrdenDeTrabajo import OrdenDeTrabajo

        self.ordenDeTrabajo = sesion.get(OrdenDeTrabajo, (codigoOrden or "").strip().upper())
        return self.ordenDeTrabajo

    def listarOrdenes(self, sesion):
        """Todas las OT, de la más reciente a la más antigua. Lo usa FIN (CU-FIN-01)."""
        from geartrace.ser.Modelo.OrdenDeTrabajo import OrdenDeTrabajo

        consulta = select(OrdenDeTrabajo).order_by(OrdenDeTrabajo.fechaIngreso.desc(),
                                                   OrdenDeTrabajo.codigoOrden.desc())
        return list(sesion.scalars(consulta))
