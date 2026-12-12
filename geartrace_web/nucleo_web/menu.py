"""Navegación por rol (REQ-IU-03): el menú solo muestra lo que el rol puede usar.

Infraestructura del front. El grupo implementa únicamente sus 4 casos de uso, así que el menú tiene
solo esas pantallas; cada una se muestra según el permiso que exige su Controlador en la API
(seg/permisos.py), que llega al iniciar sesión. Las demás Vistas del diagrama existen como clases
(lo exige test_nombres_diagrama.py) pero no tienen pantalla.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Opcion:
    texto: str
    ruta: str
    permiso: str                            # permiso de la API que exige el Controlador

    def visible_para(self, usuario: dict | None, pwa: bool | None = None) -> bool:
        return bool(usuario) and self.permiso in usuario.get("permisos", [])


MODULOS: dict[str, tuple[str, list[Opcion]]] = {
    "inv": ("Inventario y Almacén", [
        Opcion("Localizar artículo", "/inv/localizar-articulo", "localizar_articulo"),
    ]),
    "ser": ("Vehículos y Servicio Técnico", [
        Opcion("Registrar orden de trabajo", "/ser/registrar-orden-trabajo", "registrar_orden_trabajo"),
    ]),
    "aba": ("Proveedores y Abastecimiento", [
        Opcion("Crear pedido de reposición", "/aba/crear-pedido-reposicion", "crear_pedido_reposicion"),
    ]),
    "fin": ("Facturación y Contabilidad", [
        Opcion("Emitir factura interna", "/fin/emitir-factura-interna", "emitir_factura"),
    ]),
    "cli": ("Clientes", []),
    "seg": ("Usuarios y Seguridad", []),
}


def secciones(modulos: list[str], usuario: dict | None, ruta_actual: str = "", pwa: bool = False) -> list[dict]:
    """Secciones del menú visibles para el usuario, en el orden de `modulos` (todas desplegadas)."""
    resultado = []
    for modulo in modulos:
        titulo, opciones = MODULOS[modulo]
        visibles = [o for o in opciones if o.visible_para(usuario, pwa)]
        if visibles:
            resultado.append({"modulo": modulo, "titulo": titulo, "opciones": visibles, "desplegada": True})
    return resultado


def buscar(ruta: str) -> tuple[str, Opcion] | None:
    for modulo, (_titulo, opciones) in MODULOS.items():
        for opcion in opciones:
            if opcion.ruta == ruta:
                return modulo, opcion
    return None


def primera_ruta(modulos: list[str], usuario: dict | None, pwa: bool = False) -> str | None:
    """Pantalla de inicio del rol: la primera que puede usar en esta app, o None si no tiene ninguna."""
    visibles = [o for s in secciones(modulos, usuario, pwa=pwa) for o in s["opciones"]]
    return visibles[0].ruta if visibles else None
