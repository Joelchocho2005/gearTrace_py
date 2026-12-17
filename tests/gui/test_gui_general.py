"""Fase 4: sesión, menú por rol (REQ-IU-03) y 320 px sin scroll horizontal."""
import pytest
from playwright.sync_api import expect

from tests.gui.conftest import iniciar_sesion, sin_scroll_horizontal

PANTALLAS = {  # pantalla implementada → roles que la ven (permisos de la API)
    "/inv/localizar-articulo": {"Gerente", "Mecánico", "Bodeguero"},
    "/ser/registrar-orden-trabajo": {"Gerente"},
    "/aba/crear-pedido-reposicion": {"Gerente", "Bodeguero"},
    "/fin/emitir-factura-interna": {"Gerente", "Contador"},
    "/fin/consultar-comprobantes": {"Gerente", "Contador", "Cliente"},
}
NO_IMPLEMENTADAS = ("/inv/configurar-indicador-led", "/ser/registrar-vehiculo", "/seg/perfil-contrasena")


@pytest.mark.parametrize("rol", ["Gerente", "Mecánico", "Bodeguero", "Contador", "Cliente", "Proveedor"])
def test_cada_rol_solo_ve_lo_suyo(abrir, rol):
    pagina = abrir(rol, "/")
    expect(pagina.locator("#lblUsuarioActual")).to_be_visible()
    for ruta, roles in PANTALLAS.items():
        respuesta = pagina.goto(ruta)
        if rol in roles:
            assert respuesta.status == 200, f"{rol} debería ver {ruta}"
            expect(pagina.locator(f"#barraLateral a[href='{ruta}']")).to_have_attribute("aria-current", "page")
        else:
            assert respuesta.status == 403, f"{rol} no debería ver {ruta}"
            expect(pagina.locator(f"#barraLateral a[href='{ruta}']")).to_have_count(0)
    # Solo esas pantallas existen: el menú no ofrece nada más y las otras direcciones no existen
    assert pagina.locator("#barraLateral .gt-nav a").count() == sum(rol in r for r in PANTALLAS.values())
    for ruta in NO_IMPLEMENTADAS:
        assert pagina.goto(ruta).status == 404


def test_proveedor_no_tiene_pantallas(abrir):
    pagina = abrir("Proveedor", "/")
    expect(pagina.locator("main")).to_contain_text("no tiene pantallas en esta versión")


def test_cliente_ve_solo_sus_comprobantes(abrir, entorno_gui):
    from decimal import Decimal

    from geartrace.fin.Modelo.Comprobante import Comprobante
    from geartrace.nucleo_comun import configuracion

    with entorno_gui.sesion_bd() as s:  # uno de María (el Usuario «cliente») y uno de otro cliente
        for numero, cedula in (("FAC-1999-901", "0102030405"), ("FAC-1999-902", "0106070809")):
            if s.get(Comprobante, numero) is None:
                s.add(Comprobante(numeroComprobante=numero, cedulaCliente=cedula, estado="Pendiente de Cobro",
                                  total=Decimal("10.00"), fechaEmision=configuracion.ahora()))
        s.commit()
    pagina = abrir("Cliente", "/")
    assert pagina.url.endswith("/fin/consultar-comprobantes")
    expect(pagina.locator("#tablaComprobantes")).to_contain_text("FAC-1999-901")
    expect(pagina.locator("#tablaComprobantes")).not_to_contain_text("FAC-1999-902")
    expect(pagina.locator("#txtFiltroClienteOEstado")).to_have_count(0)  # el Cliente no filtra por otros
    gerente = abrir("Gerente", "/fin/consultar-comprobantes")
    expect(gerente.locator("#tablaComprobantes")).to_contain_text("FAC-1999-902")
    gerente.fill("#txtFiltroClienteOEstado", "0102030405")
    gerente.click("#onConsultarComprobantesClick")
    expect(gerente.locator("#tablaComprobantes")).not_to_contain_text("FAC-1999-902")


def test_contador_entra_a_emitir_factura_en_la_web_del_taller(abrir):
    pagina = abrir("Contador", "/")
    assert pagina.url.endswith("/fin/emitir-factura-interna")
    expect(pagina.locator("#tablaOrdenesPendientes")).to_be_visible()


def test_inicio_de_sesion_con_contrasena_incorrecta(abrir):
    pagina = abrir(None, "/seg/iniciar-sesion")
    pagina.fill("#txtNombreUsuario", "gerente")
    pagina.fill("#txtContrasena", "equivocada")
    pagina.click("#onIniciarSesionClick")
    expect(pagina.locator("#lblMensajeAcceso")).to_have_text("Usuario o contraseña incorrectos.")
    assert "/seg/iniciar-sesion" in pagina.url


def test_sin_sesion_redirige_al_inicio_de_sesion(abrir):
    pagina = abrir(None, "/ser/registrar-orden-trabajo")
    expect(pagina.locator("#txtNombreUsuario")).to_be_visible()


def test_cookie_del_token_es_httponly(browser, entorno_gui):
    contexto = browser.new_context(base_url=entorno_gui.web)
    pagina = contexto.new_page()
    iniciar_sesion(pagina, "Bodeguero")
    cookies = {c["name"]: c for c in contexto.cookies()}
    assert cookies["gt_token"]["httpOnly"] and cookies["gt_usuario"]["httpOnly"]
    assert pagina.evaluate("document.cookie") == ""  # el JavaScript de la página no ve el token
    contexto.close()


def test_cerrar_sesion(browser, entorno_gui):
    contexto = browser.new_context(base_url=entorno_gui.web)
    pagina = contexto.new_page()
    iniciar_sesion(pagina, "Mecánico")
    pagina.click("#onCerrarSesionClick")
    expect(pagina.locator("h1")).to_have_text("Sesión cerrada")
    assert not [c for c in contexto.cookies() if c["name"] == "gt_token"]
    pagina.goto("/inv/localizar-articulo")
    expect(pagina.locator("#txtNombreUsuario")).to_be_visible()
    contexto.close()


@pytest.mark.parametrize("app,rol,ruta", [
    ("web", "Gerente", "/inv/localizar-articulo"),
    ("web", "Gerente", "/ser/registrar-orden-trabajo"),
    ("web", "Gerente", "/aba/crear-pedido-reposicion"),
    ("web", "Contador", "/fin/emitir-factura-interna"),
    ("web", None, "/seg/iniciar-sesion"),
])
def test_320_px_sin_scroll_horizontal(abrir, app, rol, ruta):
    pagina = abrir(rol, ruta, app=app, viewport={"width": 320, "height": 700})
    PANTALLAS_320[(app, ruta)] = False
    assert sin_scroll_horizontal(pagina), f"{ruta} tiene scroll horizontal a 320 px"
    if rol:
        expect(pagina.locator("#barraLateral")).to_be_hidden()
        pagina.click("#abrirMenu")
        expect(pagina.locator("#barraLateral")).to_be_visible()
        assert sin_scroll_horizontal(pagina)
        pagina.keyboard.press("Escape")
        expect(pagina.locator("#barraLateral")).to_be_hidden()
        expect(pagina.locator("#abrirMenu")).to_be_focused()
    PANTALLAS_320[(app, ruta)] = True


def test_320_px_estados_con_tablas(abrir):
    """Con datos: la tabla se desplaza dentro de su panel, nunca la página."""
    pagina = abrir("Gerente", "/aba/crear-pedido-reposicion", viewport={"width": 320, "height": 700})
    pagina.select_option("#cmbProveedorDestinatario", "0190067890001")
    pagina.click("#onSeleccionarProveedorClick")
    pagina.select_option("#cmbArticuloCatalogo", "SUS-002")
    pagina.fill("#txtCantidadSolicitada", "3")
    pagina.click("#onAgregarArticuloClick")
    expect(pagina.locator("#tablaLineasPedido tr[data-codigo]")).to_have_count(1)
    PANTALLAS_320[("web", "/aba/crear-pedido-reposicion con líneas")] = False
    assert sin_scroll_horizontal(pagina)
    PANTALLAS_320[("web", "/aba/crear-pedido-reposicion con líneas")] = True


PANTALLAS_320: dict[tuple[str, str], bool] = {}


@pytest.fixture(scope="module", autouse=True)
def informe_usa_01():
    """RNF-USA-01 para informes/rnf.md: deja el resultado de las pruebas a 320 px."""
    yield
    if len(PANTALLAS_320) < 6:
        return
    import json
    from pathlib import Path

    datos = Path(__file__).resolve().parents[2] / "informes" / "datos"
    datos.mkdir(parents=True, exist_ok=True)
    ok = sum(PANTALLAS_320.values())
    (datos / "RNF-USA-01.json").write_text(json.dumps({
        "rnf": "RNF-USA-01", "titulo": "Uso desde el celular sin scroll lateral",
        "criterio": "Uso desde celular sin scroll lateral (mecánico)",
        "metodo": "Playwright con Chromium a 320 × 700 px: se compara el ancho del documento con el de la ventana en "
                  "cada pantalla de los 4 CU y el inicio de sesión, con el menú cerrado y abierto, y en ABA "
                  "con una tabla con datos.",
        "resultado": f"{ok} de {len(PANTALLAS_320)} pantallas sin scroll horizontal a 320 px",
        "cumple": ok == len(PANTALLAS_320),
        "prueba": "tests/gui/test_gui_general.py::test_320_px_*",
        "tabla": [{"App": a, "Pantalla": r, "Sin scroll a 320 px": "✅" if v else "❌"} for (a, r), v in PANTALLAS_320.items()],
    }, indent=2, ensure_ascii=False), encoding="utf-8")
