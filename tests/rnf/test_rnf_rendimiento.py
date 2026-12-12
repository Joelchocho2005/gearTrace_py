"""RNF-PER-01, RNF-DIS-01, RNF-COM-01 y prueba de humo de RNF-PER-04 (fase 6).

La API corre con TestClient sobre SQLite en memoria con los datos de demostración; el LED es el servicio
geartrace_led.py simulado de verdad (HTTP en 127.0.0.1), no un doble, salvo donde se indica.
"""
from __future__ import annotations

import asyncio
from concurrent.futures import ThreadPoolExecutor
import socket
import statistics
import sys
import time
from pathlib import Path

import pytest

from geartrace.inv.Vista.OutBoundTiraLed import OutBoundTiraLed
from tests.led.conftest import filas

LOCALIZAR = "/inv/articulos/localizar"
TERMINOS = ["FLT-001", "filtro", "BUJ-001", "amortiguador", "LUB-002"]


def _ms(segundos: float) -> str:
    return f"{segundos * 1000:.0f} ms"


def _p95(valores):
    return statistics.quantiles(valores, n=20)[-1]


@pytest.fixture
def tira_real(cliente, monkeypatch):
    """Usa la OutBoundTiraLed real (httpx) en lugar del doble; LED_URL lo fija cada prueba."""
    from geartrace.inv.rutas import crear_tira_led
    from main import app

    monkeypatch.setenv("LED_TIEMPO_ESPERA_SEG", "2")
    app.dependency_overrides[crear_tira_led] = OutBoundTiraLed
    return cliente


def test_rnf_per_01_50_localizaciones(tira_real, como, servidor_http, bd_led, monkeypatch, registrar_rnf):
    import geartrace_led

    monkeypatch.setenv("LED_URL", servidor_http(geartrace_led.app))
    cabeceras = como("Mecánico")
    tiempos = []
    for i in range(50):
        inicio = time.perf_counter()
        cuerpo = tira_real.post(LOCALIZAR, json={"txtTerminoBusqueda": TERMINOS[i % 5]}, headers=cabeceras).json()
        tiempos.append(time.perf_counter() - inicio)
        assert cuerpo["ledEncendido"] is True, cuerpo
    confirmados = filas(bd_led, "SELECT COUNT(*) AS n FROM comando_led WHERE accion = 'encender' AND confirmado = 1")
    p95, a_tiempo = _p95(tiempos), sum(t <= 2.0 for t in tiempos)
    registrar_rnf(
        "RNF-PER-01", titulo="Luz encendida en ≤ 2 s", criterio="Luz encendida en ≤ 2 s en 95 de cada 100 solicitudes",
        metodo="50 localizaciones seguidas como Mecánico (5 términos distintos) contra la API con el servicio LED "
               "simulado por HTTP; se cuenta desde que se envía la búsqueda hasta que llega la respuesta con el LED "
               "confirmado, y se revisa la bitácora `comando_led` de `led_local.db`.",
        resultado=f"p95 {_ms(p95)} (mediana {_ms(statistics.median(tiempos))}, máximo {_ms(max(tiempos))}); "
                  f"{a_tiempo} de 50 en ≤ 2 s; {confirmados[0]['n']} encendidos confirmados en led_local.db",
        cumple=p95 <= 2.0 and a_tiempo >= 48 and confirmados[0]["n"] == 50)
    assert p95 <= 2.0 and confirmados[0]["n"] == 50


def test_rnf_dis_01_60_busquedas_con_el_led_fallando(tira_real, como, puerto_cerrado, monkeypatch, registrar_rnf):
    cabeceras = como("Mecánico")
    tabla = []

    def serie(escenario: str, url: str) -> None:
        monkeypatch.setenv("LED_URL", url)
        tiempos, completas, con_aviso = [], 0, 0
        for i in range(30):
            inicio = time.perf_counter()
            cuerpo = tira_real.post(LOCALIZAR, json={"txtTerminoBusqueda": TERMINOS[i % 5]}, headers=cabeceras).json()
            tiempos.append(time.perf_counter() - inicio)
            completas += cuerpo.get("vista") == "mostrarUbicacionExacta" and bool(cuerpo.get("lblUbicacionCaja"))
            con_aviso += "El indicador LED no respondió" in " ".join(cuerpo.get("avisos", []))
        tabla.append({"Escenario": escenario, "Búsquedas": 30, "Completas con ubicación": completas,
                      "Con aviso EX 4.1": con_aviso, "Mediana": _ms(statistics.median(tiempos)),
                      "Máximo": _ms(max(tiempos)), "≤ 2 s": sum(t <= 2.0 for t in tiempos)})

    serie("Servicio LED apagado (conexión rechazada)", f"http://127.0.0.1:{puerto_cerrado}")
    with socket.socket() as colgado:  # acepta la conexión y nunca responde (Raspberry o túnel colgados)
        colgado.bind(("127.0.0.1", 0))
        colgado.listen(64)
        serie("Servicio LED colgado (sin respuesta)", f"http://127.0.0.1:{colgado.getsockname()[1]}")

    total = sum(f["Completas con ubicación"] for f in tabla)
    avisos = sum(f["Con aviso EX 4.1"] for f in tabla)
    a_tiempo = sum(f["≤ 2 s"] for f in tabla)
    registrar_rnf(
        "RNF-DIS-01", titulo="Búsquedas completas aunque las luces fallen",
        criterio="100 % de búsquedas completadas aunque las luces fallen, con aviso en ≤ 2 s",
        metodo="30 localizaciones con el servicio LED apagado y 30 con un servicio que acepta la conexión y nunca "
               "responde, usando la OutBoundTiraLed real (tope `LED_TIEMPO_ESPERA_SEG` = 2 s).",
        resultado=f"{total} de 60 completas ({total / 60:.0%}), {avisos} con aviso, {a_tiempo} de 60 en ≤ 2 s",
        cumple=total == 60 and avisos == 60 and a_tiempo == 60, tabla=tabla)
    assert total == 60 and avisos == 60 and a_tiempo == 60


def test_rnf_com_01_pdf_en_3_s(cliente, como, registrar_rnf):
    bodeguero, contador = como("Bodeguero"), como("Contador")
    tabla = []

    def medir(documento: str, url: str, cabeceras) -> list[float]:
        tiempos = []
        for _ in range(5):
            inicio = time.perf_counter()
            r = cliente.get(url, headers=cabeceras)
            tiempos.append(time.perf_counter() - inicio)
            assert r.status_code == 200 and r.content.startswith(b"%PDF") and r.headers["content-type"] == "application/pdf"
        tabla.append({"Documento": documento, "Descargas": 5, "Mediana": _ms(statistics.median(tiempos)),
                      "Máximo": _ms(max(tiempos)), "Tamaño": f"{len(r.content) // 1024} KB"})
        return tiempos

    codigo = cliente.post("/aba/pedidos", json={"cmbProveedorDestinatario": "0190067890001"}, headers=bodeguero).json()["codigoPedido"]
    for articulo, cantidad in (("FRN-001", 4), ("SUS-001", 2), ("FRN-002", 1)):
        cliente.post(f"/aba/pedidos/{codigo}/lineas", json={"cmbArticuloCatalogo": articulo, "txtCantidadSolicitada": cantidad},
                     headers=bodeguero)
    pedido = cliente.post(f"/aba/pedidos/{codigo}/emitir", headers=bodeguero).json()
    factura = cliente.post("/fin/comprobantes", json={"txtCodigoOrdenSeleccionada": "OT-2026-001"}, headers=contador).json()
    tiempos = medir("Pedido de reposición (CU-ABA-05)", pedido["urlPdf"], bodeguero)
    tiempos += medir("Factura interna (CU-FIN-01)", factura["urlPdf"], contador)
    registrar_rnf(
        "RNF-COM-01", titulo="PDF en ≤ 3 s, legible sin instalar nada",
        criterio="PDF del pedido en ≤ 3 s, legible sin instalar nada",
        metodo="5 descargas del PDF de un pedido emitido con 3 líneas y 5 del PDF de una factura interna, "
               "generados con WeasyPrint dentro de la API; se verifica la cabecera `application/pdf` y la firma `%PDF`.",
        resultado=f"máximo {_ms(max(tiempos))} (mediana {_ms(statistics.median(tiempos))})",
        cumple=max(tiempos) <= 3.0, tabla=tabla)
    assert max(tiempos) <= 3.0


def test_rnf_per_04_humo_20_usuarios(tmp_path_factory, monkeypatch):
    """20 usuarios durante 15 s contra la API servida por uvicorn sobre SQLite (prueba de humo).
    La corrida de 1 minuto contra PostgreSQL la hace herramientas/pruebas.sh."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "herramientas"))
    import carga_rnf_per_04 as carga
    sys.path.pop(0)
    from tests.gui.conftest import _arrancar
    from sqlalchemy.orm import Session

    import datos_demo
    from geartrace.inv.rutas import crear_tira_led
    from geartrace.nucleo_comun import configuracion
    from geartrace.nucleo_comun.base_datos import crear_motor, obtenerSesion
    from geartrace.nucleo_comun.registro_modelos import metadata
    from main import app
    from tests.api.conftest import DobleTiraLed

    monkeypatch.setenv("JWT_SECRETO", "secreto-solo-para-pruebas-0123456789abcdef")
    monkeypatch.setenv("PLANIFICADOR_ACTIVO", "0")
    archivo = tmp_path_factory.mktemp("carga") / "carga.db"
    motor = crear_motor(f"sqlite:///{archivo}", connect_args={"check_same_thread": False, "timeout": 30},
                        execution_options={"schema_translate_map": {e: None for e in configuracion.ESQUEMAS}})
    metadata.create_all(motor)
    with Session(motor) as s:
        datos_demo.cargar(s)

    def sesion_de_prueba():
        with Session(motor, expire_on_commit=False) as s:
            yield s

    tira = DobleTiraLed()
    app.dependency_overrides[obtenerSesion] = sesion_de_prueba
    app.dependency_overrides[crear_tira_led] = lambda: tira
    url, servidor, hilo = _arrancar(app)
    try:
        # En su propio hilo: Playwright (pruebas GUI) deja un bucle de asyncio abierto en el hilo principal
        with ThreadPoolExecutor(max_workers=1) as hilo_carga:
            resultado = hilo_carga.submit(asyncio.run, carga.correr(url, 20, 15)).result()
    finally:
        servidor.should_exit = True
        hilo.join(timeout=5)
        app.dependency_overrides.clear()
        motor.dispose()
    carga.guardar(resultado, carga.SALIDA.with_name("RNF-PER-04-humo.json"))
    errores = {t: v["errores"] for t, v in resultado["tipos"].items()}
    assert not any(errores.values()), errores
    assert all(v["peticiones"] > 0 for v in resultado["tipos"].values())
