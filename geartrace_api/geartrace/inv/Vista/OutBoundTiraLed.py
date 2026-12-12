"""OutBoundTiraLed: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

import json
import time

import httpx
from pydantic import ValidationError

from geartrace.inv.Vista.RespuestaLed import RespuestaLed
from geartrace.inv.Vista.SolicitudLed import SolicitudLed
from geartrace.nucleo_comun import configuracion


class OutBoundTiraLed:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Vista
    Estereotipo: «boundary»
    """

    def __init__(self) -> None:
        self.indiceLed = None
        self.colorHex = None
        self.estadoEncendido = None

    def enviarEncendidoLed(self, indice, color):
        """POST /led con SolicitudLed(accion="encender"). Devuelve RespuestaLed; nunca lanza (EX 4.1)."""
        return _enviar(self, indice, color, "encender")

    def enviarApagadoLed(self, indice):
        """POST /led con SolicitudLed(accion="apagar"). Devuelve RespuestaLed; nunca lanza."""
        return _enviar(self, indice, "#000000", "apagar")


def _enviar(frontera: OutBoundTiraLed, indice, color, accion: str) -> RespuestaLed:
    """Firma del diagrama (decisión 1): por dentro arma SolicitudLed y devuelve RespuestaLed.

    Destino LED_URL (en producción, el dominio fijo de ngrok de la Raspberry) con la cabecera
    X-Clave-Led. Toda la llamada (conexión y lectura) dura como máximo led_espera_llamada_seg(),
    para que la búsqueda completa no pase de LED_TIEMPO_ESPERA_SEG (2 s, RNF-DIS-01). Error, rechazo o tiempo agotado →
    RespuestaLed(confirmado=False, ...) para que el controlador muestre el aviso de EX 4.1.
    """
    frontera.indiceLed = indice
    try:
        solicitud = SolicitudLed(indice=indice, colorHex=color, accion=accion)
    except ValidationError:
        return RespuestaLed(confirmado=False, indice=indice if isinstance(indice, int) else -1,
                            mensaje="Solicitud de LED inválida (índice 0 a 4 y color #RRGGBB)")
    espera = configuracion.led_tiempo_espera_seg()
    limite = time.monotonic() + configuracion.led_espera_llamada_seg()
    url = configuracion.leer("LED_URL", "http://127.0.0.1:8100").rstrip("/") + "/led"
    cabeceras = {"X-Clave-Led": configuracion.leer("LED_CLAVE"),
                 "ngrok-skip-browser-warning": "1"}  # el plan gratis de ngrok no debe mostrar su aviso
    try:
        # httpx limita cada fase por separado; con el tope total se corta la lectura a tiempo
        with httpx.Client(timeout=httpx.Timeout(configuracion.led_espera_llamada_seg())) as http:
            with http.stream("POST", url, json=solicitud.model_dump(), headers=cabeceras) as r:
                estado, tipo, cuerpo = r.status_code, r.headers.get("content-type", ""), _leer_hasta(r, limite)
        datos = json.loads(cuerpo) if "json" in tipo and cuerpo else {}
        if estado == 200:
            respuesta = RespuestaLed.model_validate(datos)
        else:
            mensaje = datos.get("mensaje") if isinstance(datos, dict) else None
            respuesta = RespuestaLed(confirmado=False, indice=indice,
                                     mensaje=mensaje or f"El servicio LED respondió HTTP {estado}")
    except httpx.TimeoutException:
        respuesta = RespuestaLed(confirmado=False, indice=indice,
                                 mensaje=f"El servicio LED no respondió en {espera:g} s")
    except (httpx.HTTPError, ValueError) as error:
        respuesta = RespuestaLed(confirmado=False, indice=indice, mensaje=f"Servicio LED no disponible: {error}")
    if respuesta.confirmado:
        frontera.colorHex = solicitud.colorHex.upper() if accion == "encender" else None
        frontera.estadoEncendido = accion == "encender"
    return respuesta


def _leer_hasta(respuesta: httpx.Response, limite: float) -> bytes:
    """Lee el cuerpo y corta si pasa la hora límite (aunque el servidor siga mandando datos de a poco)."""
    partes = []
    for parte in respuesta.iter_bytes():
        partes.append(parte)
        if time.monotonic() > limite:
            raise httpx.ReadTimeout("tiempo total agotado")
    return b"".join(partes)
