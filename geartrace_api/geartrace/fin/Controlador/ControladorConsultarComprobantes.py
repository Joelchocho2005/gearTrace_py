"""ControladorConsultarComprobantes: clase del diagrama «FIN - Facturación y Contabilidad».

RNF-SEC-02: Contador y Gerente ven todos los comprobantes (con filtro por cédula/RUC o estado); el
Cliente solo ve los suyos. El Cliente se identifica por el correo de su Usuario, que debe ser el mismo
Cliente.correo (el diagrama no liga Usuario con Cliente: cambio D6 del diagrama, PENDIENTES.md).
"""
from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import func, or_, select

from geartrace.cli.Modelo.Cliente import Cliente
from geartrace.fin.Modelo.Comprobante import Comprobante
from geartrace.seg import permisos

if TYPE_CHECKING:
    from geartrace.cli.Controlador.ControladorGestionarClientes import ControladorGestionarClientes
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol

ROL_CLIENTE = "Cliente"


class ControladorConsultarComprobantes:
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(
        self,
        gestionarClientes: ControladorGestionarClientes | None = None,
        validarRol: ControladorValidarRol | None = None,
    ) -> None:
        self.comprobante: Comprobante | None = None
        self.gestionarClientes = gestionarClientes
        self.validarRol = validarRol

    def consultarComprobantes(self, datos, sesion):
        """VistaConsultarComprobantes.onConsultarComprobantesClick(): listado con txtFiltroClienteOEstado."""
        self.validarRol.validarRol(datos.usuario, permisos.CONSULTAR_COMPROBANTES)
        consulta = select(Comprobante).order_by(Comprobante.fechaEmision.desc(), Comprobante.numeroComprobante.desc())
        if _es_cliente(datos.usuario):
            cliente = _cliente_del_usuario(datos.usuario, sesion)
            if cliente is None:
                return {"vista": "mostrarListadoComprobantes", "tablaComprobantes": [], "texto": TEXTO_SIN_CLIENTE}
            consulta = consulta.where(Comprobante.cedulaCliente == cliente.cedulaRuc)
        filtro = (datos.txtFiltroClienteOEstado or "").strip()
        if filtro:
            consulta = consulta.where(or_(Comprobante.cedulaCliente == filtro,
                                          func.lower(Comprobante.estado) == filtro.lower()))
        return {"vista": "mostrarListadoComprobantes",
                "tablaComprobantes": [_fila(c) for c in sesion.scalars(consulta).all()]}

    def obtenerComprobante(self, numero, datos, sesion):
        """Un comprobante con sus cargos; el Cliente solo puede abrir los suyos (si no, «no existe»)."""
        self.validarRol.validarRol(datos.usuario, permisos.CONSULTAR_COMPROBANTES)
        comprobante = sesion.get(Comprobante, (numero or "").strip().upper())
        if comprobante is not None and _es_cliente(datos.usuario):
            cliente = _cliente_del_usuario(datos.usuario, sesion)
            if cliente is None or comprobante.cedulaCliente != cliente.cedulaRuc:
                comprobante = None
        if comprobante is None:
            return {"vista": "mostrarMensaje", "texto": TEXTO_NO_EXISTE.format(numero=numero)}
        self.comprobante = comprobante
        return {"vista": "mostrarListadoComprobantes", "tablaComprobantes": [_fila(comprobante)],
                "cargos": [{"tipo": c.tipo, "concepto": c.concepto, "monto": str(c.monto)} for c in comprobante.cargos]}


TEXTO_SIN_CLIENTE = "Su cuenta no está asociada a un cliente del taller (el correo no coincide)."
TEXTO_NO_EXISTE = "El comprobante {numero} no existe."


def _es_cliente(usuario) -> bool:
    return usuario is not None and usuario.rol is not None and usuario.rol.nombre == ROL_CLIENTE


def _cliente_del_usuario(usuario, sesion) -> Cliente | None:
    correo = (usuario.correo or "").strip().lower()
    if not correo:
        return None
    return sesion.scalars(select(Cliente).where(func.lower(Cliente.correo) == correo)).first()


def _fila(c: Comprobante) -> dict:
    return {"numeroComprobante": c.numeroComprobante, "fechaEmision": c.fechaEmision.isoformat() if c.fechaEmision else None,
            "codigoOrden": c.codigoOrden, "cedulaCliente": c.cedulaCliente, "estado": c.estado, "total": str(c.total)}
