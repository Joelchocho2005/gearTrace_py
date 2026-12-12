"""VistaCerrarSesion: clase del diagrama «SEG - Usuarios y Seguridad» (botón «Cerrar sesión» de la barra lateral)."""
from __future__ import annotations

from nucleo_web import cliente_api
from nucleo_web.plantillas import renderizar_pagina

PLANTILLA = "seg/VistaCerrarSesion.html"


class VistaCerrarSesion:
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.lblUsuarioActual = None

    def onCerrarSesionClick(self):
        """Botón «Cerrar sesión» → ControladorCerrarSesion.cerrarSesion(). Aunque la API no responda o la
        sesión ya haya vencido, el navegador olvida el token (la ruta borra las cookies)."""
        try:
            respuesta = cliente_api.llamar("DELETE", "/seg/sesion")
        except cliente_api.SesionExpirada:
            respuesta = None
        return self.mostrarSesionCerrada(respuesta)

    def mostrarSesionCerrada(self, datos=None):
        """Página «Sesión cerrada» con el enlace para volver a iniciar sesión."""
        return renderizar_pagina(PLANTILLA, vista=self, datos=datos, titulo="Sesión cerrada")
