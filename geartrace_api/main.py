"""API de GearTrace (artefacto geartrace_api, Railway; Uvicorn en $PORT, :8000 en desarrollo).

Infraestructura, no es una clase del diagrama. Monta las rutas de cada módulo
(fase 3), el endpoint /alexa del Intérprete de Voz y el Planificador de Agentes Tiempo (fase 5).
Convierte AccesoDenegado en 403 y los HTTPException con detalle {"vista", "texto"} en ese mismo
cuerpo, para que el cliente siempre reciba "vista" (CLAUDE.md sección 6).
"""
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.exceptions import HTTPException
from fastapi.responses import JSONResponse

from geartrace.aba.rutas import router as rutas_aba
from geartrace.fin.rutas import router as rutas_fin
from geartrace.inv.rutas import router as rutas_inv
from geartrace.interprete_voz.rutas import router as rutas_alexa
from geartrace.nucleo_comun import configuracion
from geartrace.nucleo_comun import registro_modelos  # noqa: F401  (registra todas las entidades)
from geartrace.nucleo_comun.errores import AccesoDenegado
from geartrace.seg.rutas import router as rutas_seg
from geartrace.planificador_agentes_tiempo.planificador import Planificador
from geartrace.ser.rutas import router as rutas_ser


@asynccontextmanager
async def lifespan(_app: FastAPI):
    """Arranca el Planificador de Agentes Tiempo (PLANIFICADOR_ACTIVO=0 lo desactiva, p. ej. en pruebas)."""
    planificador = Planificador()
    if configuracion.leer("PLANIFICADOR_ACTIVO", "1") == "1":
        planificador.iniciar()
    yield
    await planificador.parar()


app = FastAPI(title="GearTrace API", version="0.5.0", lifespan=lifespan)

for _rutas in (rutas_seg, rutas_inv, rutas_ser, rutas_aba, rutas_fin, rutas_alexa):
    app.include_router(_rutas)


@app.exception_handler(AccesoDenegado)
def _acceso_denegado(_request: Request, error: AccesoDenegado) -> JSONResponse:
    return JSONResponse({"vista": "mostrarMensaje", "texto": error.texto}, status_code=403)


@app.exception_handler(HTTPException)
def _error_http(_request: Request, error: HTTPException) -> JSONResponse:
    cuerpo = error.detail if isinstance(error.detail, dict) else {"vista": "mostrarMensaje", "texto": str(error.detail)}
    return JSONResponse(cuerpo, status_code=error.status_code, headers=getattr(error, "headers", None))


@app.get("/salud")
def salud() -> dict:
    """Verifica que la API está arriba (chequeo de salud de Railway y de los clientes)."""
    return {"estado": "ok"}
