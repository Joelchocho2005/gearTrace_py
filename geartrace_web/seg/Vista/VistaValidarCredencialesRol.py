"""VistaValidarCredencialesRol: clase del diagrama «SEG - Usuarios y Seguridad»."""
from __future__ import annotations


class VistaValidarCredencialesRol:
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.lblUsuarioAutenticado = None
        self.lblRolVerificado = None

    def onVerificarPermisoClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarResultadoValidacion(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")
