"""geartrace_movil: PWA instalable en el celular del cliente (artefacto geartrace_movil, Vercel).

Infraestructura, no es una clase del diagrama. Monta crear_app(["cli", "seg"]) de geartrace_web
(las clases VistaX existen una sola vez, en geartrace_web/<mod>/Vista/) y agrega lo propio de una PWA:
manifest.webmanifest, sw.js (solo cachea estáticos; los datos siempre van a la API) e iconos.

Despliegue en Vercel: proyecto con Root Directory = raíz del repositorio; pyproject.toml de la raíz
indica el punto de entrada `geartrace_movil.app:app` (ver GUIA.md y PENDIENTES.md, fase 4).
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

RAIZ = Path(__file__).resolve().parent
WEB = RAIZ.parent / "geartrace_web"


def _cargar_crear_app():
    """Importa geartrace_web/app.py por su ruta (este archivo también se llama app.py)."""
    if "geartrace_web_app" not in sys.modules:
        spec = importlib.util.spec_from_file_location("geartrace_web_app", WEB / "app.py")
        modulo = importlib.util.module_from_spec(spec)
        sys.modules["geartrace_web_app"] = modulo
        spec.loader.exec_module(modulo)
    return sys.modules["geartrace_web_app"].crear_app


def crear_app_movil():
    app = _cargar_crear_app()(["cli", "seg"], nombre="GearTrace Cliente", pwa=True)
    app.mount("/pwa", StaticFiles(directory=RAIZ / "static"), name="pwa")

    @app.get("/manifest.webmanifest", include_in_schema=False)
    def manifiesto():
        return FileResponse(RAIZ / "manifest.webmanifest", media_type="application/manifest+json")

    @app.get("/sw.js", include_in_schema=False)
    def service_worker():
        # En la raíz para que su alcance sea toda la app
        return FileResponse(RAIZ / "sw.js", media_type="text/javascript",
                            headers={"Cache-Control": "no-cache", "Service-Worker-Allowed": "/"})

    return app


app = crear_app_movil()
