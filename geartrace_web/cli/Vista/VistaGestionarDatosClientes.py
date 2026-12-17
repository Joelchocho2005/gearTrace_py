"""VistaGestionarDatosClientes: clase del diagrama «CLI - Clientes»."""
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
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarFichaCliente(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")
