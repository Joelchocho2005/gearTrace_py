"""ControladorCerrarSesion: clase del diagrama «SEG - Usuarios y Seguridad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import select

from geartrace.nucleo_comun import configuracion

if TYPE_CHECKING:
    from geartrace.seg.Controlador.ControladorAuditoria import ControladorAuditoria
    from geartrace.seg.Modelo.Sesion import Sesion


class ControladorCerrarSesion:
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self, auditoria: ControladorAuditoria | None = None) -> None:
        self.sesion: Sesion | None = None
        self.auditoria = auditoria

    def cerrarSesion(self, datos, sesion):
        """Expira la Sesion del token (deja de valer aunque el JWT no haya vencido) y la audita."""
        from geartrace.seg.Modelo.Sesion import Sesion

        self.sesion = sesion.scalars(select(Sesion).where(Sesion.token == datos.token)).first()
        if self.sesion is not None:
            self.sesion.fechaExpiracion = configuracion.ahora()
            sesion.commit()
        self.auditoria.registrarAccion(datos.usuario, "Cierre de sesión", sesion)
        return {"vista": "mostrarSesionCerrada", "texto": "Sesión cerrada."}
