"""Agentes Tiempo diarios: inventario crítico (INV) y retraso de entregas (ABA), y la limpieza de borradores
de pedido abandonados (ABA). Las alertas son solo dentro de la app: quedan en el registro «geartrace.alertas»."""
import logging
from datetime import timedelta
from decimal import Decimal

from geartrace.aba.Controlador.ControladorCrearPedidoReposicion import HORAS_BORRADOR_ABANDONADO
from geartrace.aba.Modelo.PedidoReposicion import ESTADO_BORRADOR, ESTADO_GENERADO, PedidoReposicion
from geartrace.aba.Vista.InBoundTemporizadorEntrega import InBoundTemporizadorEntrega
from geartrace.inv.Vista.InBoundTemporizadorStock import InBoundTemporizadorStock
from geartrace.nucleo_comun import configuracion
from geartrace.planificador_agentes_tiempo.planificador import TAREAS

RUC = "0190012345001"


def test_las_tres_tareas_del_planificador_estan_activas():
    assert {nombre: activa for nombre, _, activa in TAREAS} == {
        "apagado_led": True, "verificacion_stock": True, "verificacion_entregas": True}


def test_verificacion_stock_alerta_los_articulos_en_o_bajo_el_minimo(cliente, sesion_bd, caplog):
    inbound = InBoundTemporizadorStock()
    with caplog.at_level(logging.WARNING, logger="geartrace.alertas"):
        criticos = inbound.recibirEventoVerificacionStock(configuracion.ahora(), sesion_bd)
    assert "FRN-001" in criticos and "BUJ-002" in criticos      # 3 < 4 y 2 = 2
    assert "FRN-002" not in criticos                            # 6 > 2
    assert inbound.articulosBajoMinimo == criticos
    assert "Inventario crítico: artículo FRN-001 con stock 3" in caplog.text


def _pedido(sesion, codigo, estado, dias_de_atraso):
    ahora = configuracion.ahora()
    sesion.add(PedidoReposicion(codigoPedido=codigo, ruc=RUC, estado=estado, total=Decimal("0.00"),
                                fechaEmision=ahora - timedelta(days=10),
                                fechaEntregaEstimada=ahora - timedelta(days=dias_de_atraso)))
    sesion.commit()


def test_verificacion_entregas_avisa_solo_los_pedidos_generados_vencidos(cliente, sesion_bd, caplog):
    _pedido(sesion_bd, "PED-1999-001", ESTADO_GENERADO, 3)     # vencido hace 3 días
    _pedido(sesion_bd, "PED-1999-002", ESTADO_GENERADO, -2)    # todavía a tiempo
    _pedido(sesion_bd, "PED-1999-003", "Recibido", 5)          # ya llegó
    with caplog.at_level(logging.WARNING, logger="geartrace.alertas"):
        vencidos = InBoundTemporizadorEntrega().recibirEventoVerificacionPlazo(configuracion.ahora(), sesion_bd)
    assert "PED-1999-001" in vencidos
    assert "PED-1999-002" not in vencidos and "PED-1999-003" not in vencidos
    assert "pedido PED-1999-001 con 3 día(s) de atraso (para: Bodeguero)" in caplog.text


def test_crear_borrador_borra_los_abandonados(cliente, como, sesion_bd):
    viejo = configuracion.ahora() - timedelta(hours=HORAS_BORRADOR_ABANDONADO + 1)
    sesion_bd.add_all([
        PedidoReposicion(codigoPedido="BOR-VIEJO", ruc=RUC, estado=ESTADO_BORRADOR, fechaEmision=viejo),
        PedidoReposicion(codigoPedido="BOR-SINFECHA", ruc=RUC, estado=ESTADO_BORRADOR),
    ])
    sesion_bd.commit()
    r = cliente.post("/aba/pedidos", json={"cmbProveedorDestinatario": RUC}, headers=como("Bodeguero"))
    nuevo = r.json()["codigoPedido"]
    sesion_bd.expire_all()
    assert sesion_bd.get(PedidoReposicion, "BOR-VIEJO") is None
    assert sesion_bd.get(PedidoReposicion, "BOR-SINFECHA") is None
    reciente = sesion_bd.get(PedidoReposicion, nuevo)
    assert reciente.estado == ESTADO_BORRADOR and reciente.fechaEmision is not None


def test_pdf_del_pedido_solo_con_permiso(cliente, como):
    bodeguero = como("Bodeguero")
    codigo = cliente.post("/aba/pedidos", json={"cmbProveedorDestinatario": RUC}, headers=bodeguero).json()["codigoPedido"]
    cliente.post(f"/aba/pedidos/{codigo}/lineas", json={"cmbArticuloCatalogo": "FLT-001", "txtCantidadSolicitada": 2},
                 headers=bodeguero)
    emitido = cliente.post(f"/aba/pedidos/{codigo}/emitir", headers=bodeguero).json()["codigoPedido"]
    assert cliente.get(f"/aba/pedidos/{emitido}/pdf", headers=bodeguero).content.startswith(b"%PDF")
    assert cliente.get(f"/aba/pedidos/{emitido}/pdf", headers=como("Mecánico")).status_code == 403
