"""Configuración de la API (Núcleo Común). Lee variables del entorno y del archivo .env.

Infraestructura, no es una clase del diagrama. Sin dependencias nuevas: el .env se
lee con un analizador mínimo (CLAVE=valor, comentarios con #). Las variables del
entorno del proceso tienen prioridad sobre las del archivo.
"""
from __future__ import annotations

import os
from pathlib import Path

RAIZ_API = Path(__file__).resolve().parents[2]          # geartrace_api/
RAIZ_REPO = RAIZ_API.parent


def _leer_env(ruta: Path) -> dict[str, str]:
    valores: dict[str, str] = {}
    if not ruta.is_file():
        return valores
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        linea = linea.strip()
        if not linea or linea.startswith("#") or "=" not in linea:
            continue
        clave, valor = linea.split("=", 1)
        valores[clave.strip()] = valor.strip().strip('"').strip("'")
    return valores


# Se busca .env en geartrace_api/ y luego en la raíz del repositorio
_ARCHIVO: dict[str, str] = {}
for _ruta in (RAIZ_REPO / ".env", RAIZ_API / ".env"):
    _ARCHIVO.update(_leer_env(_ruta))


def leer(clave: str, defecto: str = "") -> str:
    return os.environ.get(clave, _ARCHIVO.get(clave, defecto))


ESQUEMAS = ("seg", "cli", "inv", "ser", "aba", "fin")


def url_bd() -> str:
    """DATABASE_URL: PostgreSQL (Supabase en producción, local en desarrollo).

    Formato: postgresql+psycopg://usuario:clave@servidor:puerto/base[?sslmode=require]
    """
    url = leer("DATABASE_URL")
    if not url:
        raise RuntimeError("Falta DATABASE_URL en el entorno o en .env (ver .env.ejemplo)")
    return url


def url_bd_pruebas() -> str:
    """DATABASE_URL_PRUEBAS: base aparte para las pruebas marcadas «postgres» (vacía = se saltan)."""
    return leer("DATABASE_URL_PRUEBAS")


def es_desarrollo() -> bool:
    return leer("GEARTRACE_ENTORNO", "desarrollo") == "desarrollo"
