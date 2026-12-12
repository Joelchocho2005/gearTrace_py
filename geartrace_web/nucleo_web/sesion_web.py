"""Sesión del navegador (infraestructura).

- gt_token: el JWT que entrega la API al iniciar sesión. Cookie httpOnly (el JavaScript de la
  página no la puede leer), SameSite=Lax y Secure en producción. Se reenvía a la API como
  `Authorization: Bearer` (CLAUDE.md, stack: autenticación).
- gt_usuario: nombre, rol y permisos, solo para armar el menú (REQ-IU-03). Si alguien la altera,
  vería opciones de más, pero la API rechaza la operación: la autorización real la hace cada
  Controlador con validarRol.
"""
from __future__ import annotations

import base64
import json

from fastapi import Request
from fastapi.responses import Response

from nucleo_web import cliente_api, configuracion

RUTA_INICIO_SESION = "/seg/iniciar-sesion"


class SinSesion(Exception):
    """No hay sesión iniciada: se redirige al inicio de sesión."""


class SinPermiso(Exception):
    """El rol no puede usar esta pantalla (REQ-IU-03)."""


def usuario(request: Request) -> dict | None:
    crudo = request.cookies.get(configuracion.COOKIE_USUARIO)
    if not crudo or not request.cookies.get(configuracion.COOKIE_TOKEN):
        return None
    try:
        return json.loads(base64.urlsafe_b64decode(crudo.encode()).decode())
    except (ValueError, UnicodeDecodeError):
        return None


def exigir(request: Request) -> dict:
    """Usuario de la sesión, o SinSesion. Además deja listo el token para las llamadas a la API."""
    datos = usuario(request)
    if datos is None:
        raise SinSesion()
    cliente_api.usar_token(request.cookies.get(configuracion.COOKIE_TOKEN))
    return datos


def exigir_opcion(request: Request, ruta: str) -> dict:
    """Como exigir, y además que la pantalla esté en el menú de esta app y sea visible para el rol."""
    from nucleo_web import menu

    datos = exigir(request)
    encontrada = menu.buscar(ruta)
    if encontrada is None or encontrada[0] not in request.app.state.modulos \
            or not encontrada[1].visible_para(datos, request.app.state.pwa):
        raise SinPermiso()
    return datos


def guardar(respuesta: Response, token: str, datos_usuario: dict) -> None:
    seguro = configuracion.es_produccion()
    crudo = base64.urlsafe_b64encode(json.dumps(datos_usuario).encode()).decode()
    for nombre, valor in ((configuracion.COOKIE_TOKEN, token), (configuracion.COOKIE_USUARIO, crudo)):
        respuesta.set_cookie(nombre, valor, httponly=True, secure=seguro, samesite="lax", path="/")


def borrar(respuesta: Response) -> None:
    for nombre in (configuracion.COOKIE_TOKEN, configuracion.COOKIE_USUARIO):
        respuesta.delete_cookie(nombre, path="/")
