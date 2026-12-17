"""VistaRegistrarCuentaCliente: clase del diagrama «CLI - Clientes»."""
from __future__ import annotations


class VistaRegistrarCuentaCliente:
    """
    Módulo: Gestión de Clientes (CLI)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtCedulaRuc = None
        self.txtNombresCompletos = None
        self.txtCorreoElectronico = None
        self.txtContrasenaCuenta = None

    def onRegistrarCuentaClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarConfirmacionCuenta(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")
