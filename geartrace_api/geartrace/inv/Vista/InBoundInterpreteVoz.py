"""InBoundInterpreteVoz: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class InBoundInterpreteVoz:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Vista
    Estereotipo: «boundary»
    """

    def __init__(self) -> None:
        self.comandoVozRecibido = None
        self.terminoPiezaExtraido = None

    def recibirComandoVoz(self, comando):
        raise NotImplementedError("Fase 5")
