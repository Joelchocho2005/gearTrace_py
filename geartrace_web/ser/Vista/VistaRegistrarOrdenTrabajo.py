"""VistaRegistrarOrdenTrabajo: clase del diagrama «SER - Vehículos y Servicio Técnico» (pantalla de CU-SER-04)."""
from __future__ import annotations

import re

from nucleo_web import cliente_api
from nucleo_web.plantillas import renderizar_bloque

PLANTILLA = "ser/VistaRegistrarOrdenTrabajo.html"


def _entero(texto):
    """«84 500» o «84.500» → 84500; vacío o con letras → None (la API lo trata como dato incompleto, ALT 7.1)."""
    limpio = re.sub(r"[\s. ]", "", str(texto or ""))
    return int(limpio) if limpio.isdigit() else None


class VistaRegistrarOrdenTrabajo:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtPlacaVehiculo = None
        self.txtKilometraje = None
        self.txtMotivoIngreso = None
        self.cmbMecanicoDisponible = None

    def onBuscarPlacaClick(self):
        """Botón «Buscar placa» → ControladorRegistrarOrdenTrabajo.buscarPlaca()."""
        respuesta = cliente_api.llamar("POST", "/ser/ordenes/buscar-placa",
                                       json={"txtPlacaVehiculo": self.txtPlacaVehiculo or ""})
        if respuesta.vista == "mostrarDatosVehiculoYMecanicos":
            return self.mostrarDatosVehiculoYMecanicos(respuesta)
        # ALT 2.1, EX 3.1 o EX 4.1: los campos de la orden quedan bloqueados
        bloqueo = renderizar_bloque(PLANTILLA, "datosVehiculo", vista=self, oob=True)
        bloqueo += renderizar_bloque(PLANTILLA, "panelOrden", vista=self, bloqueado=True, oob=True)
        return bloqueo + self.mostrarAlertaOrden(respuesta)

    def onConfirmarOrdenClick(self, datos=None):
        """Botón «Confirmar orden» → ControladorRegistrarOrdenTrabajo.confirmarOrden().

        `datos` (DatosFormulario) trae confirmarKilometraje: el campo oculto que vale True en la
        segunda pulsación de ALT 7.2 (kilometraje menor al último servicio). No es atributo del diagrama.
        """
        respuesta = cliente_api.llamar("POST", "/ser/ordenes", json={
            "txtPlacaVehiculo": self.txtPlacaVehiculo or "",
            "txtKilometraje": _entero(self.txtKilometraje),
            "txtMotivoIngreso": self.txtMotivoIngreso or "",
            "cmbMecanicoDisponible": _entero(self.cmbMecanicoDisponible),
            "confirmarKilometraje": bool(datos and datos.get("confirmarKilometraje")),
        })
        if respuesta.vista == "mostrarFichaOrdenCreada":
            return self.mostrarFichaOrdenCreada(respuesta)
        return self.mostrarAlertaOrden(respuesta)

    def mostrarDatosVehiculoYMecanicos(self, datos):
        """Datos del vehículo, último kilometraje y la lista de mecánicos disponibles; habilita la orden."""
        html = renderizar_bloque(PLANTILLA, "datosVehiculo", vista=self, datos=datos, oob=True)
        html += renderizar_bloque(PLANTILLA, "panelOrden", vista=self, datos=datos, bloqueado=False, oob=True)
        html += renderizar_bloque(PLANTILLA, "mensajes", oob=True)
        return html

    def mostrarFichaOrdenCreada(self, datos):
        """Ficha de la orden creada en «En Diagnóstico» en lugar del formulario."""
        html = renderizar_bloque(PLANTILLA, "panelOrden", vista=self, ficha=datos, oob=True)
        html += renderizar_bloque(PLANTILLA, "mensajes", oob=True,
                                  texto=f"Orden de trabajo {datos.get('codigoOrden')} registrada en estado "
                                        f"«{datos.get('estado')}».")
        return html

    def mostrarAlertaOrden(self, datos):
        """Avisos de buscarPlaca() y validarDatosOrden(). En ALT 7.2 deja lista la segunda confirmación."""
        html = renderizar_bloque(PLANTILLA, "mensajes", texto=datos.texto, oob=True)
        html += renderizar_bloque(PLANTILLA, "confirmacionKilometraje", oob=True,
                                  confirmar=bool(datos.get("requiereConfirmacion")))
        return html
