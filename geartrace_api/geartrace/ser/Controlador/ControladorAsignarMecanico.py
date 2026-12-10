"""ControladorAsignarMecanico: clase del diagrama «SER - Vehículos y Servicio Técnico». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.ser.Modelo.Mecanico import Mecanico
    from geartrace.ser.Modelo.OrdenDeTrabajo import OrdenDeTrabajo


class ControladorAsignarMecanico:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self, validarRol: ControladorValidarRol | None = None) -> None:
        self.mecanico: Mecanico | None = None
        self.ordenDeTrabajo: OrdenDeTrabajo | None = None
        self.validarRol = validarRol

    def asignarMecanico(self):
        raise NotImplementedError("Fase 8")

    def asignarMecanicoDisponible(self, codigoOrden, sesion):
        """Asigna a la OT el mecánico de self.mecanico (el que eligió el gerente) o, si no hay,
        el primero disponible. No cambia Mecanico.disponible (PENDIENTES.md, decisión 15).
        No confirma la transacción: lo hace quien orquesta (confirmarOrden)."""
        from geartrace.ser.Modelo.Mecanico import Mecanico
        from geartrace.ser.Modelo.OrdenDeTrabajo import OrdenDeTrabajo

        self.ordenDeTrabajo = sesion.get(OrdenDeTrabajo, codigoOrden)
        if self.mecanico is None:
            disponibles = Mecanico.consultarDisponibles(sesion)
            self.mecanico = disponibles[0] if disponibles else None
        if self.ordenDeTrabajo is None or self.mecanico is None:
            return None
        self.ordenDeTrabajo.idMecanico = self.mecanico.idMecanico
        self.ordenDeTrabajo.mecanico = self.mecanico
        return self.mecanico

    def consultarMecanicosDisponibles(self, sesion):
        from geartrace.ser.Modelo.Mecanico import Mecanico

        return Mecanico.consultarDisponibles(sesion)
