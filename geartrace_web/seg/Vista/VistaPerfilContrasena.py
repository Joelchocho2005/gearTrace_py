"""VistaPerfilContrasena: clase del diagrama «SEG - Usuarios y Seguridad»."""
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
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def onCambiarContrasenaClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarConfirmacionPerfil(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")
