"""DataTypes de entrada (`datos`) de SER. Infraestructura, no son clases del diagrama."""
from __future__ import annotations

from geartrace.nucleo_comun.entradas import EntradaConUsuario


class EntradaBuscarPlaca(EntradaConUsuario):
    """VistaRegistrarOrdenTrabajo.txtPlacaVehiculo."""

    txtPlacaVehiculo: str = ""


class EntradaConfirmarOrden(EntradaConUsuario):
    """Campos de VistaRegistrarOrdenTrabajo. `confirmarKilometraje` es la segunda confirmación de ALT 7.2."""

    txtPlacaVehiculo: str = ""
    txtKilometraje: int | None = None
    txtMotivoIngreso: str = ""
    cmbMecanicoDisponible: int | None = None
    confirmarKilometraje: bool = False
