"""La matriz de trazabilidad (informes/matriz-trazabilidad.md) está completa: cada flujo básico, ALT y EX
de los 4 CU tiene al menos una prueba de API y una de GUI (la voz, solo de API) (fase 6)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "herramientas"))
import matriz_trazabilidad  # noqa: E402

sys.path.pop(0)


def test_cada_flujo_tiene_prueba_de_api_y_de_gui():
    _, huecos = matriz_trazabilidad.construir()
    assert not huecos, "Flujos sin prueba:\n  " + "\n  ".join(huecos)


def test_las_clases_de_cada_cu_existen_en_su_archivo():
    raiz = matriz_trazabilidad.RAIZ
    for caso in matriz_trazabilidad.CASOS:
        clases = matriz_trazabilidad.clases_de(caso)
        assert clases, caso.codigo
        for clase in clases:
            assert (raiz / matriz_trazabilidad.archivo_de(clase)).is_file(), f"{caso.codigo}: {clase}"


def test_genera_la_matriz():
    ruta, huecos = matriz_trazabilidad.generar()
    assert ruta.is_file() and not huecos
