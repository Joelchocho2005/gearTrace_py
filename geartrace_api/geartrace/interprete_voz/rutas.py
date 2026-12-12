"""POST /alexa: endpoint HTTPS de la skill (en producción, https://<app>.up.railway.app/alexa). Infraestructura.

ask-sdk-webservice-support verifica la firma de Amazon (Signature-256 + SignatureCertChainUrl) y que la
petición tenga menos de 150 s. ALEXA_VERIFICAR_FIRMA=0 la desactiva: solo para pruebas locales.
Una petición inválida (firma, hora o ALEXA_SKILL_ID) → 400 sin tocar el inventario.
"""
from __future__ import annotations

import logging

from ask_sdk_core.exceptions import AskSdkException
from ask_sdk_webservice_support.webservice_handler import WebserviceSkillHandler
from fastapi import APIRouter, Depends, Request
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from geartrace.interprete_voz.skill import crear_skill
from geartrace.nucleo_comun import configuracion
from geartrace.nucleo_comun.base_datos import obtenerSesion

router = APIRouter(tags=["Intérprete de Voz"])
log = logging.getLogger("geartrace.alexa")


def crear_manejador(sesion) -> WebserviceSkillHandler:
    verificar = configuracion.leer("ALEXA_VERIFICAR_FIRMA", "1") != "0"
    return WebserviceSkillHandler(skill=crear_skill(sesion), verify_signature=verificar,
                                  verify_timestamp=verificar)


@router.post("/alexa")
async def alexa(request: Request, sesion: Session = Depends(obtenerSesion)):
    cuerpo = (await request.body()).decode("utf-8")
    try:
        respuesta = await run_in_threadpool(crear_manejador(sesion).verify_request_and_dispatch,
                                            dict(request.headers), cuerpo)
    except AskSdkException as error:
        log.warning("Petición de Alexa rechazada: %s", error)
        return JSONResponse({"detail": "Petición de Alexa inválida"}, status_code=400)
    return JSONResponse(respuesta)
