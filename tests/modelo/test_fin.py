"""Operaciones del Modelo de FIN usadas por CU-FIN-01."""
from decimal import Decimal

from geartrace.fin.Modelo.Cargo import Cargo
from geartrace.fin.Modelo.Comprobante import Comprobante
from geartrace.ser.Modelo.OrdenDeTrabajo import OrdenDeTrabajo


def _comprobante(numero, orden, estado="Pendiente de Cobro"):
    return Comprobante(numeroComprobante=numero, codigoOrden=orden, estado=estado)


def test_consolidarCargos_calcula_total_sin_duplicar():
    comprobante = _comprobante("FAC-2026-001", "OT-2026-001")
    servicio = Cargo(tipo="Servicio", concepto="Mano de obra", monto=Decimal("56.25"), codigoOrden="OT-2026-001")
    repuesto = Cargo(tipo="Repuesto", concepto="Repuestos", monto=Decimal("78.50"), codigoOrden="OT-2026-001")
    assert comprobante.consolidarCargos([servicio, repuesto]) == Decimal("134.75")
    assert comprobante.consolidarCargos([servicio]) == Decimal("134.75")
    assert len(comprobante.cargos) == 2


def test_guardar_y_obtenerOrdenesFacturadas(sesion_demo):
    assert Comprobante.obtenerOrdenesFacturadas(sesion_demo) == set()
    comprobante = _comprobante("FAC-2026-001", "OT-2026-001")
    comprobante.consolidarCargos([Cargo(tipo="Servicio", monto=Decimal("10"), codigoOrden="OT-2026-001")])
    comprobante.guardar(sesion_demo)
    _comprobante("FAC-2026-002", "OT-2026-002", estado="Anulado").guardar(sesion_demo)
    assert Comprobante.obtenerOrdenesFacturadas(sesion_demo) == {"OT-2026-001"}


def test_orden_navega_a_sus_cargos(sesion_demo):
    comprobante = _comprobante("FAC-2026-001", "OT-2026-001")
    comprobante.consolidarCargos([Cargo(tipo="Servicio", monto=Decimal("10"), codigoOrden="OT-2026-001")])
    comprobante.guardar(sesion_demo)
    assert [c.monto for c in sesion_demo.get(OrdenDeTrabajo, "OT-2026-001").cargos] == [Decimal("10.00")]
