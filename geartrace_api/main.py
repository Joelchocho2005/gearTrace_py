"""API de GearTrace (artefacto geartrace_api, Railway; Uvicorn en $PORT, :8000 en desarrollo).

Infraestructura, no es una clase del diagrama. Monta las rutas de cada módulo
(fase 3) y el endpoint /alexa del Intérprete de Voz (fase 5).
"""
from fastapi import FastAPI

app = FastAPI(title="GearTrace API", version="0.1.0")


@app.get("/salud")
def salud() -> dict:
    """Verifica que la API está arriba (chequeo de salud de Railway y de los clientes)."""
    return {"estado": "ok"}
