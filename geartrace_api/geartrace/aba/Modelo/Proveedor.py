"""Proveedor: clase del diagrama «ABA - Proveedores y Abastecimiento». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class Proveedor:
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.ruc: str | None = None
        self.razonSocial: str | None = None
        self.correoContacto: str | None = None
        self.telefono: str | None = None
        self.activo: bool | None = None
