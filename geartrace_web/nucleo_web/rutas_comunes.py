"""Rutas comunes del front (infraestructura): inicio, salud y errores de sesión."""
from __future__ import annotations

from fastapi import APIRouter, FastAPI, Request
from fastapi.responses import HTMLResponse, RedirectResponse, Response

from nucleo_web import cliente_api, menu, sesion_web
from nucleo_web.plantillas import pagina

router = APIRouter()


@router.get("/salud")
def salud() -> dict:
    return {"estado": "ok"}


@router.get("/", response_class=HTMLResponse)
def inicio(request: Request):
    """Lleva a la primera pantalla que el rol puede usar; si no tiene ninguna en esta app, lo explica."""
    datos = sesion_web.exigir(request)
    destino = menu.primera_ruta(request.app.state.modulos, datos, request.app.state.pwa)
    if destino:
        return RedirectResponse(destino, status_code=303)
    return pagina(request, "inicio.html", titulo="Inicio")


def registrar(app: FastAPI) -> None:
    """Monta las rutas comunes y los manejadores de errores de sesión."""
    app.include_router(router)

    def _es_htmx(request: Request) -> bool:
        return request.headers.get("HX-Request") == "true"

    def _al_inicio_de_sesion(request: Request, expirada: bool) -> Response:
        destino = sesion_web.RUTA_INICIO_SESION + ("?expirada=1" if expirada else "")
        if _es_htmx(request):
            respuesta = Response(status_code=204, headers={"HX-Redirect": destino})
        else:
            respuesta = RedirectResponse(destino, status_code=303)
        if expirada:
            sesion_web.borrar(respuesta)
        return respuesta

    @app.exception_handler(sesion_web.SinSesion)
    def _sin_sesion(request: Request, _error):
        return _al_inicio_de_sesion(request, expirada=False)

    @app.exception_handler(cliente_api.SesionExpirada)
    def _sesion_expirada(request: Request, _error):
        return _al_inicio_de_sesion(request, expirada=True)

    @app.exception_handler(sesion_web.SinPermiso)
    def _sin_permiso(request: Request, _error):
        return pagina(request, "sin_permiso.html", status_code=403, titulo="Sin permiso")
