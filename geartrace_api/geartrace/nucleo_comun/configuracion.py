"""Configuración de la API (Núcleo Común). Lee variables del entorno y del archivo .env.

Infraestructura, no es una clase del diagrama. Sin dependencias nuevas: el .env se
lee con un analizador mínimo (CLAVE=valor, comentarios con #). Las variables del
entorno del proceso tienen prioridad sobre las del archivo.
"""
from __future__ import annotations

import os
from datetime import datetime, timedelta, timezone
from decimal import Decimal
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


# Hora del taller: Ecuador continental (UTC-5, sin horario de verano). Todas las fechas se
# guardan como hora local sin zona; en PostgreSQL cada conexión usa SET TIME ZONE con
# ZONA_HORARIA_BD, así timestamptz las interpreta igual (PENDIENTES.md, fase 3).
ZONA_HORARIA = timezone(timedelta(hours=-5), "America/Guayaquil")
ZONA_HORARIA_BD = "America/Guayaquil"


def ahora() -> datetime:
    """Fecha y hora local del taller, sin zona (naive)."""
    return datetime.now(ZONA_HORARIA).replace(tzinfo=None)


def jwt_secreto() -> str:
    secreto = leer("JWT_SECRETO")
    if not secreto:
        raise RuntimeError("Falta JWT_SECRETO en el entorno o en .env (ver .env.ejemplo)")
    return secreto


def jwt_horas_sesion() -> int:
    return int(leer("JWT_HORAS_SESION", "8"))


def led_tiempo_espera_seg() -> float:
    """Espera máxima del LED (EX 4.1, RNF-DIS-01): 2 s por defecto."""
    return float(leer("LED_TIEMPO_ESPERA_SEG", "2"))


MARGEN_BUSQUEDA_SEG = 0.2  # lo que queda para la consulta, la auditoría y la respuesta


def led_espera_llamada_seg() -> float:
    """Tiempo que se le da a la llamada al LED para que la búsqueda completa no pase de
    LED_TIEMPO_ESPERA_SEG (RNF-DIS-01): la espera menos el margen del resto de la búsqueda."""
    espera = led_tiempo_espera_seg()
    return max(espera - MARGEN_BUSQUEDA_SEG, espera / 2)


def tarifa_hora_mano_obra() -> Decimal:
    """Tarifa por hora de mano de obra (PENDIENTES.md, decisión 10)."""
    return Decimal(leer("TARIFA_HORA_MANO_OBRA", "15.00"))
