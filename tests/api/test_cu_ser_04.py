"""CU-SER-04 Registrar orden de trabajo. Demo: ABC-1234 y PBA-5678 sin OT activa; GBC-9012 con OT-2026-003."""
from sqlalchemy import update

from geartrace.nucleo_comun import configuracion
from geartrace.ser.Modelo.Mecanico import Mecanico
from geartrace.ser.Modelo.OrdenDeTrabajo import OrdenDeTrabajo

BUSCAR, CONFIRMAR = "/ser/ordenes/buscar-placa", "/ser/ordenes"


def _orden(**cambios):
    datos = {"txtPlacaVehiculo": "abc-1234", "txtKilometraje": 90000,
             "txtMotivoIngreso": "Cambio de banda de distribución", "cmbMecanicoDisponible": 2}
    datos.update(cambios)
    return datos


def test_cu_ser_04_basico_buscar_placa_muestra_vehiculo_y_mecanicos(cliente, como):
    r = cliente.post(BUSCAR, json={"txtPlacaVehiculo": "abc-1234"}, headers=como("Gerente"))
    cuerpo = r.json()
    assert cuerpo["vista"] == "mostrarDatosVehiculoYMecanicos"
    assert cuerpo["vehiculo"]["placa"] == "ABC-1234" and cuerpo["ultimoKilometraje"] == 84500
    assert {m["idMecanico"] for m in cuerpo["mecanicos"]} == {1, 2}  # el 3 no está disponible


def test_cu_ser_04_basico_confirmar_crea_ot_en_diagnostico(cliente, como, sesion_bd):
    r = cliente.post(CONFIRMAR, json=_orden(), headers=como("Gerente"))
    cuerpo = r.json()
    anio = configuracion.ahora().year
    esperado = "OT-2026-004" if anio == 2026 else f"OT-{anio}-001"
    assert cuerpo["vista"] == "mostrarFichaOrdenCreada" and cuerpo["codigoOrden"] == esperado
    assert cuerpo["estado"] == "En Diagnóstico" and cuerpo["mecanico"]["idMecanico"] == 2
    orden = sesion_bd.get(OrdenDeTrabajo, esperado)
    assert orden.placa == "ABC-1234" and orden.idMecanico == 2 and orden.idGerente is not None
    # Correlativo: la siguiente OT del año toma el número siguiente
    r2 = cliente.post(CONFIRMAR, json=_orden(txtPlacaVehiculo="PBA-5678", txtKilometraje=40000),
                      headers=como("Gerente"))
    assert r2.json()["codigoOrden"] == esperado[:-3] + f"{int(esperado[-3:]) + 1:03d}"


def test_cu_ser_04_alt_2_1_vehiculo_no_registrado(cliente, como):
    r = cliente.post(BUSCAR, json={"txtPlacaVehiculo": "XYZ-0000"}, headers=como("Gerente"))
    cuerpo = r.json()
    assert cuerpo["vista"] == "mostrarAlertaOrden" and "no está registrado" in cuerpo["texto"]
    assert cuerpo["permiteRegistrarVehiculo"] is True


def test_cu_ser_04_ex_3_1_orden_activa(cliente, como):
    r = cliente.post(BUSCAR, json={"txtPlacaVehiculo": "GBC-9012"}, headers=como("Gerente"))
    assert r.json()["vista"] == "mostrarAlertaOrden"
    assert r.json()["texto"] == "El vehículo ya tiene la orden OT-2026-003 activa."
    r = cliente.post(CONFIRMAR, json=_orden(txtPlacaVehiculo="GBC-9012", txtKilometraje=130000),
                     headers=como("Gerente"))
    assert r.json()["texto"] == "El vehículo ya tiene la orden OT-2026-003 activa."


def test_cu_ser_04_ex_4_1_sin_mecanicos(cliente, como, sesion_bd):
    sesion_bd.execute(update(Mecanico).values(disponible=False))
    sesion_bd.commit()
    r = cliente.post(BUSCAR, json={"txtPlacaVehiculo": "ABC-1234"}, headers=como("Gerente"))
    assert r.json() == {"vista": "mostrarAlertaOrden", "texto": "No existen mecánicos disponibles por el momento."}


def test_cu_ser_04_alt_7_1_datos_incompletos(cliente, como, sesion_bd):
    r = cliente.post(CONFIRMAR, json=_orden(txtKilometraje=None, txtMotivoIngreso=" ", cmbMecanicoDisponible=None),
                     headers=como("Gerente"))
    cuerpo = r.json()
    assert cuerpo["vista"] == "mostrarAlertaOrden"
    assert cuerpo["camposFaltantes"] == ["txtKilometraje", "txtMotivoIngreso", "cmbMecanicoDisponible"]
    assert sesion_bd.query(OrdenDeTrabajo).count() == 3  # no se creó nada


def test_cu_ser_04_alt_7_1_mecanico_no_disponible(cliente, como):
    r = cliente.post(CONFIRMAR, json=_orden(cmbMecanicoDisponible=3), headers=como("Gerente"))
    assert r.json()["vista"] == "mostrarAlertaOrden" and "no está disponible" in r.json()["texto"]


def test_cu_ser_04_alt_7_2_kilometraje_menor_pide_confirmar_y_luego_continua(cliente, como):
    cabeceras = como("Gerente")
    r = cliente.post(CONFIRMAR, json=_orden(txtKilometraje=80000), headers=cabeceras)
    cuerpo = r.json()
    assert cuerpo["vista"] == "mostrarAlertaOrden" and cuerpo["requiereConfirmacion"] is True
    assert cuerpo["ultimoKilometraje"] == 84500
    # Segunda confirmación con el mismo kilometraje: continúa
    r = cliente.post(CONFIRMAR, json=_orden(txtKilometraje=80000, confirmarKilometraje=True), headers=cabeceras)
    assert r.json()["vista"] == "mostrarFichaOrdenCreada" and r.json()["kilometraje"] == 80000


def test_cu_ser_04_solo_gerente(cliente, como):
    for rol in ("Mecánico", "Bodeguero", "Contador", "Cliente", "Proveedor"):
        r = cliente.post(BUSCAR, json={"txtPlacaVehiculo": "ABC-1234"}, headers=como(rol))
        assert r.status_code == 403, rol
