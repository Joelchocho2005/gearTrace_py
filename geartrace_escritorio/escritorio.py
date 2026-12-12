"""geartrace_escritorio: aplicación de escritorio del contador (artefacto geartrace_escritorio).

Infraestructura, no es una clase del diagrama. Levanta crear_app(["fin", "seg"]) de geartrace_web
con Uvicorn en 127.0.0.1 (puerto libre) en un hilo y abre una ventana de pywebview sobre esa
dirección. Las Vistas son las mismas de geartrace_web (existen una sola vez).

La API se toma de API_URL (variable de entorno, o archivo «geartrace_escritorio.env» junto al
ejecutable con la línea API_URL=https://...up.railway.app). Por defecto, http://localhost:8000.
Uso en desarrollo:  python geartrace_escritorio/escritorio.py
"""
from __future__ import annotations

import os
import socket
import sys
import threading
import time
from pathlib import Path

CONGELADO = getattr(sys, "frozen", False)           # ejecutable de PyInstaller
RAIZ_PAQUETE = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent.parent / "geartrace_web"))
CARPETA_EJECUTABLE = Path(sys.executable).parent if CONGELADO else Path(__file__).resolve().parent
if str(RAIZ_PAQUETE) not in sys.path:
    sys.path.insert(0, str(RAIZ_PAQUETE))

TITULO = "GearTrace · Contador"
MODULOS = ["fin", "seg"]


def leer_configuracion_local() -> None:
    """Carga API_URL (y GEARTRACE_ENTORNO) desde geartrace_escritorio.env si existe y no está en el entorno."""
    archivo = CARPETA_EJECUTABLE / "geartrace_escritorio.env"
    if not archivo.is_file():
        return
    for linea in archivo.read_text(encoding="utf-8").splitlines():
        if "=" in linea and not linea.strip().startswith("#"):
            clave, valor = linea.split("=", 1)
            os.environ.setdefault(clave.strip(), valor.strip().strip('"').strip("'"))


def puerto_libre() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def arrancar_servidor(puerto: int):
    """Uvicorn con el front FIN + SEG en un hilo demonio; devuelve el servidor cuando ya escucha."""
    import uvicorn

    from app import crear_app

    servidor = uvicorn.Server(uvicorn.Config(crear_app(MODULOS, nombre=TITULO), host="127.0.0.1", port=puerto,
                                             log_level="warning"))
    threading.Thread(target=servidor.run, daemon=True, name="uvicorn-escritorio").start()
    limite = time.monotonic() + 20
    while not servidor.started:
        if time.monotonic() > limite:
            raise RuntimeError("El servidor local de GearTrace no arrancó")
        time.sleep(0.05)
    return servidor


def main() -> None:
    import webview

    leer_configuracion_local()
    puerto = puerto_libre()
    servidor = arrancar_servidor(puerto)
    webview.settings["ALLOW_DOWNLOADS"] = True  # «Descargar PDF» del comprobante
    webview.create_window(TITULO, f"http://127.0.0.1:{puerto}/fin/emitir-factura-interna",
                          width=1280, height=800, min_size=(360, 600), background_color="#020617")
    webview.start()
    servidor.should_exit = True


if __name__ == "__main__":
    main()
