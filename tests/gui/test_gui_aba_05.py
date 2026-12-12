"""CU-ABA-05 · VistaCrearPedidoReposicion: los 7 estados de docs/pantallas.md (rol Bodeguero, 1280×800).

Demo: «Frenos y Suspensiones Cuenca S.A.» (RUC 0190067890001) vende FRN-001, FRN-002, SUS-001 y SUS-002.
"""
from playwright.sync_api import expect

from tests.gui.conftest import capturar

RUTA = "/aba/crear-pedido-reposicion"
NOMBRE = "VistaCrearPedidoReposicion · {}"
PROVEEDOR = "0190067890001"


def _ver_catalogo(pagina) -> None:
    pagina.select_option("#cmbProveedorDestinatario", PROVEEDOR)
    pagina.click("#onSeleccionarProveedorClick")
    expect(pagina.locator("#cmbArticuloCatalogo")).to_be_enabled()


def _agregar(pagina, codigo: str, cantidad: str, lineas_esperadas: int | None = None) -> None:
    pagina.select_option("#cmbArticuloCatalogo", codigo)
    pagina.fill("#txtCantidadSolicitada", cantidad)
    pagina.click("#onAgregarArticuloClick")
    if lineas_esperadas is not None:
        expect(pagina.locator("#tablaLineasPedido tbody tr[data-codigo]")).to_have_count(lineas_esperadas)


def _tres_lineas(pagina) -> None:
    _agregar(pagina, "FRN-001", "4", 1)
    _agregar(pagina, "SUS-001", "2", 2)
    _agregar(pagina, "FRN-002", "1", 3)


def test_aba_1_catalogo_del_proveedor(abrir):
    pagina = abrir("Bodeguero", RUTA)
    _ver_catalogo(pagina)
    expect(pagina.locator("#cmbArticuloCatalogo option")).to_have_count(5)  # «Seleccione» + 4 artículos
    expect(pagina.locator("#tablaLineasPedido")).to_contain_text("Aún no hay artículos en el pedido.")
    expect(pagina.locator("#lblTotalPedido")).to_have_text("$0,00")
    capturar(pagina, NOMBRE.format("1 catálogo del proveedor"))


def test_aba_2_articulos_agregados(abrir):
    pagina = abrir("Bodeguero", RUTA)
    _ver_catalogo(pagina)
    _tres_lineas(pagina)
    expect(pagina.locator("#lblTotalPedido")).to_have_text("$404,50")  # 4×38 + 2×95 + 1×62,50
    capturar(pagina, NOMBRE.format("2 artículos agregados"))


def test_aba_3_pedido_emitido(abrir):
    pagina = abrir("Bodeguero", RUTA)
    _ver_catalogo(pagina)
    _tres_lineas(pagina)
    pagina.click("#onConfirmarEmitirPedidoClick")
    expect(pagina.locator("#panelDetalle")).to_contain_text("Estado: Generado")
    expect(pagina.locator("#mensajes")).to_contain_text("emitido con 3 artículos y estado «Generado»")
    capturar(pagina, NOMBRE.format("3 pedido emitido"))
    enlace = pagina.get_by_role("link", name="Descargar PDF")
    respuesta = pagina.request.get(enlace.get_attribute("href"))
    assert respuesta.status == 200 and respuesta.body()[:4] == b"%PDF"


def test_aba_4_alt_3_1_cantidad_no_valida(abrir):
    pagina = abrir("Bodeguero", RUTA)
    _ver_catalogo(pagina)
    _agregar(pagina, "FRN-001", "4", 1)
    _agregar(pagina, "SUS-001", "-2")
    expect(pagina.locator("#mensajes")).to_contain_text("La cantidad debe ser un entero positivo.")
    expect(pagina.locator("#tablaLineasPedido tbody tr[data-codigo]")).to_have_count(1)  # no se agregó
    capturar(pagina, NOMBRE.format("4 ALT 3.1 cantidad no válida"))


def test_aba_5_alt_3_2_articulo_duplicado(abrir):
    pagina = abrir("Bodeguero", RUTA)
    _ver_catalogo(pagina)
    _tres_lineas(pagina)
    _agregar(pagina, "FRN-001", "2", 3)
    fila = pagina.locator("#tablaLineasPedido tr[data-codigo='FRN-001']")
    expect(fila).to_have_class("gt-resaltada")
    expect(fila).to_contain_text("6")
    expect(pagina.locator("#panelDetalle")).to_contain_text("ya estaba en el pedido: se sumó la cantidad.")
    capturar(pagina, NOMBRE.format("5 ALT 3.2 artículo duplicado"))


def test_aba_6_ex_5_1_pedido_sin_articulos(abrir):
    pagina = abrir("Bodeguero", RUTA)
    _ver_catalogo(pagina)
    pagina.click("#onConfirmarEmitirPedidoClick")
    expect(pagina.locator("#mensajes")).to_contain_text(
        "Debe ingresar al menos un artículo para poder generar el pedido")
    capturar(pagina, NOMBRE.format("6 EX 5.1 pedido sin artículos"))


def test_aba_7_ex_7_1_error_al_guardar(abrir, monkeypatch):
    from geartrace.aba.Modelo.PedidoReposicion import PedidoReposicion

    pagina = abrir("Bodeguero", RUTA)
    _ver_catalogo(pagina)
    _tres_lineas(pagina)

    def guardar_con_falla(self, sesion):
        sesion.rollback()
        raise RuntimeError("base de datos no disponible")

    monkeypatch.setattr(PedidoReposicion, "guardar", guardar_con_falla)
    pagina.click("#onConfirmarEmitirPedidoClick")
    expect(pagina.locator("#mensajes")).to_contain_text("Error al guardar el pedido. Intente nuevamente")
    expect(pagina.locator("#tablaLineasPedido tbody tr[data-codigo]")).to_have_count(3)  # no se pierde nada
    expect(pagina.locator("#txtCantidadSolicitada")).to_have_value("1")
    capturar(pagina, NOMBRE.format("7 EX 7.1 error al guardar"))


def test_aba_clics_rapidos_no_cambian_el_articulo(abrir):
    """Si el usuario elige el artículo siguiente antes de que llegue la respuesta de «Agregar», la respuesta
    no debe pisar su elección (con la red lenta de Railway pasaba: la línea se sumaba al artículo anterior)."""
    pagina = abrir("Bodeguero", RUTA)
    _ver_catalogo(pagina)
    for codigo, cantidad in (("FRN-001", "4"), ("SUS-001", "2"), ("FRN-001", "2")):
        pagina.select_option("#cmbArticuloCatalogo", codigo)
        pagina.fill("#txtCantidadSolicitada", cantidad)
        pagina.click("#onAgregarArticuloClick")  # sin esperar la respuesta anterior
    filas = pagina.locator("#tablaLineasPedido tbody tr[data-codigo]")
    expect(filas).to_have_count(2)
    expect(pagina.locator("#tablaLineasPedido tr[data-codigo='FRN-001'] td").nth(2)).to_have_text("6")
    expect(pagina.locator("#tablaLineasPedido tr[data-codigo='SUS-001'] td").nth(2)).to_have_text("2")
