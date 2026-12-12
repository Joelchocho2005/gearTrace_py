"""Rutas del front de SER (infraestructura): leen el formulario, arman la Vista y llaman a su on...Click()."""
from __future__ import annotations

from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse

from nucleo_web import sesion_web
from nucleo_web.plantillas import pagina
from nucleo_web.respuesta import DatosFormulario
from ser.Vista.VistaRegistrarOrdenTrabajo import PLANTILLA as PLANTILLA_ORDEN
from ser.Vista.VistaRegistrarOrdenTrabajo import VistaRegistrarOrdenTrabajo

router = APIRouter(prefix="/ser")
RUTA_ORDEN = "/ser/registrar-orden-trabajo"


@router.get("/registrar-orden-trabajo", response_class=HTMLResponse)
def pagina_registrar_orden(request: Request):
    """Estado 1: campos de la orden bloqueados hasta buscar la placa."""
    sesion_web.exigir_opcion(request, RUTA_ORDEN)
    return pagina(request, PLANTILLA_ORDEN, titulo="Registrar orden de trabajo", vista=VistaRegistrarOrdenTrabajo())


@router.post("/registrar-orden-trabajo/buscar-placa", response_class=HTMLResponse)
def buscar_placa(request: Request, txtPlacaVehiculo: str = Form("")):
    sesion_web.exigir_opcion(request, RUTA_ORDEN)
    vista = VistaRegistrarOrdenTrabajo()
    vista.txtPlacaVehiculo = txtPlacaVehiculo
    return vista.onBuscarPlacaClick()


@router.post("/registrar-orden-trabajo/confirmar-orden", response_class=HTMLResponse)
def confirmar_orden(request: Request, txtPlacaVehiculo: str = Form(""), txtKilometraje: str = Form(""),
                    txtMotivoIngreso: str = Form(""), cmbMecanicoDisponible: str = Form(""),
                    confirmarKilometraje: str = Form("false")):
    sesion_web.exigir_opcion(request, RUTA_ORDEN)
    vista = VistaRegistrarOrdenTrabajo()
    vista.txtPlacaVehiculo, vista.txtKilometraje = txtPlacaVehiculo, txtKilometraje
    vista.txtMotivoIngreso, vista.cmbMecanicoDisponible = txtMotivoIngreso, cmbMecanicoDisponible
    return vista.onConfirmarOrdenClick(DatosFormulario(confirmarKilometraje=confirmarKilometraje == "true"))
