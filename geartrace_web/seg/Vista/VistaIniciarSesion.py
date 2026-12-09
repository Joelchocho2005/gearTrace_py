"""VistaIniciarSesion: clase del diagrama «SEG - Usuarios y Seguridad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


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
        raise NotImplementedError("Fase 4")

    def mostrarErrorAutenticacion(self):
        raise NotImplementedError("Fase 4")
