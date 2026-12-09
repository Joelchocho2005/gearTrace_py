"""ControladorAuditoria: clase del diagrama «SEG - Usuarios y Seguridad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.seg.Modelo.RegistroAuditoria import RegistroAuditoria


class ControladorAuditoria:
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.registroAuditoria: RegistroAuditoria | None = None

    def filtrarAuditoria(self):
        raise NotImplementedError("Fase 3")

    def registrarAccion(self, usuario, accion):
        raise NotImplementedError("Fase 3")
