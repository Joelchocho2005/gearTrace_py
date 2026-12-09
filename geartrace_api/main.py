"""API de GearTrace (artefacto geartrace_api, Raspberry Pi 4, Uvicorn :8000).

Infraestructura, no es una clase del diagrama. Monta las rutas de cada módulo
(fase 3) y el endpoint /alexa del Intérprete de Voz (fase 5).
"""
from fastapi import FastAPI

app = FastAPI(title="GearTrace API", version="0.1.0")


@app.get("/salud")
def salud() -> dict:
    """Verifica que la API está arriba (la usa iniciar_ngrok.sh antes de abrir el túnel)."""
    return {"estado": "ok"}
