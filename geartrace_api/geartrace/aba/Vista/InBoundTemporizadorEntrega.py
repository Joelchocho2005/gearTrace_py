"""InBoundTemporizadorEntrega: clase del diagrama «ABA - Proveedores y Abastecimiento». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class InBoundTemporizadorEntrega:
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Vista
    Estereotipo: «boundary»
    """

    def __init__(self) -> None:
        self.fechaVerificacion = None
        self.pedidosVencidosDetectados = None

    def recibirEventoVerificacionPlazo(self, fecha):
        raise NotImplementedError("Fase 8")
