"""ControladorConsultarAvanceServicio: clase del diagrama «SER - Vehículos y Servicio Técnico». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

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

    def obtenerAvance(self, codigoOrden):
        raise NotImplementedError("Fase 3")

    def listarOrdenes(self):
        raise NotImplementedError("Fase 3")
