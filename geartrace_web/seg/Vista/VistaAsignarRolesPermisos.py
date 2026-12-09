"""VistaAsignarRolesPermisos: clase del diagrama «SEG - Usuarios y Seguridad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class VistaAsignarRolesPermisos:
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.cmbUsuarioSeleccionado = None
        self.cmbRolAsignado = None
        self.tablaPermisosRol = None

    def onAsignarRolPermisosClick(self):
        raise NotImplementedError("Fase 8")

    def mostrarPermisosAsignados(self):
        raise NotImplementedError("Fase 8")
