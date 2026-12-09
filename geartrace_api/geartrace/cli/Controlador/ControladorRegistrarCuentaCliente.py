"""ControladorRegistrarCuentaCliente: clase del diagrama «CLI - Clientes». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.cli.Modelo.Cliente import Cliente
    from geartrace.cli.Controlador.ControladorGestionarClientes import ControladorGestionarClientes
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.cli.Modelo.CuentaCliente import CuentaCliente


class ControladorRegistrarCuentaCliente:
    """
    Módulo: Gestión de Clientes (CLI)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(
        self,
        gestionarClientes: ControladorGestionarClientes | None = None,
        validarRol: ControladorValidarRol | None = None,
    ) -> None:
        self.cliente: Cliente | None = None
        self.cuentaCliente: CuentaCliente | None = None
        self.gestionarClientes = gestionarClientes
        self.validarRol = validarRol

    def registrarCuenta(self):
        raise NotImplementedError("Fase 8")
