"""Llamadas del front a la API por httpx (infraestructura, CLAUDE.md sección 6, paso 2).

Las clases VistaX llaman a `llamar(...)`: envía el token de la sesión del navegador como
`Authorization: Bearer` y devuelve la respuesta como RespuestaApi (siempre con «vista»).
El token se fija por petición con `usar_token` (una ContextVar: cada petición del front corre
en su propio contexto, así dos usuarios nunca comparten token).
"""
from __future__ import annotations

from contextvars import ContextVar

import httpx

from nucleo_web import configuracion
from nucleo_web.respuesta import RespuestaApi

TEXTO_SIN_CONEXION = "No se pudo conectar con el servidor de GearTrace. Intente nuevamente."
TEXTO_ERROR_SERVIDOR = "El servidor respondió con un error ({codigo}). Intente nuevamente."

_token: ContextVar[str | None] = ContextVar("gt_token", default=None)
_cliente: httpx.Client | None = None


class SesionExpirada(Exception):
    """La API respondió 401: el token no sirve; el front vuelve al inicio de sesión."""


def usar_token(token: str | None) -> None:
    _token.set(token)


def _http() -> httpx.Client:
    global _cliente
    if _cliente is None:
        _cliente = httpx.Client(timeout=configuracion.ESPERA_API_SEG)
    return _cliente


def _cabeceras() -> dict[str, str]:
    token = _token.get()
    return {"Authorization": f"Bearer {token}"} if token else {}


def llamar(metodo: str, ruta: str, json: dict | None = None, params: dict | None = None) -> RespuestaApi:
    """Llama a la ruta REST y devuelve la respuesta JSON del Controlador. Nunca lanza, salvo SesionExpirada."""
    try:
        r = _http().request(metodo, configuracion.api_url() + ruta, json=json, params=params,
                            headers=_cabeceras())
    except httpx.HTTPError:
        return RespuestaApi(vista=None, texto=TEXTO_SIN_CONEXION, sinConexion=True)
    if r.status_code == 401 and _token.get():
        raise SesionExpirada()
    try:
        datos = r.json()
    except ValueError:
        datos = None
    if not isinstance(datos, dict):
        return RespuestaApi(vista=None, texto=TEXTO_ERROR_SERVIDOR.format(codigo=r.status_code))
    if r.status_code >= 500 and "texto" not in datos:
        datos = {"vista": None, "texto": TEXTO_ERROR_SERVIDOR.format(codigo=r.status_code)}
    return RespuestaApi(**datos)


def descargar(ruta: str) -> httpx.Response | None:
    """Descarga un archivo de la API (PDF). None si no hay conexión."""
    try:
        r = _http().get(configuracion.api_url() + ruta, headers=_cabeceras())
    except httpx.HTTPError:
        return None
    if r.status_code == 401 and _token.get():
        raise SesionExpirada()
    return r
