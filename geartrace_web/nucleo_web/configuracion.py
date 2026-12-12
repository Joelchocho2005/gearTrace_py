"""Configuración del front (infraestructura). Variables del entorno o del .env de la raíz del repositorio.

- API_URL: dirección de geartrace_api (Railway en producción, http://localhost:8000 en desarrollo).
- GEARTRACE_ENTORNO: «produccion» marca las cookies como Secure (solo HTTPS).
"""
from __future__ import annotations

import os
from pathlib import Path

RAIZ_WEB = Path(__file__).resolve().parents[1]      # geartrace_web/
RAIZ_REPO = RAIZ_WEB.parent


def _leer_env(ruta: Path) -> dict[str, str]:
    valores: dict[str, str] = {}
    if ruta.is_file():
        for linea in ruta.read_text(encoding="utf-8").splitlines():
            linea = linea.strip()
            if linea and not linea.startswith("#") and "=" in linea:
                clave, valor = linea.split("=", 1)
                valores[clave.strip()] = valor.strip().strip('"').strip("'")
    return valores


_ARCHIVO = _leer_env(RAIZ_REPO / ".env")


def leer(clave: str, defecto: str = "") -> str:
    return os.environ.get(clave, _ARCHIVO.get(clave, defecto))


def api_url() -> str:
    """Se lee en cada llamada: las pruebas y el escritorio pueden cambiarla en tiempo de ejecución."""
    return leer("API_URL", "http://localhost:8000").rstrip("/")


def es_produccion() -> bool:
    return leer("GEARTRACE_ENTORNO", "desarrollo") == "produccion"


COOKIE_TOKEN = "gt_token"        # JWT de la API (httpOnly)
COOKIE_USUARIO = "gt_usuario"    # usuario, rol y permisos para armar el menú (httpOnly)
ESPERA_API_SEG = 15.0            # la API corre en el plan gratis de Railway: el primer arranque tarda
