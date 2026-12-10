"""CU-ABA-05 Crear pedido de reposición. Proveedor demo 0190012345001: FLT-001, FLT-002, LUB-001, LUB-002."""
import time

import pytest

from geartrace.aba.Modelo.PedidoReposicion import PedidoReposicion
from geartrace.nucleo_comun import configuracion

RUC = "0190012345001"


@pytest.fixture
def bodeguero(como):
    return como("Bodeguero")


def _nuevo_pedido(cliente, cabeceras) -> str:
    r = cliente.post("/aba/pedidos", json={"cmbProveedorDestinatario": RUC}, headers=cabeceras)
    assert r.json()["vista"] == "mostrarCatalogo", r.text
    return r.json()["codigoPedido"]


def _agregar(cliente, cabeceras, codigo, articulo, cantidad):
    return cliente.post(f"/aba/pedidos/{codigo}/lineas",
                        json={"cmbArticuloCatalogo": articulo, "txtCantidadSolicitada": cantidad},
                        headers=cabeceras).json()


def test_cu_aba_05_basico_seleccionar_agregar_y_emitir(cliente, bodeguero, sesion_bd):
    r = cliente.post("/aba/pedidos", json={"cmbProveedorDestinatario": RUC}, headers=bodeguero)
    cuerpo = r.json()
    assert cuerpo["vista"] == "mostrarCatalogo" and cuerpo["estado"] == "Borrador"
    assert [a["codigo"] for a in cuerpo["catalogo"]] == ["LUB-001", "FLT-001", "FLT-002", "LUB-002"]  # por nombre
    codigo = cuerpo["codigoPedido"]
    assert codigo.startswith("BOR-")

    cuerpo = _agregar(cliente, bodeguero, codigo, "FLT-001", 4)
    assert cuerpo["vista"] == "mostrarCatalogo" and cuerpo["lblTotalPedido"] == "34.00"
    cuerpo = _agregar(cliente, bodeguero, codigo, "LUB-001", "2")
    assert len(cuerpo["tablaLineasPedido"]) == 2 and cuerpo["lblTotalPedido"] == "98.00"

    r = cliente.post(f"/aba/pedidos/{codigo}/emitir", headers=bodeguero)
    cuerpo = r.json()
    anio = configuracion.ahora().year
    assert cuerpo["vista"] == "mostrarResumenPedido" and cuerpo["codigoPedido"] == f"PED-{anio}-001"
    assert cuerpo["estado"] == "Generado" and cuerpo["fechaEmision"] and cuerpo["lblTotalPedido"] == "98.00"
    assert sesion_bd.get(PedidoReposicion, codigo) is None  # el código provisional ya no existe
    assert len(sesion_bd.get(PedidoReposicion, f"PED-{anio}-001").lineasPedido) == 2


def test_cu_aba_05_basico_pdf_en_menos_de_3_s(cliente, bodeguero):
    codigo = _nuevo_pedido(cliente, bodeguero)
    _agregar(cliente, bodeguero, codigo, "FLT-002", 3)
    emitido = cliente.post(f"/aba/pedidos/{codigo}/emitir", headers=bodeguero).json()
    inicio = time.perf_counter()
    r = cliente.get(emitido["urlPdf"], headers=bodeguero)
    assert time.perf_counter() - inicio < 3  # RNF-COM-01
    assert r.status_code == 200 and r.headers["content-type"] == "application/pdf"
    assert r.content.startswith(b"%PDF")


def test_cu_aba_05_pdf_de_borrador_no_existe(cliente, bodeguero):
    codigo = _nuevo_pedido(cliente, bodeguero)
    assert cliente.get(f"/aba/pedidos/{codigo}/pdf", headers=bodeguero).status_code == 404


@pytest.mark.parametrize("cantidad", [0, -2, 2.5, "1.5", "", None, "tres"])
def test_cu_aba_05_alt_3_1_cantidad_no_valida(cliente, bodeguero, cantidad):
    codigo = _nuevo_pedido(cliente, bodeguero)
    cuerpo = _agregar(cliente, bodeguero, codigo, "FLT-001", cantidad)
    assert cuerpo["vista"] == "mostrarAlertaPedido"
    assert cuerpo["texto"] == "La cantidad debe ser un entero positivo."
    assert cuerpo["tablaLineasPedido"] == []  # no se agrega


def test_cu_aba_05_alt_3_2_articulo_duplicado_suma_cantidad(cliente, bodeguero):
    codigo = _nuevo_pedido(cliente, bodeguero)
    _agregar(cliente, bodeguero, codigo, "FLT-001", 2)
    cuerpo = _agregar(cliente, bodeguero, codigo, "FLT-001", 3)
    assert [(l["codigoArticulo"], l["cantidad"], l["subtotal"]) for l in cuerpo["tablaLineasPedido"]] == \
        [("FLT-001", 5, "42.50")]
    assert "se sumó la cantidad" in cuerpo["aviso"] and cuerpo["lblTotalPedido"] == "42.50"


def test_cu_aba_05_articulo_fuera_del_catalogo(cliente, bodeguero):
    codigo = _nuevo_pedido(cliente, bodeguero)
    cuerpo = _agregar(cliente, bodeguero, codigo, "FRN-001", 1)  # es de otro proveedor
    assert cuerpo["vista"] == "mostrarAlertaPedido" and "catálogo" in cuerpo["texto"]


def test_cu_aba_05_ex_5_1_pedido_sin_articulos(cliente, bodeguero):
    codigo = _nuevo_pedido(cliente, bodeguero)
    cuerpo = cliente.post(f"/aba/pedidos/{codigo}/emitir", headers=bodeguero).json()
    assert cuerpo["vista"] == "mostrarAlertaPedido"
    assert cuerpo["texto"] == "Debe ingresar al menos un artículo para poder generar el pedido"
    assert cuerpo["estado"] == "Borrador"


def test_cu_aba_05_ex_7_1_error_de_bd_conserva_los_datos(cliente, bodeguero, monkeypatch):
    codigo = _nuevo_pedido(cliente, bodeguero)
    _agregar(cliente, bodeguero, codigo, "FLT-001", 4)

    def guardar_con_falla(self, sesion):
        sesion.rollback()
        raise RuntimeError("base de datos caída")

    monkeypatch.setattr(PedidoReposicion, "guardar", guardar_con_falla)
    cuerpo = cliente.post(f"/aba/pedidos/{codigo}/emitir", headers=bodeguero).json()
    assert cuerpo["vista"] == "mostrarAlertaPedido"
    assert cuerpo["texto"] == "Error al guardar el pedido. Intente nuevamente"
    assert cuerpo["codigoPedido"] == codigo and cuerpo["estado"] == "Borrador"
    assert [l["cantidad"] for l in cuerpo["tablaLineasPedido"]] == [4]  # sin perder datos


def test_cu_aba_05_pedido_emitido_ya_no_se_edita(cliente, bodeguero):
    codigo = _nuevo_pedido(cliente, bodeguero)
    _agregar(cliente, bodeguero, codigo, "FLT-001", 1)
    emitido = cliente.post(f"/aba/pedidos/{codigo}/emitir", headers=bodeguero).json()["codigoPedido"]
    cuerpo = _agregar(cliente, bodeguero, emitido, "FLT-002", 1)
    assert cuerpo == {"vista": "mostrarAlertaPedido", "texto": "El pedido no existe o ya fue emitido."}


def test_cu_aba_05_roles(cliente, como):
    assert cliente.post("/aba/pedidos", json={"cmbProveedorDestinatario": RUC},
                        headers=como("Gerente")).json()["vista"] == "mostrarCatalogo"
    for rol in ("Mecánico", "Contador", "Cliente", "Proveedor"):
        r = cliente.post("/aba/pedidos", json={"cmbProveedorDestinatario": RUC}, headers=como(rol))
        assert r.status_code == 403, rol
