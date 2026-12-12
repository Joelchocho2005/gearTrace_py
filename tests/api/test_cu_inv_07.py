"""CU-INV-07 Localizar artículo (web) y CU-EXT-01 (voz). Doble de la tira LED: conftest.DobleTiraLed."""
import time

from sqlalchemy import select

from geartrace.seg.Modelo.RegistroAuditoria import RegistroAuditoria

RUTA = "/inv/articulos/localizar"


def _auditoria(sesion_bd):
    return [r.accion for r in sesion_bd.scalars(select(RegistroAuditoria))]


def test_cu_inv_07_basico_ubicacion_exacta_y_led(cliente, como, tira, sesion_bd):
    r = cliente.post(RUTA, json={"txtTerminoBusqueda": "flt-001"}, headers=como("Mecánico"))
    cuerpo = r.json()
    assert r.status_code == 200 and cuerpo["vista"] == "mostrarUbicacionExacta"
    assert cuerpo["articulo"]["codigo"] == "FLT-001"
    assert cuerpo["lblUbicacionCaja"] == "estante A, caja CAJA-A" and cuerpo["lblStockDisponible"] == 25
    assert cuerpo["ledEncendido"] is True and cuerpo["avisos"] == []
    assert tira.llamadas == [(0, "#00FF00")]
    assert any(a.startswith("Localizar artículo FLT-001") for a in _auditoria(sesion_bd))


def test_cu_inv_07_basico_por_nombre_parcial(cliente, como):
    r = cliente.post(RUTA, json={"txtTerminoBusqueda": "amortiguador"}, headers=como("Bodeguero"))
    assert r.json()["articulo"]["codigo"] == "SUS-001" and r.json()["codigoCaja"] == "CAJA-D"


def test_cu_inv_07_ex_2_1_termino_vacio(cliente, como, tira):
    r = cliente.post(RUTA, json={"txtTerminoBusqueda": "   "}, headers=como("Mecánico"))
    assert r.json()["vista"] == "mostrarMensaje" and "Ingrese" in r.json()["texto"]
    assert tira.llamadas == []


def test_cu_inv_07_ex_3_1_no_encontrado(cliente, como, tira, sesion_bd):
    r = cliente.post(RUTA, json={"txtTerminoBusqueda": "turbo"}, headers=como("Mecánico"))
    assert r.json() == {"vista": "mostrarMensaje", "texto": "El artículo «turbo» no existe o no está registrado."}
    assert tira.llamadas == []  # sin LED
    assert "Búsqueda fallida: «turbo»" in _auditoria(sesion_bd)


def test_cu_inv_07_alt_3_2_stock_bajo(cliente, como, tira):
    r = cliente.post(RUTA, json={"txtTerminoBusqueda": "FRN-001"}, headers=como("Mecánico"))
    cuerpo = r.json()
    assert cuerpo["vista"] == "mostrarUbicacionExacta" and cuerpo["stockBajo"] is True
    assert any("Inventario crítico" in a for a in cuerpo["avisos"])
    assert cuerpo["ledEncendido"] is True and tira.llamadas == [(1, "#00FF00")]  # sigue al paso 4


def test_cu_inv_07_ex_4_1_led_con_error(cliente, como, tira):
    tira.modo = "error"
    r = cliente.post(RUTA, json={"txtTerminoBusqueda": "FLT-001"}, headers=como("Mecánico"))
    cuerpo = r.json()
    assert cuerpo["vista"] == "mostrarUbicacionExacta" and cuerpo["codigoCaja"] == "CAJA-A"
    assert cuerpo["ledEncendido"] is False and any("LED no respondió" in a for a in cuerpo["avisos"])


def test_cu_inv_07_ex_4_1_led_sin_respuesta_a_tiempo(cliente, como, tira):
    tira.modo = "lento"
    cabeceras = como("Mecánico")
    inicio = time.perf_counter()
    r = cliente.post(RUTA, json={"txtTerminoBusqueda": "FLT-001"}, headers=cabeceras)
    assert time.perf_counter() - inicio < 1.0  # no espera a la tira: corta en LED_TIEMPO_ESPERA_SEG
    assert r.json()["vista"] == "mostrarUbicacionExacta" and r.json()["ledEncendido"] is False


def test_cu_inv_07_ex_4_1_servicio_led_apagado_rnf_dis_01(cliente, como, monkeypatch, puerto_cerrado):
    """OutBoundTiraLed real contra un servicio LED apagado: aviso y ubicación en ≤ 2 s (RNF-DIS-01)."""
    from geartrace.inv.rutas import crear_tira_led
    from geartrace.inv.Vista.OutBoundTiraLed import OutBoundTiraLed
    from main import app

    monkeypatch.setenv("LED_URL", f"http://127.0.0.1:{puerto_cerrado}")
    monkeypatch.setenv("LED_TIEMPO_ESPERA_SEG", "2")
    app.dependency_overrides[crear_tira_led] = OutBoundTiraLed
    cabeceras = como("Mecánico")
    inicio = time.perf_counter()
    r = cliente.post(RUTA, json={"txtTerminoBusqueda": "FLT-001"}, headers=cabeceras)
    assert time.perf_counter() - inicio <= 2.0
    assert r.json()["vista"] == "mostrarUbicacionExacta" and r.json()["ledEncendido"] is False
    assert "El indicador LED no respondió" in " ".join(r.json()["avisos"])


def test_cu_inv_07_roles_sin_permiso(cliente, como):
    for rol in ("Contador", "Cliente", "Proveedor"):
        r = cliente.post(RUTA, json={"txtTerminoBusqueda": "FLT-001"}, headers=como(rol))
        assert r.status_code == 403 and r.json()["vista"] == "mostrarMensaje", rol


# ------------------------------------------------------------ por voz (CU-EXT-01)
def _controlador_voz(tira):
    from geartrace.inv.rutas import crear_controlador_localizar_articulo

    return crear_controlador_localizar_articulo(tiraLed=tira)


def test_cu_ext_01_basico_confirma_por_voz(cliente, tira, sesion_bd):
    respuesta = _controlador_voz(tira).procesarComandoVoz("bujía de iridio", sesion_bd)
    assert "estante C, caja CAJA-C" in respuesta["mensajeConfirmacion"]
    assert respuesta["ubicacionEncontrada"] == "estante C, caja CAJA-C" and tira.llamadas == [(2, "#00FF00")]


def test_cu_ext_01_ex_2_1_comando_no_reconocido(cliente, tira, sesion_bd):
    respuesta = _controlador_voz(tira).procesarComandoVoz("", sesion_bd)
    assert "Repítelo" in respuesta["mensajeConfirmacion"] and tira.llamadas == []


def test_cu_ext_01_ex_5_1_repuesto_inexistente(cliente, tira, sesion_bd):
    respuesta = _controlador_voz(tira).procesarComandoVoz("turbo", sesion_bd)
    assert "no existe" in respuesta["mensajeConfirmacion"] and tira.llamadas == []
    assert "Búsqueda fallida: «turbo»" in _auditoria(sesion_bd)


def test_cu_ext_01_ex_5_2_led_no_disponible_y_stock_bajo(cliente, tira, sesion_bd):
    tira.modo = "error"
    respuesta = _controlador_voz(tira).procesarComandoVoz("BUJ-002", sesion_bd)
    assert "estante C" in respuesta["mensajeConfirmacion"]
    assert "LED no respondió" in respuesta["mensajeConfirmacion"]
    assert respuesta["advertenciaStock"] is not None
