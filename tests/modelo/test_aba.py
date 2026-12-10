"""Operaciones del Modelo de ABA usadas por CU-ABA-05."""
from decimal import Decimal

import pytest
from sqlalchemy.exc import IntegrityError

from geartrace.aba.Modelo.LineaPedido import LineaPedido
from geartrace.aba.Modelo.PedidoReposicion import PedidoReposicion
from geartrace.aba.Modelo.Proveedor import Proveedor


def _linea(codigo, cantidad, precio):
    return LineaPedido(codigoArticulo=codigo, cantidad=cantidad, precioUnitario=Decimal(precio),
                       subtotal=Decimal(precio) * cantidad)


def test_tieneLineas_y_calcularTotal():
    pedido = PedidoReposicion(codigoPedido="PED-2026-001", ruc="0190012345001")
    assert pedido.tieneLineas() is False
    assert pedido.calcularTotal() == Decimal("0.00")
    pedido.lineasPedido += [_linea("FLT-001", 2, "8.50"), _linea("LUB-001", 1, "32.00")]
    assert pedido.tieneLineas() is True
    assert pedido.calcularTotal() == Decimal("49.00") == pedido.total


def test_sumarCantidad_recalcula_subtotal():
    linea = _linea("FLT-001", 2, "8.50")
    linea.sumarCantidad(3)
    assert (linea.cantidad, linea.subtotal) == (5, Decimal("42.50"))


def test_emitir_pasa_a_generado_con_codigo_correlativo(sesion):
    pedido = PedidoReposicion(codigoPedido="BOR-PRUEBA", ruc="0190012345001", estado="Borrador")
    pedido.emitir(sesion)
    anio = pedido.fechaEmision.year
    assert pedido.estado == "Generado" and pedido.codigoPedido == f"PED-{anio}-001"


def test_emitir_borrador_guardado_cambia_codigo_y_conserva_lineas(sesion_demo):
    """El borrador ya persistido cambia de PK al emitir; las líneas lo siguen (ON UPDATE CASCADE)."""
    borrador = PedidoReposicion(codigoPedido="BOR-PRUEBA", ruc="0190012345001", estado="Borrador")
    borrador.lineasPedido.append(_linea("FLT-001", 4, "8.50"))
    sesion_demo.add(borrador)
    sesion_demo.commit()
    borrador.emitir(sesion_demo)
    borrador.guardar(sesion_demo)
    codigo = borrador.codigoPedido
    sesion_demo.expunge_all()
    assert sesion_demo.get(PedidoReposicion, "BOR-PRUEBA") is None
    emitido = sesion_demo.get(PedidoReposicion, codigo)
    assert codigo.startswith("PED-") and [l.cantidad for l in emitido.lineasPedido] == [4]


def test_guardar_persiste_pedido_y_lineas(sesion_demo):
    pedido = PedidoReposicion(codigoPedido="BOR-PRUEBA", ruc="0190012345001")
    pedido.lineasPedido.append(_linea("FLT-001", 4, "8.50"))
    pedido.calcularTotal()
    pedido.emitir(sesion_demo)
    pedido.guardar(sesion_demo)
    codigo = pedido.codigoPedido
    sesion_demo.expunge_all()
    guardado = sesion_demo.get(PedidoReposicion, codigo)
    assert guardado.estado == "Generado" and guardado.total == Decimal("34.00")
    assert [(l.codigoArticulo, l.cantidad) for l in guardado.lineasPedido] == [("FLT-001", 4)]


def test_guardar_con_error_deshace_y_relanza(sesion_demo):
    pedido = PedidoReposicion(codigoPedido="PED-2026-009", ruc="RUC-INEXISTENTE")
    with pytest.raises(IntegrityError):
        pedido.guardar(sesion_demo)
    assert sesion_demo.get(PedidoReposicion, "PED-2026-009") is None  # la sesión sigue usable


def test_composicion_borra_lineas(sesion_demo):
    pedido = PedidoReposicion(codigoPedido="PED-2026-002", ruc="0190012345001")
    pedido.lineasPedido.append(_linea("FLT-001", 1, "8.50"))
    pedido.guardar(sesion_demo)
    sesion_demo.delete(pedido)
    sesion_demo.commit()
    assert sesion_demo.query(LineaPedido).count() == 0


def test_catalogo_del_proveedor(sesion_demo):
    proveedor = sesion_demo.get(Proveedor, "0190067890001")
    assert sorted(a.codigo for a in proveedor.articulos) == ["FRN-001", "FRN-002", "SUS-001", "SUS-002"]
