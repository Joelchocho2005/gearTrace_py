"""CU-SER-04 · VistaRegistrarOrdenTrabajo: los 8 estados de docs/pantallas.md (rol Gerente, 1280×800).

Demo: ABC-1234 (último servicio 84 500 km) y PBA-5678 sin OT activa; GBC-9012 con OT-2026-003 activa.
El orden importa: el estado 8 termina creando la OT de ABC-1234 (segunda pulsación de ALT 7.2).
"""
from playwright.sync_api import expect
from sqlalchemy import update

from tests.gui.conftest import capturar

RUTA = "/ser/registrar-orden-trabajo"
NOMBRE = "VistaRegistrarOrdenTrabajo · {}"


def _buscar(pagina, placa: str) -> None:
    pagina.fill("#txtPlacaVehiculo", placa)
    pagina.click("#onBuscarPlacaClick")


def test_ser_1_estado_inicial(abrir):
    pagina = abrir("Gerente", RUTA)
    for campo in ("#txtKilometraje", "#cmbMecanicoDisponible", "#txtMotivoIngreso", "#onConfirmarOrdenClick"):
        expect(pagina.locator(campo)).to_be_disabled()
    capturar(pagina, NOMBRE.format("1 estado inicial"))


def test_ser_2_vehiculo_y_mecanicos(abrir):
    pagina = abrir("Gerente", RUTA)
    _buscar(pagina, "abc-1234")
    expect(pagina.locator("#datosVehiculo")).to_contain_text("Marca: Chevrolet")
    expect(pagina.locator("#datosVehiculo")).to_contain_text("Último kilometraje: 84 500 km")
    expect(pagina.locator("#cmbMecanicoDisponible option")).to_have_count(3)  # «Seleccione» + 2 disponibles
    expect(pagina.locator("#onConfirmarOrdenClick")).to_be_enabled()
    capturar(pagina, NOMBRE.format("2 vehículo y mecánicos"))


def test_ser_3_orden_creada(abrir):
    pagina = abrir("Gerente", RUTA)
    _buscar(pagina, "PBA-5678")
    expect(pagina.locator("#txtKilometraje")).to_be_enabled()
    pagina.fill("#txtKilometraje", "40 000")
    pagina.select_option("#cmbMecanicoDisponible", "1")
    pagina.fill("#txtMotivoIngreso", "Cambio de aceite y revisión de frenos")
    pagina.click("#onConfirmarOrdenClick")
    expect(pagina.locator("#panelOrden")).to_contain_text("Estado: En Diagnóstico")
    expect(pagina.locator("#panelOrden")).to_contain_text("Kilometraje: 40 000 km")
    expect(pagina.locator("#mensajes")).to_contain_text("registrada en estado «En Diagnóstico»")
    capturar(pagina, NOMBRE.format("3 orden creada"))


def test_ser_4_alt_2_1_vehiculo_no_registrado(abrir):
    pagina = abrir("Gerente", RUTA)
    _buscar(pagina, "GYE-0457")
    expect(pagina.locator("#mensajes")).to_contain_text("GYE-0457 no está registrado")
    expect(pagina.locator("#onConfirmarOrdenClick")).to_be_disabled()
    capturar(pagina, NOMBRE.format("4 ALT 2.1 vehículo no registrado"))
    expect(pagina.locator("#mensajes")).to_contain_text("Regístrelo para poder crear la orden de trabajo")


def test_ser_5_ex_3_1_orden_activa(abrir):
    pagina = abrir("Gerente", RUTA)
    _buscar(pagina, "GBC-9012")
    expect(pagina.locator("#mensajes")).to_contain_text("El vehículo ya tiene la orden OT-2026-003 activa.")
    expect(pagina.locator("#onConfirmarOrdenClick")).to_be_disabled()
    capturar(pagina, NOMBRE.format("5 EX 3.1 orden activa"))


def test_ser_6_ex_4_1_sin_mecanicos(abrir, entorno_gui):
    from geartrace.ser.Modelo.Mecanico import Mecanico

    with entorno_gui.sesion_bd() as s:
        antes = {m.idMecanico: m.disponible for m in s.query(Mecanico)}
        s.execute(update(Mecanico).values(disponible=False))
        s.commit()
    try:
        pagina = abrir("Gerente", RUTA)
        _buscar(pagina, "ABC-1234")
        expect(pagina.locator("#mensajes")).to_contain_text("No existen mecánicos disponibles por el momento.")
        expect(pagina.locator("#onConfirmarOrdenClick")).to_be_disabled()
        capturar(pagina, NOMBRE.format("6 EX 4.1 sin mecánicos"))
    finally:
        with entorno_gui.sesion_bd() as s:
            for id_mecanico, disponible in antes.items():
                s.execute(update(Mecanico).where(Mecanico.idMecanico == id_mecanico).values(disponible=disponible))
            s.commit()


def test_ser_7_alt_7_1_datos_incompletos(abrir):
    pagina = abrir("Gerente", RUTA)
    _buscar(pagina, "ABC-1234")
    pagina.fill("#txtKilometraje", "84 500")
    pagina.click("#onConfirmarOrdenClick")
    expect(pagina.locator("#mensajes")).to_contain_text("Complete el kilometraje, el motivo de ingreso y el mecánico")
    expect(pagina.locator("#txtKilometraje")).to_have_value("84 500")  # los datos se conservan
    capturar(pagina, NOMBRE.format("7 ALT 7.1 datos incompletos"))


def test_ser_8_alt_7_2_kilometraje_menor_y_segunda_pulsacion(abrir):
    pagina = abrir("Gerente", RUTA)
    _buscar(pagina, "ABC-1234")
    pagina.fill("#txtKilometraje", "78 000")
    pagina.select_option("#cmbMecanicoDisponible", "2")
    pagina.fill("#txtMotivoIngreso", "Ruido en la suspensión delantera y revisión de frenos")
    pagina.click("#onConfirmarOrdenClick")
    expect(pagina.locator("#mensajes")).to_contain_text("es menor al del último servicio")
    expect(pagina.locator("#confirmarKilometraje")).to_have_value("true")
    capturar(pagina, NOMBRE.format("8 ALT 7.2 kilometraje menor"))
    pagina.click("#onConfirmarOrdenClick")  # la segunda pulsación confirma
    expect(pagina.locator("#panelOrden")).to_contain_text("Kilometraje: 78 000 km")
