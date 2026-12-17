"""InBoundTemporizadorStock: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class InBoundTemporizadorStock:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Vista
    Estereotipo: «boundary»
    """

    def __init__(self) -> None:
        self.fechaVerificacion = None
        self.articulosBajoMinimo = None

    def recibirEventoVerificacionStock(self, fecha, sesion):
        """Lo dispara el Planificador de Agentes Tiempo una vez al día."""
        from geartrace.inv.Controlador.ControladorEmitirAlertaStockBajo import ControladorEmitirAlertaStockBajo
        from geartrace.inv.Vista.OutBoundAlertaStock import OutBoundAlertaStock

        self.fechaVerificacion = fecha
        controlador = ControladorEmitirAlertaStockBajo(alertaStock=OutBoundAlertaStock())
        self.articulosBajoMinimo = controlador.procesarVerificacionStock(fecha, sesion)
        return self.articulosBajoMinimo
