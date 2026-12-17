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

    def recibirEventoVerificacionPlazo(self, fecha, sesion):
        """Lo dispara el Planificador de Agentes Tiempo una vez al día."""
        from geartrace.aba.Controlador.ControladorNotificarRetrasoEntrega import ControladorNotificarRetrasoEntrega
        from geartrace.aba.Vista.OutBoundNotificacionRetraso import OutBoundNotificacionRetraso

        self.fechaVerificacion = fecha
        controlador = ControladorNotificarRetrasoEntrega(notificacionRetraso=OutBoundNotificacionRetraso())
        self.pedidosVencidosDetectados = controlador.verificarPlazos(fecha, sesion)
        return self.pedidosVencidosDetectados
