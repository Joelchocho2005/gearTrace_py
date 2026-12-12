"""SolicitudLed: «DataType» de la interfaz con la tira LED (docs/interfaces-y-despliegue.md).

Mensaje que OutBoundTiraLed envía a POST /led del Controlador de Tira LED. Vive en inv/Vista porque
es el contenido de la frontera OutBoundTiraLed (subpaquete Vista de INV). geartrace_led.py tiene una
copia con los mismos campos (otro artefacto); tests/led/test_contrato_led.py comprueba que coincidan.
"""
from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


class SolicitudLed(BaseModel):
    indice: int = Field(ge=0, le=4, description="Posición en la maqueta de 5 LED (0 a 4)")
    colorHex: str = Field(pattern=r"^#[0-9A-Fa-f]{6}$", description="Color #RRGGBB")
    accion: Literal["encender", "apagar"]
