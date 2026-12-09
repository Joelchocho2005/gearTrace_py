"""ControladorLocalizarArticulo: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.inv.Modelo.Articulo import Articulo
    from geartrace.inv.Modelo.Caja import Caja
    from geartrace.inv.Controlador.ControladorActivarIndicadorLed import ControladorActivarIndicadorLed
    from geartrace.seg.Controlador.ControladorAuditoria import ControladorAuditoria
    from geartrace.inv.Controlador.ControladorBuscarArticulo import ControladorBuscarArticulo
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.inv.Vista.OutBoundInterpreteVoz import OutBoundInterpreteVoz


class ControladorLocalizarArticulo:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(
        self,
        interpreteVoz: OutBoundInterpreteVoz | None = None,
        buscarArticulo: ControladorBuscarArticulo | None = None,
        activarIndicadorLed: ControladorActivarIndicadorLed | None = None,
        validarRol: ControladorValidarRol | None = None,
        auditoria: ControladorAuditoria | None = None,
    ) -> None:
        self.articulo: Articulo | None = None
        self.caja: Caja | None = None
        self.interpreteVoz = interpreteVoz
        self.buscarArticulo = buscarArticulo
        self.activarIndicadorLed = activarIndicadorLed
        self.validarRol = validarRol
        self.auditoria = auditoria

    def localizarArticulo(self):
        raise NotImplementedError("Fase 3")

    def procesarComandoVoz(self, termino):
        raise NotImplementedError("Fase 3")
