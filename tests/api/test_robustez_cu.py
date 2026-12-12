"""Ramas de error de los 4 CU que no son flujos de la ERS pero deben responder con un aviso
y sin dejar datos a medias (fase 6)."""
from sqlalchemy import delete, func, select, update

from geartrace.fin.Modelo.Comprobante import Comprobante
from geartrace.inv.Modelo.Articulo import Articulo
from geartrace.inv.Modelo.IndicadorLED import IndicadorLED
from geartrace.ser.Modelo.OrdenDeTrabajo import OrdenDeTrabajo

LOCALIZAR = "/inv/articulos/localizar"


def _localizar(cliente, como):
    return cliente.post(LOCALIZAR, json={"txtTerminoBusqueda": "filtro de aceite"}, headers=como("Mecánico")).json()


def test_cu_inv_07_articulo_sin_caja_avisa_sin_led(cliente, como, tira, sesion_bd):
    sesion_bd.execute(update(Articulo).where(Articulo.codigo == "FLT-001").values(codigoCaja=None))
    sesion_bd.commit()
    cuerpo = _localizar(cliente, como)
    assert cuerpo["vista"] == "mostrarUbicacionExacta" and cuerpo["ledEncendido"] is False
    assert "no tiene una caja asignada" in " ".join(cuerpo["avisos"]) and tira.llamadas == []


def test_cu_inv_07_caja_sin_indicador_avisa_sin_led(cliente, como, tira, sesion_bd):
    sesion_bd.execute(delete(IndicadorLED).where(IndicadorLED.codigoCaja == "CAJA-A"))
    sesion_bd.commit()
    cuerpo = _localizar(cliente, como)
    assert "no tiene un indicador LED" in " ".join(cuerpo["avisos"]) and tira.llamadas == []


def test_cu_ser_04_error_de_bd_no_deja_la_orden(cliente, como, sesion_bd, monkeypatch):
    from geartrace.ser.Controlador.ControladorAsignarMecanico import ControladorAsignarMecanico

    def falla(self, codigoOrden, sesion):
        raise RuntimeError("base de datos no disponible")

    monkeypatch.setattr(ControladorAsignarMecanico, "asignarMecanicoDisponible", falla)
    antes = sesion_bd.scalar(select(func.count()).select_from(OrdenDeTrabajo))
    r = cliente.post("/ser/ordenes", json={"txtPlacaVehiculo": "PBA-5678", "txtKilometraje": 40000,
                                           "txtMotivoIngreso": "Revisión", "cmbMecanicoDisponible": 2},
                     headers=como("Gerente"))
    assert r.json() == {"vista": "mostrarAlertaOrden",
                        "texto": "Error al registrar la orden de trabajo. Intente nuevamente."}
    sesion_bd.expire_all()
    assert sesion_bd.scalar(select(func.count()).select_from(OrdenDeTrabajo)) == antes


def test_cu_fin_01_error_de_bd_no_emite(cliente, como, sesion_bd, monkeypatch):
    def falla(self, sesion):
        sesion.rollback()
        raise RuntimeError("base de datos no disponible")

    monkeypatch.setattr(Comprobante, "guardar", falla)
    r = cliente.post("/fin/comprobantes", json={"txtCodigoOrdenSeleccionada": "OT-2026-001"}, headers=como("Contador"))
    assert r.json()["texto"] == "Error al emitir el comprobante. Intente nuevamente."
    assert sesion_bd.scalar(select(func.count()).select_from(Comprobante)) == 0


def test_cu_fin_01_orden_ya_facturada(cliente, como):
    cabeceras = como("Contador")
    cliente.post("/fin/comprobantes", json={"txtCodigoOrdenSeleccionada": "OT-2026-001"}, headers=cabeceras)
    r = cliente.post("/fin/comprobantes", json={"txtCodigoOrdenSeleccionada": "OT-2026-001"}, headers=cabeceras)
    assert r.json()["vista"] == "mostrarAlertaFacturacion" and "ya tiene un comprobante" in r.json()["texto"]
