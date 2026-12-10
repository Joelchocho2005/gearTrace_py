"""OutBoundInterpreteVoz: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class OutBoundInterpreteVoz:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Vista
    Estereotipo: «boundary»
    """

    def __init__(self) -> None:
        self.mensajeConfirmacion = None
        self.ubicacionEncontrada = None
        self.advertenciaStock = None

    def enviarConfirmacionVoz(self, mensaje):
        """Deja lista la confirmación hablada. En la fase 5 se envuelve en la respuesta JSON de la skill."""
        self.mensajeConfirmacion = mensaje
        return {"mensajeConfirmacion": mensaje, "ubicacionEncontrada": self.ubicacionEncontrada,
                "advertenciaStock": self.advertenciaStock}
