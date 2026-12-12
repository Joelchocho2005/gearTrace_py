"""CU-FIN-01 · VistaEmitirFacturaInterna: los 5 estados de docs/pantallas.md, en el front del escritorio
del contador (crear_app(["fin", "seg"]), 1280×800).

Demo: OT-2026-001 concluida con repuestos, OT-2026-002 concluida sin repuestos, OT-2026-003 en proceso.
El orden importa: el estado 3 factura OT-2026-001 y el 5 OT-2026-002.
"""
from playwright.sync_api import expect

from tests.gui.conftest import capturar

RUTA = "/fin/emitir-factura-interna"
NOMBRE = "VistaEmitirFacturaInterna · {}"


def _abrir(abrir):
    return abrir("Contador", RUTA, app="escritorio")


def test_fin_1_ordenes_pendientes(abrir):
    pagina = _abrir(abrir)
    filas = pagina.locator("#tablaOrdenesPendientes tr[data-codigo]")
    expect(filas).to_have_count(2)
    expect(pagina.locator("#tablaOrdenesPendientes")).to_contain_text("OT-2026-001")
    expect(pagina.locator("#onEmitirComprobanteClick")).to_be_disabled()
    pagina.click("#onSolicitarOrdenesPendientesClick")  # «Actualizar»
    expect(filas).to_have_count(2)
    capturar(pagina, NOMBRE.format("1 órdenes pendientes"))


def test_fin_2_orden_seleccionada(abrir):
    pagina = _abrir(abrir)
    pagina.click("#tablaOrdenesPendientes tr[data-codigo='OT-2026-001']")
    expect(pagina.locator("#txtCodigoOrdenSeleccionada")).to_have_value("OT-2026-001")
    expect(pagina.locator("#onEmitirComprobanteClick")).to_be_enabled()
    expect(pagina.locator("#tablaOrdenesPendientes tr[data-codigo='OT-2026-001']")).to_have_attribute(
        "aria-selected", "true")
    capturar(pagina, NOMBRE.format("2 orden seleccionada"))


def test_fin_3_factura_emitida(abrir):
    pagina = _abrir(abrir)
    pagina.click("#tablaOrdenesPendientes tr[data-codigo='OT-2026-001']")
    expect(pagina.locator("#onEmitirComprobanteClick")).to_be_enabled()
    pagina.click("#onEmitirComprobanteClick")
    area = pagina.locator("#areaFacturacion")
    expect(area).to_contain_text("emitida.")
    expect(area).to_contain_text("Pendiente de Cobro")
    expect(pagina.locator("#tablaCargos tbody tr")).to_have_count(2)  # servicio y repuestos
    expect(area).not_to_contain_text("no registró repuestos")
    capturar(pagina, NOMBRE.format("3 factura emitida"))
    respuesta = pagina.request.get(pagina.get_by_role("link", name="Descargar PDF").get_attribute("href"))
    assert respuesta.status == 200 and respuesta.body()[:4] == b"%PDF"


def test_fin_4_alt_4_1_orden_no_concluida(abrir):
    pagina = _abrir(abrir)
    pagina.fill("#txtCodigoOrdenSeleccionada", "OT-2026-003")
    pagina.press("#txtCodigoOrdenSeleccionada", "Tab")  # evento change → onSeleccionarOrdenClick()
    expect(pagina.locator("#mensajes")).to_contain_text("La OT debe estar en estado Concluido")
    expect(pagina.locator("#panelOrdenSeleccionada")).to_contain_text("Estado: En Proceso")
    expect(pagina.locator("#onEmitirComprobanteClick")).to_be_disabled()
    capturar(pagina, NOMBRE.format("4 ALT 4.1 orden no concluida"))


def test_fin_5_alt_6_1_orden_sin_repuestos(abrir):
    pagina = _abrir(abrir)
    pagina.click("#tablaOrdenesPendientes tr[data-codigo='OT-2026-002']")
    expect(pagina.locator("#onEmitirComprobanteClick")).to_be_enabled()
    pagina.click("#onEmitirComprobanteClick")
    expect(pagina.locator("#areaFacturacion")).to_contain_text(
        "La orden no registró repuestos; no se generó cargo por repuesto.")
    expect(pagina.locator("#tablaCargos tbody tr")).to_have_count(1)
    capturar(pagina, NOMBRE.format("5 ALT 6.1 orden sin repuestos"))
