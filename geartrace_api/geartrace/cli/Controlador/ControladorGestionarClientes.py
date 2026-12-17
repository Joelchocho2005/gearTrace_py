"""ControladorGestionarClientes: clase del diagrama «CLI - Clientes»."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.cli.Modelo.Cliente import Cliente
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol


class ControladorGestionarClientes:
    """
    Módulo: Gestión de Clientes (CLI)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self, validarRol: ControladorValidarRol | None = None) -> None:
        self.cliente: Cliente | None = None
        self.validarRol = validarRol

    def guardarDatosCliente(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def obtenerCliente(self, cedulaRuc):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")
