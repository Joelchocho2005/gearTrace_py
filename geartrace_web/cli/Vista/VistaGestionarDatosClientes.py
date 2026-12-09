"""VistaGestionarDatosClientes: clase del diagrama «CLI - Clientes». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class VistaGestionarDatosClientes:
    """
    Módulo: Gestión de Clientes (CLI)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtBusquedaCliente = None
        self.txtTelefono = None
        self.txtDireccion = None
        self.txtCorreoElectronico = None

    def onGuardarDatosClienteClick(self):
        raise NotImplementedError("Fase 8")

    def mostrarFichaCliente(self):
        raise NotImplementedError("Fase 8")
