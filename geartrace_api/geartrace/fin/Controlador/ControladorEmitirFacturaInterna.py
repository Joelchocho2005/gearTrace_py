"""ControladorEmitirFacturaInterna: clase del diagrama «FIN - Facturación y Contabilidad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.fin.Modelo.Cargo import Cargo
    from geartrace.fin.Modelo.Comprobante import Comprobante
    from geartrace.seg.Controlador.ControladorAuditoria import ControladorAuditoria
    from geartrace.ser.Controlador.ControladorConsultarAvanceServicio import ControladorConsultarAvanceServicio
    from geartrace.ser.Controlador.ControladorConsultarHistorialVehiculo import ControladorConsultarHistorialVehiculo
    from geartrace.fin.Controlador.ControladorGenerarCargoRepuesto import ControladorGenerarCargoRepuesto
    from geartrace.fin.Controlador.ControladorGenerarCargoServicio import ControladorGenerarCargoServicio
    from geartrace.cli.Controlador.ControladorGestionarClientes import ControladorGestionarClientes
    from geartrace.cli.Controlador.ControladorNotificacionesServicio import ControladorNotificacionesServicio
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.fin.Vista.OutBoundFacturacionElectronica import OutBoundFacturacionElectronica


class ControladorEmitirFacturaInterna:
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(
        self,
        facturacionElectronica: OutBoundFacturacionElectronica | None = None,
        generarCargoServicio: ControladorGenerarCargoServicio | None = None,
        generarCargoRepuesto: ControladorGenerarCargoRepuesto | None = None,
        consultarAvanceServicio: ControladorConsultarAvanceServicio | None = None,
        consultarHistorialVehiculo: ControladorConsultarHistorialVehiculo | None = None,
        gestionarClientes: ControladorGestionarClientes | None = None,
        validarRol: ControladorValidarRol | None = None,
        auditoria: ControladorAuditoria | None = None,
        notificacionesServicio: ControladorNotificacionesServicio | None = None,
    ) -> None:
        self.comprobante: Comprobante | None = None
        self.cargo: Cargo | None = None
        self.facturacionElectronica = facturacionElectronica
        self.generarCargoServicio = generarCargoServicio
        self.generarCargoRepuesto = generarCargoRepuesto
        self.consultarAvanceServicio = consultarAvanceServicio
        self.consultarHistorialVehiculo = consultarHistorialVehiculo
        self.gestionarClientes = gestionarClientes
        self.validarRol = validarRol
        self.auditoria = auditoria
        self.notificacionesServicio = notificacionesServicio

    def solicitarOrdenesPendientes(self):
        raise NotImplementedError("Fase 3")

    def seleccionarOrden(self):
        raise NotImplementedError("Fase 3")

    def emitirComprobante(self):
        raise NotImplementedError("Fase 3")

    def procesarAutorizacion(self, numeroAutorizacion):
        raise NotImplementedError("Fase 8")

    def generarPdf(self, comprobante):
        raise NotImplementedError("Fase 3")
