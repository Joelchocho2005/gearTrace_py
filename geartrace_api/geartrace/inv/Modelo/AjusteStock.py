"""AjusteStock: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from datetime import date


class AjusteStock:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.idAjuste: int | None = None
        self.codigoArticulo: str | None = None
        self.cantidadAnterior: int | None = None
        self.cantidadContada: int | None = None
        self.motivo: str | None = None
        self.fechaHora: date | None = None
        self.usuarioResponsable: str | None = None
