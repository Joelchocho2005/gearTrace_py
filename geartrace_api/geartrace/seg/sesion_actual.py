"""Usuario de la sesión actual (Gestión de Usuarios y Seguridad, ISeguridad). Infraestructura.

usuario_actual: dependencia de FastAPI que comprueba la firma del JWT, que la Sesion siga vigente
(no cerrada ni expirada) y que el usuario esté activo; entrega el Usuario. Si algo falla responde
401 con "vista": "mostrarMensaje". Los demás módulos la importan desde aquí (todos requieren
ISeguridad); antes estaba en el Núcleo Común, que no debe depender de ningún módulo.
La autorización por rol NO se hace aquí: la hace cada Controlador con ControladorValidarRol.
"""
from __future__ import annotations

import jwt
from fastapi import Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from geartrace.nucleo_comun import configuracion
from geartrace.nucleo_comun.autenticacion import leer_token, no_autorizado, token_actual
from geartrace.nucleo_comun.base_datos import obtenerSesion
from geartrace.seg.Modelo.Sesion import Sesion
from geartrace.seg.Modelo.Usuario import Usuario


def usuario_actual(token: str = Depends(token_actual), sesion: Session = Depends(obtenerSesion)):
    try:
        carga = leer_token(token)
    except jwt.PyJWTError:
        raise no_autorizado() from None
    vigente = sesion.scalars(
        select(Sesion).where(Sesion.token == token, Sesion.fechaExpiracion > configuracion.ahora())
    ).first()
    usuario = sesion.get(Usuario, int(carga["sub"])) if vigente else None
    if usuario is None or not usuario.activo or vigente.idUsuario != usuario.idUsuario:
        raise no_autorizado()
    return usuario
