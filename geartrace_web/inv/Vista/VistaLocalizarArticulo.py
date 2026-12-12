"""VistaLocalizarArticulo: clase del diagrama «INV - Inventario y Almacén» (pantalla de CU-INV-07)."""
from __future__ import annotations

from nucleo_web import cliente_api
from nucleo_web.plantillas import renderizar_bloque

PLANTILLA = "inv/VistaLocalizarArticulo.html"


class VistaLocalizarArticulo:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtTerminoBusqueda = None
        self.lblUbicacionCaja = None
        self.lblStockDisponible = None

    def onLocalizarArticuloClick(self):
        """Botón «Localizar»: 1. localizarArticulo() de ControladorLocalizarArticulo con txtTerminoBusqueda."""
        respuesta = cliente_api.llamar("POST", "/inv/articulos/localizar",
                                       json={"txtTerminoBusqueda": self.txtTerminoBusqueda or ""})
        if respuesta.vista == "mostrarUbicacionExacta":
            return self.mostrarUbicacionExacta(respuesta)
        return self.mostrarMensaje(respuesta.texto)  # EX 2.1, EX 3.1 o error de conexión

    def mostrarUbicacionExacta(self, datos):
        """10. Tarjeta «Resultado»: artículo, ubicación (lblUbicacionCaja), stock (lblStockDisponible) y la
        posición del LED. Luego 11. mostrarMensaje(texto) por cada aviso (ALT 3.2 stock bajo, EX 4.1 LED)."""
        self.lblUbicacionCaja = datos.get("lblUbicacionCaja")
        self.lblStockDisponible = datos.get("lblStockDisponible")
        html = renderizar_bloque(PLANTILLA, "campoBusqueda", vista=self, oob=True)
        html += renderizar_bloque(PLANTILLA, "resultado", vista=self, datos=datos, oob=True)
        html += renderizar_bloque(PLANTILLA, "mensajes", oob=True)
        for aviso in datos.get("avisos") or []:
            html += self.mostrarMensaje(aviso)
        return html

    def mostrarMensaje(self, texto):
        """Aviso o error. Si ya se mostró una ubicación, se agrega debajo de la tarjeta (ALT 3.2, EX 4.1);
        si no, ocupa el lugar del resultado (EX 3.1) o, con la búsqueda vacía, va bajo el campo (EX 2.1)."""
        if self.lblUbicacionCaja is not None:
            return renderizar_bloque(PLANTILLA, "aviso", texto=texto)
        vacia = not (self.txtTerminoBusqueda or "").strip()
        html = renderizar_bloque(PLANTILLA, "campoBusqueda", vista=self, error=texto if vacia else None, oob=True)
        html += renderizar_bloque(PLANTILLA, "resultado", vista=self, mensaje=None if vacia else texto,
                                  oculto=vacia, oob=True)
        html += renderizar_bloque(PLANTILLA, "mensajes", oob=True)
        return html
