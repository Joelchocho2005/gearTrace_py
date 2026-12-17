"""Controlador de Tira LED (artefacto geartrace_led.py, Raspberry Pi, 127.0.0.1:8100).

Infraestructura del componente «Controlador de Tira LED» (ofrece ITiraLed, requiere IGpio).
- POST /led: SolicitudLed → RespuestaLed. Exige la cabecera X-Clave-Led igual a LED_CLAVE (si no, 401).
  Índice fuera de 0..4, color o acción inválidos → 400 sin tocar la tira.
- GET /salud: abierto (lo usan iniciar_ngrok.sh y el vigía del túnel).
- Tira real con rpi_ws281x (5 LED, GPIO 18, brillo moderado); con LED_SIMULADO=1 solo registra.
- led_local.db (SQLite, biblioteca estándar): estado_led, comando_led (bitácora) y configuracion.

Despliegue (DESPLIEGUE.md): escucha solo en 127.0.0.1:8100; la API de Railway llega por el túnel de ngrok
(https://<dominio>/led), que abre geartrace-ngrok.service. La Raspberry no abre puertos.
Desarrollo en el PC: el lanzador lo arranca con LED_SIMULADO=1 (PRUEBA-LOCAL.md).
Arranque: python geartrace_led.py   (LED_HOST, por defecto 127.0.0.1, y LED_PUERTO, por defecto 8100)
"""
from __future__ import annotations

import logging
import os
import secrets
import sqlite3
import threading
from collections.abc import Iterator
from contextlib import asynccontextmanager, contextmanager
from datetime import datetime
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, Header, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

CARPETA = Path(__file__).resolve().parent


def _leer_env() -> dict[str, str]:
    """En desarrollo lee el .env del repositorio; en la Raspberry manda el EnvironmentFile de systemd."""
    valores: dict[str, str] = {}
    for ruta in (CARPETA.parent / ".env", CARPETA / ".env"):
        if ruta.is_file():
            for linea in ruta.read_text(encoding="utf-8").splitlines():
                linea = linea.strip()
                if linea and not linea.startswith("#") and "=" in linea:
                    clave, valor = linea.split("=", 1)
                    valores[clave.strip()] = valor.strip().strip('"').strip("'")
    return valores


_ENV = _leer_env()


def leer(clave: str, defecto: str = "") -> str:
    return os.environ.get(clave, _ENV.get(clave, defecto))


LED_SIMULADO = leer("LED_SIMULADO", "1") == "1"
NUMERO_LEDS = 5
GPIO = 18
BRILLO = int(leer("LED_BRILLO", "64"))  # 0..255: moderado para no deslumbrar ni exigir la fuente
APAGADO = "#000000"

log = logging.getLogger("geartrace_led")


# ------------------------------------------------------------------ DataTypes (copia del contrato de la API)
class SolicitudLed(BaseModel):
    indice: int = Field(ge=0, le=4, description="Posición en la maqueta de 5 LED (0 a 4)")
    colorHex: str = Field(pattern=r"^#[0-9A-Fa-f]{6}$", description="Color #RRGGBB")
    accion: Literal["encender", "apagar"]


class RespuestaLed(BaseModel):
    confirmado: bool
    indice: int
    mensaje: str


# ------------------------------------------------------------------ led_local.db
def ruta_bd() -> Path:
    ruta = Path(leer("LED_BD", "led_local.db"))
    return ruta if ruta.is_absolute() else CARPETA / ruta


@contextmanager
def conectar() -> Iterator[sqlite3.Connection]:
    """Conexión a led_local.db: confirma al salir (o deshace si hubo error) y siempre la cierra.
    `with sqlite3.connect(...)` solo confirma; sin el close, el servicio (que corre días seguidos
    en la Raspberry) dejaría conexiones abiertas hasta que las recoja el recolector de basura."""
    conexion = sqlite3.connect(ruta_bd(), timeout=5)
    conexion.row_factory = sqlite3.Row
    try:
        with conexion:
            yield conexion
    finally:
        conexion.close()


def crear_bd() -> None:
    with conectar() as c:
        c.executescript("""
            CREATE TABLE IF NOT EXISTS estado_led (
                indice INTEGER PRIMARY KEY CHECK (indice BETWEEN 0 AND 4),
                encendido INTEGER NOT NULL DEFAULT 0,
                colorHex TEXT NOT NULL DEFAULT '#000000',
                actualizado TEXT
            );
            CREATE TABLE IF NOT EXISTS comando_led (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fechaHora TEXT NOT NULL,
                indice INTEGER NOT NULL,
                accion TEXT NOT NULL,
                colorHex TEXT NOT NULL,
                confirmado INTEGER NOT NULL,
                mensaje TEXT
            );
            CREATE TABLE IF NOT EXISTS configuracion (
                clave TEXT PRIMARY KEY,
                valor TEXT NOT NULL
            );
        """)
        c.executemany("INSERT OR IGNORE INTO estado_led (indice) VALUES (?)", [(i,) for i in range(NUMERO_LEDS)])
        c.executemany("INSERT OR REPLACE INTO configuracion (clave, valor) VALUES (?, ?)", [
            ("numero_leds", str(NUMERO_LEDS)), ("gpio", str(GPIO)), ("brillo", str(BRILLO)),
            ("simulado", "1" if LED_SIMULADO else "0"),
        ])


def registrar(solicitud: SolicitudLed, respuesta: RespuestaLed) -> None:
    ahora = datetime.now().isoformat(timespec="seconds")
    with conectar() as c:
        c.execute("INSERT INTO comando_led (fechaHora, indice, accion, colorHex, confirmado, mensaje) "
                  "VALUES (?, ?, ?, ?, ?, ?)",
                  (ahora, solicitud.indice, solicitud.accion, solicitud.colorHex.upper(),
                   int(respuesta.confirmado), respuesta.mensaje))
        if respuesta.confirmado:
            encendido = solicitud.accion == "encender"
            c.execute("UPDATE estado_led SET encendido = ?, colorHex = ?, actualizado = ? WHERE indice = ?",
                      (int(encendido), solicitud.colorHex.upper() if encendido else APAGADO, ahora,
                       solicitud.indice))


# ------------------------------------------------------------------ tira (GPIO o simulada)
class Tira:
    """Envuelve rpi_ws281x. Se crea al primer uso para que el PC (simulado) no necesite la librería."""

    def __init__(self) -> None:
        self._candado = threading.Lock()
        self._tira = None

    def _iniciar(self):
        if self._tira is None:
            from rpi_ws281x import PixelStrip  # solo existe en la Raspberry

            # (cantidad, GPIO 18 con PWM, 800 kHz, DMA 10, sin invertir, brillo, canal 0)
            self._tira = PixelStrip(NUMERO_LEDS, GPIO, 800000, 10, False, BRILLO, 0)
            self._tira.begin()
        return self._tira

    def pintar(self, indice: int, color_hex: str) -> None:
        if LED_SIMULADO:
            log.warning("[LED simulado] posición %s → %s", indice, color_hex.upper())
            return
        from rpi_ws281x import Color

        r, g, b = (int(color_hex[i:i + 2], 16) for i in (1, 3, 5))
        with self._candado:
            tira = self._iniciar()
            tira.setPixelColor(indice, Color(r, g, b))
            tira.show()


tira = Tira()

# ------------------------------------------------------------------ API
@asynccontextmanager
async def lifespan(_app: FastAPI):
    crear_bd()  # al arrancar (no al importar): las pruebas eligen antes la ruta con LED_BD
    yield


app = FastAPI(title="GearTrace LED", version="0.5.0", lifespan=lifespan)


@app.exception_handler(RequestValidationError)
def _solicitud_invalida(_request: Request, error: RequestValidationError) -> JSONResponse:
    """Índice fuera de 0..4, color o acción inválidos → 400 (no 422) sin encender nada."""
    campos = ", ".join(str(e["loc"][-1]) for e in error.errors())
    return JSONResponse(RespuestaLed(confirmado=False, indice=-1,
                                     mensaje=f"Solicitud inválida: {campos}").model_dump(), status_code=400)


def _clave_valida(recibida: str | None) -> bool:
    esperada = leer("LED_CLAVE")
    return bool(esperada) and recibida is not None and secrets.compare_digest(recibida, esperada)


@app.post("/led", response_model=RespuestaLed)
def led(solicitud: SolicitudLed, x_clave_led: str | None = Header(default=None)):
    if not _clave_valida(x_clave_led):
        return JSONResponse(RespuestaLed(confirmado=False, indice=solicitud.indice,
                                         mensaje="Clave del servicio LED ausente o incorrecta").model_dump(),
                            status_code=401)
    color = solicitud.colorHex if solicitud.accion == "encender" else APAGADO
    try:
        tira.pintar(solicitud.indice, color)
        respuesta = RespuestaLed(confirmado=True, indice=solicitud.indice,
                                 mensaje=f"LED {solicitud.indice} {'encendido' if solicitud.accion == 'encender' else 'apagado'}"
                                         f"{' (simulado)' if LED_SIMULADO else ''}")
    except Exception as error:  # fallo de la tira o del GPIO: se informa, no se cae el servicio
        log.exception("Fallo de la tira LED")
        respuesta = RespuestaLed(confirmado=False, indice=solicitud.indice, mensaje=f"Fallo de la tira: {error}")
    registrar(solicitud, respuesta)
    return respuesta


@app.get("/salud")
def salud() -> dict:
    return {"estado": "ok", "simulado": LED_SIMULADO}


if __name__ == "__main__":
    import uvicorn

    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    if not leer("LED_CLAVE"):
        log.warning("LED_CLAVE está vacía: el servicio rechazará todas las órdenes con 401")
    uvicorn.run(app, host=leer("LED_HOST", "127.0.0.1"), port=int(leer("LED_PUERTO", "8100")), log_level="info")
