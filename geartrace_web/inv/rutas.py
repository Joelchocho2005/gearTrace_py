"""Rutas del front de INV (infraestructura): leen el formulario, arman la Vista y llaman a su on...Click()."""
from __future__ import annotations

from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse

from inv.Vista.VistaLocalizarArticulo import PLANTILLA as PLANTILLA_LOCALIZAR
from inv.Vista.VistaLocalizarArticulo import VistaLocalizarArticulo
from nucleo_web import cliente_api, sesion_web
from nucleo_web.plantillas import pagina, renderizar_bloque

router = APIRouter(prefix="/inv")
RUTA_LOCALIZAR = "/inv/localizar-articulo"


@router.get("/localizar-articulo", response_class=HTMLResponse)
def pagina_localizar_articulo(request: Request):
    """Estado 1 (inicial): campo vacío y «Todavía no ha buscado ningún artículo»."""
    sesion_web.exigir_opcion(request, RUTA_LOCALIZAR)
    return pagina(request, PLANTILLA_LOCALIZAR, titulo="Localizar artículo", vista=VistaLocalizarArticulo())


@router.post("/localizar-articulo", response_class=HTMLResponse)
def localizar_articulo(request: Request, txtTerminoBusqueda: str = Form("")):
    sesion_web.exigir_opcion(request, RUTA_LOCALIZAR)
    vista = VistaLocalizarArticulo()
    vista.txtTerminoBusqueda = txtTerminoBusqueda
    return vista.onLocalizarArticuloClick()


@router.get("/estado-led", response_class=HTMLResponse)
def estado_led(request: Request):
    """Barra superior de INV: ¿la Raspberry Pi (servicio LED) está conectada? Lo consulta la API."""
    sesion_web.exigir(request)
    respuesta = cliente_api.llamar("GET", "/inv/led/estado")
    return renderizar_bloque(PLANTILLA_LOCALIZAR, "estadoRaspberry", conectado=bool(respuesta.get("conectado")))
