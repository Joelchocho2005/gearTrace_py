"""ControladorConsultarCatalogoProveedor: clase del diagrama «ABA - Proveedores y Abastecimiento». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import select

from geartrace.seg import permisos

if TYPE_CHECKING:
    from geartrace.inv.Controlador.ControladorConsultarInventario import ControladorConsultarInventario
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.aba.Modelo.Proveedor import Proveedor


class ControladorConsultarCatalogoProveedor:
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(
        self,
        consultarInventario: ControladorConsultarInventario | None = None,
        validarRol: ControladorValidarRol | None = None,
    ) -> None:
        self.proveedor: Proveedor | None = None
        self.consultarInventario = consultarInventario
        self.validarRol = validarRol

    def seleccionarProveedor(self, datos, sesion):
        """Proveedores activos para elegir (cmbProveedor / cmbProveedorDestinatario) y, si `datos`
        trae uno (cmbProveedor = RUC), su catálogo. Lo usa CU-ABA-05 para llenar la lista de
        proveedores (PENDIENTES.md, fase 4). Permiso: el de crear pedidos hasta que la fase 8
        defina el de consultar catálogos.
        """
        from geartrace.aba.Modelo.Proveedor import Proveedor

        self.validarRol.validarRol(datos.usuario, permisos.CREAR_PEDIDO_REPOSICION)
        activos = sesion.scalars(select(Proveedor).where(Proveedor.activo.is_(True))
                                 .order_by(Proveedor.razonSocial)).all()
        respuesta = {"vista": "mostrarCatalogoProveedor",
                     "proveedores": [{"ruc": p.ruc, "razonSocial": p.razonSocial} for p in activos]}
        ruc = (datos.cmbProveedor or "").strip()
        if ruc:
            self.proveedor = next((p for p in activos if p.ruc == ruc), None)
            respuesta["cmbProveedor"] = ruc
            respuesta["tablaCatalogoArticulos"] = [
                {"codigo": a.codigo, "nombre": a.nombre, "precioUnitario": str(a.precioUnitario)}
                for a in self.obtenerCatalogo(self.proveedor)]
        return respuesta

    def obtenerCatalogo(self, proveedor):
        """Artículos activos del catálogo del proveedor (asociación Proveedor → Articulo), por nombre."""
        self.proveedor = proveedor
        if proveedor is None:
            return []
        return sorted((a for a in proveedor.articulos if a.activo), key=lambda a: a.nombre)
