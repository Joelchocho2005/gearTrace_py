"""VistaPerfilContrasena: clase del diagrama «SEG - Usuarios y Seguridad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class VistaPerfilContrasena:
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtNombreMostrar = None
        self.txtContrasenaActual = None
        self.txtContrasenaNueva = None

    def onActualizarPerfilClick(self):
        raise NotImplementedError("Fase 8")

    def onCambiarContrasenaClick(self):
        raise NotImplementedError("Fase 8")

    def mostrarConfirmacionPerfil(self):
        raise NotImplementedError("Fase 8")
