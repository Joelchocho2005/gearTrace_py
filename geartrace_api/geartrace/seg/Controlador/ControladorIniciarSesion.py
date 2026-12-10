"""ControladorIniciarSesion: clase del diagrama «SEG - Usuarios y Seguridad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

import bcrypt
from sqlalchemy import select

from geartrace.nucleo_comun.autenticacion import crear_token

if TYPE_CHECKING:
    from geartrace.seg.Controlador.ControladorAuditoria import ControladorAuditoria
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.seg.Modelo.Sesion import Sesion
    from geartrace.seg.Modelo.Usuario import Usuario


class ControladorIniciarSesion:
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(
        self,
        validarRol: ControladorValidarRol | None = None,
        auditoria: ControladorAuditoria | None = None,
    ) -> None:
        self.usuario: Usuario | None = None
        self.sesion: Sesion | None = None
        self.validarRol = validarRol
        self.auditoria = auditoria

    def iniciarSesion(self, datos, sesion):
        """Verifica usuario y contraseña (bcrypt), crea la Sesion con su JWT y la audita.

        Respuesta correcta: "vista": None (el cliente guarda el token y va al inicio) con el token,
        el usuario, su rol y sus permisos (para ocultar el menú, REQ-IU-03).
        """
        from geartrace.seg.Modelo.Sesion import Sesion
        from geartrace.seg.Modelo.Usuario import Usuario

        nombre = (datos.nombreUsuario or "").strip()
        if not nombre or not datos.contrasena:
            return {"vista": "mostrarErrorAutenticacion", "texto": "Ingrese su usuario y su contraseña."}
        self.usuario = sesion.scalars(select(Usuario).where(Usuario.nombreUsuario == nombre)).first()
        valido = (self.usuario is not None and self.usuario.activo and
                  bcrypt.checkpw(datos.contrasena.encode(), self.usuario.contrasenaCifrada.encode()))
        if not valido:
            self.auditoria.registrarAccion(self.usuario, f"Inicio de sesión fallido: {nombre}", sesion)
            return {"vista": "mostrarErrorAutenticacion", "texto": "Usuario o contraseña incorrectos."}

        rol = self.usuario.rol
        token, inicio, expiracion = crear_token(self.usuario.idUsuario, rol.nombre if rol else None)
        self.sesion = Sesion(token=token, fechaInicio=inicio, fechaExpiracion=expiracion,
                             idUsuario=self.usuario.idUsuario)
        sesion.add(self.sesion)
        sesion.commit()
        self.auditoria.registrarAccion(self.usuario, "Inicio de sesión", sesion)
        return {
            "vista": None,
            "token": token,
            "expira": expiracion,
            "usuario": {"idUsuario": self.usuario.idUsuario, "nombreUsuario": self.usuario.nombreUsuario,
                        "rol": rol.nombre if rol else None},
            "permisos": sorted(p.nombre for p in rol.permisos) if rol else [],
        }
