"""Autenticación (Núcleo Común): JWT con PyJWT y dependencias de FastAPI.

Infraestructura, no es una clase del diagrama.
- crear_token / leer_token: firma y verificación del JWT (HS256, JWT_SECRETO, con el rol).
- usuario_actual: dependencia que lee `Authorization: Bearer <token>`, comprueba la firma, que la
  Sesion siga vigente (no cerrada ni expirada) y que el usuario esté activo; entrega el Usuario.
  Si algo falla responde 401 con "vista": "mostrarMensaje".
La autorización por rol NO se hace aquí: la hace cada Controlador con ControladorValidarRol.
"""
from __future__ import annotations

import secrets
from datetime import timedelta

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import select
from sqlalchemy.orm import Session

from geartrace.nucleo_comun import configuracion
from geartrace.nucleo_comun.base_datos import obtenerSesion

ALGORITMO = "HS256"
TEXTO_SESION_INVALIDA = "Sesión no válida o expirada. Inicie sesión nuevamente."

_portador = HTTPBearer(auto_error=False)


def crear_token(idUsuario: int, nombreRol: str | None) -> tuple[str, object, object]:
    """Devuelve (token, fechaInicio, fechaExpiracion) en hora local del taller."""
    inicio = configuracion.ahora()
    expiracion = inicio + timedelta(hours=configuracion.jwt_horas_sesion())
    carga = {
        "sub": str(idUsuario),
        "rol": nombreRol,
        "jti": secrets.token_hex(8),  # dos inicios de sesión nunca comparten token
        "exp": int((expiracion.replace(tzinfo=configuracion.ZONA_HORARIA)).timestamp()),
    }
    return jwt.encode(carga, configuracion.jwt_secreto(), algorithm=ALGORITMO), inicio, expiracion


def leer_token(token: str) -> dict:
    return jwt.decode(token, configuracion.jwt_secreto(), algorithms=[ALGORITMO])


def _no_autorizado() -> HTTPException:
    return HTTPException(status.HTTP_401_UNAUTHORIZED,
                         detail={"vista": "mostrarMensaje", "texto": TEXTO_SESION_INVALIDA},
                         headers={"WWW-Authenticate": "Bearer"})


def token_actual(credenciales: HTTPAuthorizationCredentials | None = Depends(_portador)) -> str:
    if credenciales is None or credenciales.scheme.lower() != "bearer":
        raise _no_autorizado()
    return credenciales.credentials


def usuario_actual(token: str = Depends(token_actual), sesion: Session = Depends(obtenerSesion)):
    from geartrace.seg.Modelo.Sesion import Sesion
    from geartrace.seg.Modelo.Usuario import Usuario

    try:
        carga = leer_token(token)
    except jwt.PyJWTError:
        raise _no_autorizado() from None
    vigente = sesion.scalars(
        select(Sesion).where(Sesion.token == token, Sesion.fechaExpiracion > configuracion.ahora())
    ).first()
    usuario = sesion.get(Usuario, int(carga["sub"])) if vigente else None
    if usuario is None or not usuario.activo or vigente.idUsuario != usuario.idUsuario:
        raise _no_autorizado()
    return usuario
