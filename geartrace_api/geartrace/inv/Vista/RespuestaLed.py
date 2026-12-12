"""RespuestaLed: «DataType» de la interfaz con la tira LED (docs/interfaces-y-despliegue.md).

Respuesta de POST /led. `confirmado` es True solo si la Raspberry ejecutó la acción. OutBoundTiraLed
también la devuelve con confirmado=False cuando el servicio no responde (EX 4.1). Copia en geartrace_led.py.
"""
from __future__ import annotations

from pydantic import BaseModel


class RespuestaLed(BaseModel):
    confirmado: bool
    indice: int
    mensaje: str
