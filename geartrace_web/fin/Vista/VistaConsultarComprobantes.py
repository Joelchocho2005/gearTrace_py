"""VistaConsultarComprobantes: clase del diagrama «FIN - Facturación y Contabilidad».

Contador y Gerente ven todos los comprobantes y pueden filtrar por cédula/RUC o estado; el Cliente solo
ve los suyos (lo decide ControladorConsultarComprobantes en la API, RNF-SEC-02).
"""
from __future__ import annotations

from nucleo_web import cliente_api
from nucleo_web.plantillas import renderizar_bloque

PLANTILLA = "fin/VistaConsultarComprobantes.html"


class VistaConsultarComprobantes:
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtFiltroClienteOEstado = None
        self.tablaComprobantes = None

    def onConsultarComprobantesClick(self):
        """Al abrir la pantalla y con «Buscar» → consultarComprobantes() con txtFiltroClienteOEstado."""
        respuesta = cliente_api.llamar("GET", "/fin/comprobantes",
                                       params={"txtFiltroClienteOEstado": self.txtFiltroClienteOEstado or ""})
        return self.mostrarListadoComprobantes(respuesta)

    def mostrarListadoComprobantes(self, datos):
        """Tabla de comprobantes (vacía con su aviso si no hay) y el mensaje de la API, si trae uno."""
        if datos.vista == "mostrarListadoComprobantes":
            self.tablaComprobantes = datos.get("tablaComprobantes") or []
        html = renderizar_bloque(PLANTILLA, "panelComprobantes", vista=self, oob=True)
        html += renderizar_bloque(PLANTILLA, "mensajes", texto=datos.texto, oob=True)
        return html
