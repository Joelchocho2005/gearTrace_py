"""VistaIniciarSesion: clase del diagrama «SEG - Usuarios y Seguridad» (pantalla de inicio de sesión)."""
from __future__ import annotations

from nucleo_web import cliente_api
from nucleo_web.plantillas import renderizar_bloque

PLANTILLA = "seg/VistaIniciarSesion.html"


class VistaIniciarSesion:
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtNombreUsuario = None
        self.txtContrasena = None
        self.lblMensajeAcceso = None

    def onIniciarSesionClick(self):
        """Botón «Ingresar» → ControladorIniciarSesion.iniciarSesion().

        Si el acceso es correcto la API responde "vista": None con el token: se devuelve esa respuesta
        para que la ruta guarde la sesión (cookies) y lleve al inicio. Si no, mostrarErrorAutenticacion().
        """
        respuesta = cliente_api.llamar("POST", "/seg/sesion", json={
            "nombreUsuario": self.txtNombreUsuario or "", "contrasena": self.txtContrasena or ""})
        if respuesta.vista is None and respuesta.get("token"):
            self.lblMensajeAcceso = None
            return respuesta
        return self.mostrarErrorAutenticacion(respuesta)

    def mostrarErrorAutenticacion(self, datos):
        """Mensaje de acceso denegado en lblMensajeAcceso (la contraseña nunca se vuelve a mostrar)."""
        self.lblMensajeAcceso = datos.texto
        return renderizar_bloque(PLANTILLA, "mensajeAcceso", vista=self, oob=True)
