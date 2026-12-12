"""Front de GearTrace: crear_app(modulos) y la app web del taller (artefacto geartrace_web, Vercel).

Infraestructura, no es una clase del diagrama. Sin base de datos: las clases VistaX llaman a la
API (API_URL) por httpx (CLAUDE.md sección 6).

- crear_app(modulos): monta solo las rutas, plantillas y opciones de menú de esos módulos.
  geartrace_movil usa ["cli", "seg"] y geartrace_escritorio ["fin", "seg"].
- app: la web del taller con ["inv", "ser", "aba", "cli", "seg"]. En Vercel es el punto de
  entrada (app.py con la variable `app`, FastAPI sin configuración).
"""
from __future__ import annotations

import importlib
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
if str(RAIZ) not in sys.path:  # geartrace_movil y geartrace_escritorio importan este archivo desde otra carpeta
    sys.path.insert(0, str(RAIZ))

from fastapi import FastAPI  # noqa: E402
from fastapi.staticfiles import StaticFiles  # noqa: E402

from nucleo_web import rutas_comunes  # noqa: E402

MODULOS_VALIDOS = ("inv", "ser", "aba", "fin", "cli", "seg")
MODULOS_TALLER = ["inv", "ser", "aba", "cli", "seg"]


def crear_app(modulos: list[str], nombre: str = "GearTrace", pwa: bool = False) -> FastAPI:
    """App FastAPI del front con las Vistas de `modulos` (SEG siempre: inicio y cierre de sesión)."""
    desconocidos = set(modulos) - set(MODULOS_VALIDOS)
    if desconocidos:
        raise ValueError(f"Módulos desconocidos: {sorted(desconocidos)}")
    if "seg" not in modulos:
        modulos = [*modulos, "seg"]

    app = FastAPI(title=nombre, version="0.4.0", docs_url=None, redoc_url=None, openapi_url=None)
    app.state.modulos = list(modulos)
    app.state.nombre = nombre
    app.state.pwa = pwa
    app.mount("/static", StaticFiles(directory=RAIZ / "static"), name="static")
    for modulo in modulos:
        app.include_router(importlib.import_module(f"{modulo}.rutas").router)
    rutas_comunes.registrar(app)
    return app


app = crear_app(MODULOS_TALLER)
