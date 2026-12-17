"""Rutas del front de FIN (infraestructura): leen el formulario, arman la Vista y llaman a su on...Click()."""
from __future__ import annotations

from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse, Response

from fin.Vista.VistaConsultarComprobantes import PLANTILLA as PLANTILLA_COMPROBANTES
from fin.Vista.VistaConsultarComprobantes import VistaConsultarComprobantes
from fin.Vista.VistaEmitirFacturaInterna import PLANTILLA as PLANTILLA_FACTURA
from fin.Vista.VistaEmitirFacturaInterna import VistaEmitirFacturaInterna
from nucleo_web import cliente_api, sesion_web
from nucleo_web.plantillas import pagina

router = APIRouter(prefix="/fin")
RUTA_FACTURA = "/fin/emitir-factura-interna"
RUTA_COMPROBANTES = "/fin/consultar-comprobantes"


@router.get("/emitir-factura-interna", response_class=HTMLResponse)
def pagina_emitir_factura(request: Request):
    """Estado 1: la tabla de órdenes pendientes se llena con onSolicitarOrdenesPendientesClick()."""
    sesion_web.exigir_opcion(request, RUTA_FACTURA)
    vista = VistaEmitirFacturaInterna()
    respuesta = cliente_api.llamar("GET", "/fin/ordenes-pendientes")
    vista.tablaOrdenesPendientes = respuesta.get("tablaOrdenesPendientes") or []
    return pagina(request, PLANTILLA_FACTURA, titulo="Emitir factura interna", vista=vista,
                  texto=None if respuesta.vista else respuesta.texto)


@router.post("/emitir-factura-interna/ordenes-pendientes", response_class=HTMLResponse)
def solicitar_ordenes_pendientes(request: Request):
    sesion_web.exigir_opcion(request, RUTA_FACTURA)
    return VistaEmitirFacturaInterna().onSolicitarOrdenesPendientesClick()


@router.post("/emitir-factura-interna/seleccionar-orden", response_class=HTMLResponse)
def seleccionar_orden(request: Request, txtCodigoOrdenSeleccionada: str = Form("")):
    sesion_web.exigir_opcion(request, RUTA_FACTURA)
    vista = VistaEmitirFacturaInterna()
    vista.txtCodigoOrdenSeleccionada = txtCodigoOrdenSeleccionada.strip().upper()
    return vista.onSeleccionarOrdenClick()


@router.post("/emitir-factura-interna/emitir-comprobante", response_class=HTMLResponse)
def emitir_comprobante(request: Request, txtCodigoOrdenSeleccionada: str = Form("")):
    sesion_web.exigir_opcion(request, RUTA_FACTURA)
    vista = VistaEmitirFacturaInterna()
    vista.txtCodigoOrdenSeleccionada = txtCodigoOrdenSeleccionada.strip().upper()
    return vista.onEmitirComprobanteClick()


@router.get("/comprobantes/{numeroComprobante}/pdf")
def pdf_comprobante(request: Request, numeroComprobante: str):
    """Botón «Descargar PDF» → ControladorEmitirFacturaInterna.generarPdf(comprobante) en la API."""
    sesion_web.exigir_opcion(request, RUTA_FACTURA)
    r = cliente_api.descargar(f"/fin/comprobantes/{numeroComprobante}/pdf")
    if r is None or r.status_code != 200:
        return HTMLResponse("No se pudo obtener el PDF del comprobante.",
                            status_code=502 if r is None else r.status_code)
    return Response(r.content, media_type="application/pdf",
                    headers={"Content-Disposition": f'attachment; filename="{numeroComprobante}.pdf"'})


@router.get("/consultar-comprobantes", response_class=HTMLResponse)
def pagina_consultar_comprobantes(request: Request):
    """La tabla se llena al cargar con onConsultarComprobantesClick() (hx-trigger «load» del formulario)."""
    sesion_web.exigir_opcion(request, RUTA_COMPROBANTES)
    return pagina(request, PLANTILLA_COMPROBANTES, titulo="Consultar comprobantes", vista=VistaConsultarComprobantes())


@router.post("/consultar-comprobantes/consultar", response_class=HTMLResponse)
def consultar_comprobantes(request: Request, txtFiltroClienteOEstado: str = Form("")):
    sesion_web.exigir_opcion(request, RUTA_COMPROBANTES)
    vista = VistaConsultarComprobantes()
    vista.txtFiltroClienteOEstado = txtFiltroClienteOEstado.strip()
    return vista.onConsultarComprobantesClick()
