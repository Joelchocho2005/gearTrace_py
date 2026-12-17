"""ControladorGenerarCargoServicio: clase del diagrama «FIN - Facturación y Contabilidad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

from decimal import Decimal

from geartrace.fin.Modelo.Cargo import Cargo
from geartrace.nucleo_comun import configuracion
from geartrace.ser.Modelo.OrdenDeTrabajo import OrdenDeTrabajo

if TYPE_CHECKING:
    from geartrace.ser.Controlador.ControladorConsultarHistorialVehiculo import ControladorConsultarHistorialVehiculo
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol


class ControladorGenerarCargoServicio:
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(
        self,
        validarRol: ControladorValidarRol | None = None,
        consultarHistorialVehiculo: ControladorConsultarHistorialVehiculo | None = None,
    ) -> None:
        self.cargo: Cargo | None = None
        self.validarRol = validarRol
        self.consultarHistorialVehiculo = consultarHistorialVehiculo

    def calcularCargoServicio(self, sesion):
        """Mano de obra de la OT de self.cargo: horas invertidas × TARIFA_HORA_MANO_OBRA
        (DECISIONES.md, decisión 10). Sin IVA (comprobante interno)."""
        orden = sesion.get(OrdenDeTrabajo, self.cargo.codigoOrden)
        horas = sum((a.tiempoInvertido or Decimal("0")) for a in orden.actividadesServicio) if orden else Decimal("0")
        tarifa = configuracion.tarifa_hora_mano_obra()
        self.cargo.monto = (Decimal(horas) * tarifa).quantize(CENTAVO)
        self.cargo.concepto = f"Mano de obra: {Decimal(horas).normalize():f} h × $ {tarifa}"
        return self.cargo.monto

    def generarCargoServicio(self, codigoOrden, sesion):
        """CU-FIN-01 paso 5: cargo por servicio (siempre). No lo guarda: lo consolida el Comprobante."""
        self.cargo = Cargo(tipo=TIPO_SERVICIO, codigoOrden=codigoOrden)
        self.calcularCargoServicio(sesion)
        return self.cargo


TIPO_SERVICIO = "Servicio"
CENTAVO = Decimal("0.01")
