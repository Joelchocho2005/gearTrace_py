"""InBoundTemporizadorLed: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class InBoundTemporizadorLed:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Vista
    Estereotipo: «boundary»
    """

    def __init__(self) -> None:
        self.indiceLedExpirado = None
        self.tiempoTranscurrido = None

    def recibirEventoTiempoCumplido(self, indice, sesion):
        """Lo dispara el Planificador de Agentes Tiempo cuando vence IndicadorLED.tiempoLimite."""
        from geartrace.inv import ensamblado

        self.indiceLedExpirado = indice
        controlador = ensamblado.crear_controlador_apagar_indicador()
        return controlador.procesarTiempoCumplido(indice, sesion)
