"""Rutas del front de CLI (infraestructura). CLI no está entre los 4 CU implementados: no tiene
pantallas (sus clases VistaX existen en cli/Vista/). El router se monta para que crear_app(["cli", ...])
mantenga la misma forma en todos los módulos."""
from __future__ import annotations

from fastapi import APIRouter

router = APIRouter(prefix="/cli")
