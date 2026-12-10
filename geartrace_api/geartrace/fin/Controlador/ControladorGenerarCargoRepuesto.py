"""ControladorGenerarCargoRepuesto: clase del diagrama «FIN - Facturación y Contabilidad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

from decimal import Decimal

from geartrace.fin.Modelo.Cargo import Cargo
from geartrace.ser.Modelo.OrdenDeTrabajo import OrdenDeTrabajo

if TYPE_CHECKING:
    from geartrace.ser.Controlador.ControladorConsultarHistorialVehiculo import ControladorConsultarHistorialVehiculo
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol


class ControladorGenerarCargoRepuesto:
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

    def calcularCargoRepuesto(self, sesion):
        """Repuestos de la OT de self.cargo: Σ cantidadRepuesto × Articulo.precioUnitario
        (PENDIENTES.md, decisión 11)."""
        orden = sesion.get(OrdenDeTrabajo, self.cargo.codigoOrden)
        usados = [a for a in (orden.actividadesServicio if orden else [])
                  if a.codigoRepuesto and (a.cantidadRepuesto or 0) > 0]
        monto = sum((Decimal(a.cantidadRepuesto) * Decimal(a.articulo.precioUnitario) for a in usados),
                    Decimal("0"))
        self.cargo.monto = monto.quantize(CENTAVO)
        self.cargo.concepto = "Repuestos: " + ", ".join(f"{a.codigoRepuesto} × {a.cantidadRepuesto}"
                                                        for a in usados)
        return self.cargo.monto

    def generarCargoRepuesto(self, codigoOrden, sesion):
        """CU-FIN-01 paso 6: cargo por repuestos. Solo se llama si la OT registró repuestos (ALT 6.1)."""
        self.cargo = Cargo(tipo=TIPO_REPUESTO, codigoOrden=codigoOrden)
        self.calcularCargoRepuesto(sesion)
        return self.cargo


TIPO_REPUESTO = "Repuesto"
CENTAVO = Decimal("0.01")
