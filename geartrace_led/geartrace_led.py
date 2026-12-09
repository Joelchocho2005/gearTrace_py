"""Controlador de Tira LED (artefacto geartrace_led.py, Raspberry Pi, 127.0.0.1:8100).

Infraestructura del componente «Controlador de Tira LED» (ofrece ITiraLed, requiere IGpio).
POST /led (SolicitudLed → RespuestaLed) se implementa en la fase 5.
Arranque local: uvicorn geartrace_led:app --host 127.0.0.1 --port 8100
"""
import os

from fastapi import FastAPI

LED_SIMULADO = os.getenv("LED_SIMULADO", "1") == "1"

app = FastAPI(title="GearTrace LED", version="0.1.0")


@app.get("/salud")
def salud() -> dict:
    return {"estado": "ok", "simulado": LED_SIMULADO}
