"""Estado de conexión del servicio LED de la Raspberry Pi (infraestructura, no es una clase del diagrama).

La barra superior de las pantallas de INV muestra si la Raspberry está conectada (estado 1 de
VistaLocalizarArticulo y componente «Estado del dispositivo» del estándar visual). La API consulta
`GET {LED_URL}/salud` del servicio LED (abierto, sin X-Clave-Led) con la misma espera máxima de
2 s del LED (RNF-DIS-01). No enciende ni apaga nada: por eso no pasa por OutBoundTiraLed.
"""
from __future__ import annotations

import httpx

from geartrace.nucleo_comun import configuracion


def consultar_estado_led() -> dict:
    """{"conectado": bool, "simulado": bool | None}. Nunca lanza."""
    url = configuracion.leer("LED_URL", "http://127.0.0.1:8100").rstrip("/") + "/salud"
    try:
        with httpx.Client(timeout=configuracion.led_tiempo_espera_seg()) as http:
            respuesta = http.get(url, headers={"ngrok-skip-browser-warning": "1"})
        if respuesta.status_code != 200:
            return {"conectado": False, "simulado": None}
        datos = respuesta.json() if "json" in respuesta.headers.get("content-type", "") else {}
        return {"conectado": True, "simulado": datos.get("simulado")}
    except (httpx.HTTPError, ValueError):
        return {"conectado": False, "simulado": None}
