"""Rutas del front de SEG (infraestructura): solo leen el formulario y llaman a la Vista."""
from __future__ import annotations

from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse, Response

from nucleo_web import sesion_web
from nucleo_web.plantillas import pagina
from seg.Vista.VistaCerrarSesion import VistaCerrarSesion
from seg.Vista.VistaIniciarSesion import VistaIniciarSesion

router = APIRouter(prefix="/seg")


@router.get("/iniciar-sesion", response_class=HTMLResponse)
def pagina_iniciar_sesion(request: Request, expirada: int = 0):
    if sesion_web.usuario(request) and not expirada:
        return RedirectResponse("/", status_code=303)
    return pagina(request, "seg/VistaIniciarSesion.html", titulo="Iniciar sesión", vista=VistaIniciarSesion(),
                  expirada=bool(expirada))


@router.post("/iniciar-sesion")
def iniciar_sesion(request: Request, txtNombreUsuario: str = Form(""), txtContrasena: str = Form("")):
    vista = VistaIniciarSesion()
    vista.txtNombreUsuario, vista.txtContrasena = txtNombreUsuario, txtContrasena
    resultado = vista.onIniciarSesionClick()
    if isinstance(resultado, str):  # mostrarErrorAutenticacion()
        return HTMLResponse(resultado)
    datos_usuario = {**resultado.get("usuario", {}), "permisos": resultado.get("permisos", [])}
    if request.headers.get("HX-Request") == "true":
        respuesta: Response = Response(status_code=204, headers={"HX-Redirect": "/"})
    else:
        respuesta = RedirectResponse("/", status_code=303)
    sesion_web.guardar(respuesta, resultado.get("token"), datos_usuario)
    return respuesta


@router.post("/cerrar-sesion", response_class=HTMLResponse)
def cerrar_sesion(request: Request):
    vista = VistaCerrarSesion()
    datos = sesion_web.usuario(request)
    if datos:
        sesion_web.exigir(request)  # deja el token listo para la API
        vista.lblUsuarioActual = datos.get("nombreUsuario")
    respuesta = HTMLResponse(vista.onCerrarSesionClick())
    sesion_web.borrar(respuesta)
    return respuesta
