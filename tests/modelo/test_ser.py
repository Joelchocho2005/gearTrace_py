"""Operaciones del Modelo de SER usadas por CU-SER-04."""
from datetime import datetime

from geartrace.ser.Modelo.Mecanico import Mecanico
from geartrace.ser.Modelo.OrdenDeTrabajo import OrdenDeTrabajo
from geartrace.ser.Modelo.Vehiculo import Vehiculo


def test_consultarPorPlaca(sesion_demo):
    assert Vehiculo.consultarPorPlaca(" abc-1234 ", sesion_demo).marca == "Chevrolet"
    assert Vehiculo.consultarPorPlaca("ZZZ-0000", sesion_demo) is None


def test_consultarOrdenActiva(sesion_demo):
    assert OrdenDeTrabajo.consultarOrdenActiva("GBC-9012", sesion_demo).codigoOrden == "OT-2026-003"
    assert OrdenDeTrabajo.consultarOrdenActiva("ABC-1234", sesion_demo) is None  # solo «Concluido»


def test_consultarOrdenActiva_todos_los_estados_activos(sesion_demo):
    orden = sesion_demo.get(OrdenDeTrabajo, "OT-2026-001")
    for estado in ("En Diagnóstico", "En Proceso", "En Espera de Repuestos"):
        orden.estado = estado
        assert OrdenDeTrabajo.consultarOrdenActiva("ABC-1234", sesion_demo) is orden


def test_consultarUltimoKilometraje(sesion_demo):
    assert OrdenDeTrabajo.consultarUltimoKilometraje("ABC-1234", sesion_demo) == 84500
    sesion_demo.add(OrdenDeTrabajo(codigoOrden="OT-2026-004", placa="ABC-1234",
                                   fechaIngreso=datetime(2026, 12, 9), kilometraje=90000))
    sesion_demo.flush()
    assert OrdenDeTrabajo.consultarUltimoKilometraje("ABC-1234", sesion_demo) == 90000
    assert OrdenDeTrabajo.consultarUltimoKilometraje("ZZZ-0000", sesion_demo) is None


def test_orden_nueva_inicia_en_diagnostico(sesion_demo):
    orden = OrdenDeTrabajo(codigoOrden="OT-2026-005", placa="PBA-5678")
    sesion_demo.add(orden)
    sesion_demo.flush()
    assert orden.estado == "En Diagnóstico"


def test_consultarDisponibles(sesion_demo):
    nombres = [m.nombre for m in Mecanico.consultarDisponibles(sesion_demo)]
    assert nombres == ["Jorge Cárdenas", "Pablo Zhunio"]


def test_vehiculo_navega_a_sus_ordenes(sesion_demo):
    assert [o.codigoOrden for o in Vehiculo.consultarPorPlaca("GBC-9012", sesion_demo).ordenesDeTrabajo] == ["OT-2026-003"]
