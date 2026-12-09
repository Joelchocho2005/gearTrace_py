"""VistaGestionarCuentasUsuario: clase del diagrama «SEG - Usuarios y Seguridad». Generado por herramientas/generar_esqueleto.py."""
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
        raise NotImplementedError("Fase 8")

    def mostrarListadoUsuarios(self):
        raise NotImplementedError("Fase 8")
