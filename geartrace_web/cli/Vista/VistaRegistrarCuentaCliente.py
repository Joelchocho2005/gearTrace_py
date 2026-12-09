"""VistaRegistrarCuentaCliente: clase del diagrama «CLI - Clientes». Generado por herramientas/generar_esqueleto.py."""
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
        raise NotImplementedError("Fase 8")

    def mostrarConfirmacionCuenta(self):
        raise NotImplementedError("Fase 8")
