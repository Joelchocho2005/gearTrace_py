"""CU-FIN-01 Emitir factura interna. Demo: OT-2026-001 «Concluido» con repuestos, OT-2026-002
«Concluido» sin repuestos, OT-2026-003 «En Proceso». Tarifa de pruebas: 15.00 por hora."""
import pytest
from sqlalchemy import select

from geartrace.fin.Modelo.Comprobante import Comprobante
from geartrace.nucleo_comun import configuracion
from geartrace.seg.Modelo.RegistroAuditoria import RegistroAuditoria

ROLES = ["Gerente", "Mecánico", "Bodeguero", "Contador", "Cliente", "Proveedor"]


@pytest.fixture
def contador(como):
    return como("Contador")


def _emitir(cliente, cabeceras, codigo):
    return cliente.post("/fin/comprobantes", json={"txtCodigoOrdenSeleccionada": codigo}, headers=cabeceras)


def test_cu_fin_01_basico_lista_ordenes_pendientes(cliente, contador):
    cuerpo = cliente.get("/fin/ordenes-pendientes", headers=contador).json()
    assert cuerpo["vista"] == "mostrarOrdenesPendientes"
    assert [o["codigoOrden"] for o in cuerpo["tablaOrdenesPendientes"]] == ["OT-2026-002", "OT-2026-001"]


def test_cu_fin_01_basico_seleccionar_orden_concluida(cliente, contador):
    r = cliente.post("/fin/ordenes-pendientes/seleccion", json={"txtCodigoOrdenSeleccionada": "ot-2026-001"},
                     headers=contador)
    cuerpo = r.json()
    assert cuerpo["vista"] == "mostrarOrdenesPendientes" and cuerpo["txtCodigoOrdenSeleccionada"] == "OT-2026-001"
    assert len(cuerpo["ordenSeleccionada"]["actividades"]) == 3


def test_cu_fin_01_basico_emite_con_cargo_de_servicio_y_de_repuestos(cliente, contador, sesion_bd):
    cuerpo = _emitir(cliente, contador, "OT-2026-001").json()
    anio = configuracion.ahora().year
    assert cuerpo["vista"] == "mostrarComprobanteEmitido" and cuerpo["numeroComprobante"] == f"FAC-{anio}-001"
    assert cuerpo["estado"] == "Pendiente de Cobro" and cuerpo["cedulaCliente"] == "0102030405"
    # Servicio: 3.75 h × 15.00 = 56.25; Repuestos: 8.50 + 38.00 + 32.00 = 78.50
    assert [(c["tipo"], c["monto"]) for c in cuerpo["cargos"]] == [("Servicio", "56.25"), ("Repuesto", "78.50")]
    assert cuerpo["lblTotalComprobante"] == "134.75"
    assert sesion_bd.get(Comprobante, f"FAC-{anio}-001").total == pytest.approx(134.75)
    acciones = [r.accion for r in sesion_bd.scalars(select(RegistroAuditoria))]
    assert any(a.startswith(f"Emisión de comprobante FAC-{anio}-001") for a in acciones)  # RNF-SEC-03
    # Ya facturada: sale de la lista de pendientes y no se puede facturar otra vez
    pendientes = cliente.get("/fin/ordenes-pendientes", headers=contador).json()["tablaOrdenesPendientes"]
    assert [o["codigoOrden"] for o in pendientes] == ["OT-2026-002"]
    assert "ya tiene un comprobante" in _emitir(cliente, contador, "OT-2026-001").json()["texto"]


def test_cu_fin_01_basico_pdf_del_comprobante(cliente, contador):
    emitido = _emitir(cliente, contador, "OT-2026-001").json()
    r = cliente.get(emitido["urlPdf"], headers=contador)
    assert r.status_code == 200 and r.content.startswith(b"%PDF")
    assert cliente.get("/fin/comprobantes/FAC-1999-001/pdf", headers=contador).status_code == 404


def test_cu_fin_01_alt_4_1_orden_no_concluida(cliente, contador, sesion_bd):
    for ruta in ("/fin/ordenes-pendientes/seleccion", "/fin/comprobantes"):
        r = cliente.post(ruta, json={"txtCodigoOrdenSeleccionada": "OT-2026-003"}, headers=contador)
        assert r.json()["vista"] == "mostrarAlertaFacturacion"
        assert r.json()["texto"] == "La OT debe estar en estado Concluido"
    assert sesion_bd.scalars(select(Comprobante)).first() is None


def test_cu_fin_01_alt_6_1_sin_repuestos_omite_ese_cargo(cliente, contador):
    cuerpo = _emitir(cliente, contador, "OT-2026-002").json()
    assert [(c["tipo"], c["monto"]) for c in cuerpo["cargos"]] == [("Servicio", "37.50")]  # 2.5 h × 15.00
    assert cuerpo["lblTotalComprobante"] == "37.50"


def test_cu_fin_01_orden_inexistente(cliente, contador):
    r = _emitir(cliente, contador, "OT-2026-999")
    assert r.json() == {"vista": "mostrarAlertaFacturacion", "texto": "La OT OT-2026-999 no existe."}


@pytest.mark.parametrize("rol", ROLES)
def test_rnf_sec_02_solo_contador_y_gerente_emiten_factura(cliente, como, rol):
    r = _emitir(cliente, como(rol), "OT-2026-002")
    if rol in ("Contador", "Gerente"):
        assert r.status_code == 200 and r.json()["vista"] == "mostrarComprobanteEmitido"
    else:
        assert r.status_code == 403 and r.json()["vista"] == "mostrarMensaje"
        assert cliente.get("/fin/ordenes-pendientes", headers=como(rol)).status_code == 403
