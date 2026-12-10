"""DataTypes de entrada (`datos`) de INV. Infraestructura, no son clases del diagrama."""
from __future__ import annotations

from geartrace.nucleo_comun.entradas import EntradaConUsuario


class EntradaLocalizarArticulo(EntradaConUsuario):
    """VistaLocalizarArticulo.txtTerminoBusqueda."""

    txtTerminoBusqueda: str = ""
