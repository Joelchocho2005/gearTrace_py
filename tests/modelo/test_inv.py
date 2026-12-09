"""Operaciones del Modelo de INV usadas por CU-INV-07."""
from geartrace.inv.Modelo.Articulo import Articulo
from geartrace.inv.Modelo.Caja import Caja
from geartrace.inv.Modelo.IndicadorLED import IndicadorLED


def test_consultarCoincidencias_por_codigo_exacto_sin_mayusculas(sesion_demo):
    resultado = Articulo.consultarCoincidencias("flt-001", sesion_demo)
    assert [a.codigo for a in resultado] == ["FLT-001"]


def test_consultarCoincidencias_por_nombre_parcial(sesion_demo):
    resultado = Articulo.consultarCoincidencias("FILTRO", sesion_demo)
    assert {a.codigo for a in resultado} == {"FLT-001", "FLT-002"}


def test_consultarCoincidencias_codigo_exacto_va_primero(sesion_demo):
    sesion_demo.get(Articulo, "FLT-002").nombre = "Filtro FLT-001 compatible"
    resultado = Articulo.consultarCoincidencias("FLT-001", sesion_demo)
    assert [a.codigo for a in resultado] == ["FLT-001", "FLT-002"]


def test_consultarCoincidencias_excluye_inactivos(sesion_demo):
    sesion_demo.get(Articulo, "FLT-001").activo = False
    assert Articulo.consultarCoincidencias("FLT-001", sesion_demo) == []


def test_consultarCoincidencias_sin_resultados_y_vacio(sesion_demo):
    assert Articulo.consultarCoincidencias("turbo", sesion_demo) == []
    assert Articulo.consultarCoincidencias("   ", sesion_demo) == []
    assert Articulo.consultarCoincidencias(None, sesion_demo) == []


def test_consultarCoincidencias_comodines_literales(sesion_demo):
    assert Articulo.consultarCoincidencias("%", sesion_demo) == []


def test_esStockBajo():
    assert Articulo(stockActual=3, stockMinimo=4).esStockBajo() is True
    assert Articulo(stockActual=2, stockMinimo=2).esStockBajo() is True   # igual al mínimo
    assert Articulo(stockActual=25, stockMinimo=5).esStockBajo() is False


def test_demo_tiene_dos_articulos_con_stock_bajo(sesion_demo):
    criticos = [a.codigo for a in sesion_demo.query(Articulo) if a.esStockBajo()]
    assert sorted(criticos) == ["BUJ-002", "FRN-001"]


def test_consultarPorArticulo(sesion_demo):
    assert Caja.consultarPorArticulo("FRN-001", sesion_demo).codigoCaja == "CAJA-B"
    assert Caja.consultarPorArticulo("NO-EXISTE", sesion_demo) is None


def test_consultarPorCaja(sesion_demo):
    indicador = IndicadorLED.consultarPorCaja("CAJA-C", sesion_demo)
    assert (indicador.indiceLed, indicador.tiempoLimite) == (2, 30)
    assert IndicadorLED.consultarPorCaja("CAJA-Z", sesion_demo) is None


def test_composicion_caja_borra_sus_indicadores(sesion):
    caja = Caja(codigoCaja="CAJA-X", estante="X")
    caja.indicadoresLED.append(IndicadorLED(indiceLed=9))
    sesion.add(caja)
    sesion.commit()
    sesion.delete(caja)
    sesion.commit()
    assert sesion.get(IndicadorLED, 9) is None
