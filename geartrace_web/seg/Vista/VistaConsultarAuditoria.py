"""VistaConsultarAuditoria: clase del diagrama «SEG - Usuarios y Seguridad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class VistaConsultarAuditoria:
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtFiltroUsuario = None
        self.txtFechaConsulta = None
        self.tablaRegistroAuditoria = None

    def onFiltrarAuditoriaClick(self):
        raise NotImplementedError("Fase 8")

    def mostrarRegistrosAuditoria(self):
        raise NotImplementedError("Fase 8")
