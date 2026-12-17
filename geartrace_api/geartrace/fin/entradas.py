"""DataTypes de entrada (`datos`) de FIN. Infraestructura, no son clases del diagrama."""
from __future__ import annotations

from geartrace.nucleo_comun.entradas import EntradaConUsuario


class EntradaSolicitarOrdenesPendientes(EntradaConUsuario):
    pass


class EntradaOrdenSeleccionada(EntradaConUsuario):
    """VistaEmitirFacturaInterna.txtCodigoOrdenSeleccionada (seleccionarOrden y emitirComprobante)."""

    txtCodigoOrdenSeleccionada: str = ""


class EntradaGenerarPdf(EntradaConUsuario):
    pass


class EntradaConsultarComprobantes(EntradaConUsuario):
    """VistaConsultarComprobantes.txtFiltroClienteOEstado (cédula/RUC o estado; vacío = todos)."""

    txtFiltroClienteOEstado: str = ""
