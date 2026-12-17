"""VistaGestionarCuentasUsuario: clase del diagrama «SEG - Usuarios y Seguridad»."""
from __future__ import annotations


class VistaGestionarCuentasUsuario:
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtNombreUsuario = None
        self.txtCorreoUsuario = None
        self.chkCuentaActiva = None

    def onGuardarUsuarioClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarListadoUsuarios(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")
