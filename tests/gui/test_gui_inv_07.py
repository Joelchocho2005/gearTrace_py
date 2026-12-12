"""CU-INV-07 · VistaLocalizarArticulo: los 6 estados de docs/pantallas.md (rol Mecánico, 1440×900)."""
from playwright.sync_api import expect

from tests.gui.conftest import ESCRITORIO_INV, capturar

RUTA = "/inv/localizar-articulo"
NOMBRE = "VistaLocalizarArticulo · {}"


def _localizar(pagina, termino: str) -> None:
    pagina.fill("#txtTerminoBusqueda", termino)
    pagina.click("#onLocalizarArticuloClick")


def test_inv_1_inicial(abrir):
    pagina = abrir("Mecánico", RUTA, viewport=ESCRITORIO_INV)
    expect(pagina.locator("#resultado")).to_contain_text("Todavía no ha buscado ningún artículo.")
    expect(pagina.locator("#estadoRaspberry")).to_contain_text("Raspberry conectada")
    expect(pagina.locator("#txtTerminoBusqueda")).to_have_attribute("name", "txtTerminoBusqueda")
    capturar(pagina, NOMBRE.format("1 inicial"))


def test_inv_2_ubicacion_mostrada(abrir):
    pagina = abrir("Mecánico", RUTA, viewport=ESCRITORIO_INV)
    _localizar(pagina, "filtro de aceite")
    resultado = pagina.locator("#resultado")
    expect(resultado).to_contain_text("Filtro de aceite (FLT-001)")
    expect(pagina.locator("#lblUbicacionCaja")).to_have_text("Estante A, caja CAJA-A")
    expect(pagina.locator("#lblStockDisponible")).to_have_text("25")
    expect(resultado).to_contain_text("encendida en la posición 1")
    expect(pagina.locator(".gt-led[data-encendido='true']")).to_have_count(1)
    expect(pagina.locator("#mensajes .gt-aviso")).to_have_count(0)
    capturar(pagina, NOMBRE.format("2 ubicación mostrada"))


def test_inv_3_alt_3_2_stock_bajo(abrir):
    pagina = abrir("Mecánico", RUTA, viewport=ESCRITORIO_INV)
    _localizar(pagina, "pastillas")
    expect(pagina.locator("#lblStockDisponible")).to_have_text("3")
    expect(pagina.locator("#mensajes")).to_contain_text("Inventario crítico")
    capturar(pagina, NOMBRE.format("3 ALT 3.2 stock bajo"))


def test_inv_4_ex_4_1_luz_sin_respuesta(abrir, entorno_gui):
    entorno_gui.tira.modo = "caido"
    try:
        pagina = abrir("Mecánico", RUTA, viewport=ESCRITORIO_INV)
        expect(pagina.locator("#estadoRaspberry")).to_contain_text("Raspberry sin conexión")
        _localizar(pagina, "filtro de aceite")
        expect(pagina.locator("#resultado")).to_contain_text("Luz LED: no respondió")
        expect(pagina.locator("#lblUbicacionCaja")).to_have_text("Estante A, caja CAJA-A")  # la búsqueda continúa
        expect(pagina.locator("#mensajes")).to_contain_text("El indicador LED no respondió")
        capturar(pagina, NOMBRE.format("4 EX 4.1 luz sin respuesta"))
    finally:
        entorno_gui.tira.modo = "ok"


def test_inv_5_ex_3_1_no_encontrado(abrir, entorno_gui):
    llamadas = len(entorno_gui.tira.llamadas)
    pagina = abrir("Mecánico", RUTA, viewport=ESCRITORIO_INV)
    _localizar(pagina, "Bujía iridio XZ-900")
    expect(pagina.locator("#resultado")).to_contain_text("El artículo «Bujía iridio XZ-900» no existe")
    expect(pagina.locator("#lblUbicacionCaja")).to_have_count(0)
    assert len(entorno_gui.tira.llamadas) == llamadas  # sin LED
    capturar(pagina, NOMBRE.format("5 EX 3.1 no encontrado"))


def test_inv_6_ex_2_1_consulta_vacia(abrir):
    pagina = abrir("Mecánico", RUTA, viewport=ESCRITORIO_INV)
    _localizar(pagina, "   ")
    expect(pagina.locator("#ayudaBusqueda")).to_contain_text("Ingrese el nombre o el código del artículo")
    expect(pagina.locator("#txtTerminoBusqueda")).to_have_attribute("aria-invalid", "true")
    expect(pagina.locator("#resultado")).to_be_hidden()
    capturar(pagina, NOMBRE.format("6 EX 2.1 consulta vacía"))
