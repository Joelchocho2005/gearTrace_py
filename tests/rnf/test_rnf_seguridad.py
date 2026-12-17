"""RNF-SEC-02 (8 operaciones de FIN × 6 roles = 48 pruebas) y RNF-SEC-03 (auditoría de emisiones) (fase 6)."""
from __future__ import annotations

from datetime import timedelta

import pytest
from sqlalchemy import exc, func, select, text

from geartrace.fin.Modelo.Cargo import Cargo
from geartrace.fin.Modelo.Comprobante import Comprobante
from geartrace.nucleo_comun import configuracion
from geartrace.seg.Modelo.RegistroAuditoria import RegistroAuditoria
from geartrace.ser.Modelo.OrdenDeTrabajo import OrdenDeTrabajo

ROLES = ["Gerente", "Mecánico", "Bodeguero", "Contador", "Cliente", "Proveedor"]
AUTORIZADOS = {"Contador", "Gerente"}
# Las 8 operaciones de FIN = las 8 Vistas/Controladores del módulo. Implementadas: CU-FIN-01 (Emitir factura
# interna y los dos cargos que genera) y Consultar comprobantes (el Cliente solo ve los suyos); las otras 4
# siguen en NotImplementedError.
OPERACIONES = {
    "Emitir factura interna": "ControladorEmitirFacturaInterna",
    "Generar cargo por servicio": "ControladorGenerarCargoServicio",
    "Generar cargo por repuesto": "ControladorGenerarCargoRepuesto",
    "Consultar cargos": None,
    "Registrar pago": None,
    "Consultar transacciones": None,
    "Anular comprobante": None,
    "Consultar comprobantes": None,
}
PENDIENTES = {"Consultar cargos": "ControladorConsultarCargos", "Registrar pago": "ControladorRegistrarPago",
              "Consultar transacciones": "ControladorConsultarTransacciones",
              "Anular comprobante": "ControladorAnularComprobante"}
RESULTADOS_SEC_02: dict[tuple[str, str], str] = {}
RESULTADOS_SEC_03: dict[str, object] = {}


def _emitir(cliente, cabeceras, codigo):
    return cliente.post("/fin/comprobantes", json={"txtCodigoOrdenSeleccionada": codigo}, headers=cabeceras)


@pytest.mark.parametrize("operacion", list(OPERACIONES))
@pytest.mark.parametrize("rol", ROLES)
def test_rnf_sec_02_operacion_por_rol(cliente, como, sesion_bd, rol, operacion):
    clave = (operacion, rol)
    RESULTADOS_SEC_02[clave] = "falla"
    if operacion in PENDIENTES:
        RESULTADOS_SEC_02[clave] = "pendiente"
        pytest.skip(f"pendiente: {PENDIENTES[operacion]} no está implementado (solo CU-FIN-01)")
    cabeceras = como(rol)
    r = _emitir(cliente, cabeceras, "OT-2026-001")  # OT «Concluido» con repuestos: genera los dos cargos
    permitido = rol in AUTORIZADOS
    if operacion == "Consultar comprobantes":
        _emitir(cliente, como("Contador"), "OT-2026-001")  # comprobante de María (cliente de ABC-1234)
        listado = cliente.get("/fin/comprobantes", headers=cabeceras)
        if rol == "Cliente":  # solo lo suyo: el Usuario «cliente» es María
            assert listado.status_code == 200
            assert {c["cedulaCliente"] for c in listado.json()["tablaComprobantes"]} == {"0102030405"}
        else:
            assert listado.status_code == (200 if permitido else 403)
    elif operacion == "Emitir factura interna":
        assert r.status_code == (200 if permitido else 403)
        assert r.json()["vista"] == ("mostrarComprobanteEmitido" if permitido else "mostrarMensaje")
        listado = cliente.get("/fin/ordenes-pendientes", headers=cabeceras)
        assert listado.status_code == (200 if permitido else 403)
    else:
        tipo = "Servicio" if operacion == "Generar cargo por servicio" else "Repuesto"
        cargos = sesion_bd.scalar(select(func.count()).select_from(Cargo).where(Cargo.tipo == tipo))
        assert cargos == (1 if permitido else 0), f"{rol}: {cargos} cargos de {tipo}"
    RESULTADOS_SEC_02[clave] = "ok"


def test_rnf_sec_02_el_cliente_solo_ve_sus_comprobantes(cliente, como, sesion_bd):
    contador = como("Contador")
    propio = _emitir(cliente, contador, "OT-2026-001").json()["numeroComprobante"]   # María
    ajeno = _emitir(cliente, contador, "OT-2026-002").json()["numeroComprobante"]    # otro cliente
    del_cliente = cliente.get("/fin/comprobantes", headers=como("Cliente")).json()["tablaComprobantes"]
    assert [c["numeroComprobante"] for c in del_cliente] == [propio]
    assert cliente.get(f"/fin/comprobantes/{propio}", headers=como("Cliente")).json()["vista"] == \
        "mostrarListadoComprobantes"
    assert cliente.get(f"/fin/comprobantes/{ajeno}", headers=como("Cliente")).json()["vista"] == "mostrarMensaje"
    todos = cliente.get("/fin/comprobantes", headers=contador).json()["tablaComprobantes"]
    assert {c["numeroComprobante"] for c in todos} == {propio, ajeno}
    filtrado = cliente.get("/fin/comprobantes", params={"txtFiltroClienteOEstado": "0102030405"},
                           headers=contador).json()["tablaComprobantes"]
    assert [c["numeroComprobante"] for c in filtrado] == [propio]
    assert cliente.get("/fin/comprobantes", headers=como("Mecánico")).status_code == 403


def _ordenes_concluidas(sesion, cantidad: int) -> list[str]:
    """Agrega OT «Concluido» (sin actividades ni repuestos) al vehículo ABC-1234 para tener más emisiones."""
    fecha = configuracion.ahora() - timedelta(days=3)
    codigos = [f"OT-1999-{n:03d}" for n in range(1, cantidad + 1)]
    for codigo in codigos:
        sesion.add(OrdenDeTrabajo(codigoOrden=codigo, placa="ABC-1234", fechaIngreso=fecha, kilometraje=80000,
                                  motivoIngreso="Revisión (RNF-SEC-03)", estado="Concluido", porcentajeAvance=100))
    sesion.commit()
    return codigos


def test_rnf_sec_03_cada_emision_queda_en_auditoria(cliente, como, sesion_bd):
    contador, gerente = como("Contador"), como("Gerente")
    codigos = ["OT-2026-001", "OT-2026-002", *_ordenes_concluidas(sesion_bd, 18)]
    for i, codigo in enumerate(codigos):
        r = _emitir(cliente, contador if i % 2 else gerente, codigo)
        assert r.json()["vista"] == "mostrarComprobanteEmitido", r.text
    # Rechazos (OT no concluida, rol sin permiso) no cuentan como emisiones ni dejan comprobante
    _emitir(cliente, contador, "OT-2026-003")
    _emitir(cliente, como("Mecánico"), "OT-2026-001")
    sesion_bd.expire_all()
    comprobantes = sesion_bd.scalars(select(Comprobante.numeroComprobante)).all()
    acciones = [r.accion for r in sesion_bd.scalars(select(RegistroAuditoria))]
    auditadas = [n for n in comprobantes if any(a.startswith(f"Emisión de comprobante {n} ") for a in acciones)]
    con_usuario = sesion_bd.scalar(select(func.count()).select_from(RegistroAuditoria).where(
        RegistroAuditoria.accion.like("Emisión de comprobante%"), RegistroAuditoria.idUsuario.is_not(None)))
    RESULTADOS_SEC_03.update(emisiones=len(comprobantes), auditadas=len(auditadas), con_usuario=con_usuario)
    assert len(comprobantes) == 20 and len(auditadas) == 20 and con_usuario == 20


@pytest.mark.postgres
@pytest.mark.parametrize("sentencia", ["UPDATE seg.registro_auditoria SET accion = 'alterada'",
                                       "DELETE FROM seg.registro_auditoria"])
def test_rnf_sec_03_auditoria_inalterable_en_postgresql(motor_postgres, sentencia):
    with motor_postgres.begin() as conexion:
        conexion.execute(text('INSERT INTO seg.registro_auditoria (accion, "fechaHora") '
                              "VALUES ('Emisión de comprobante FAC-1999-001', now())"))
    RESULTADOS_SEC_03[sentencia.split()[0]] = "permitido"
    with pytest.raises(exc.DatabaseError, match="auditoría inalterable"):
        with motor_postgres.begin() as conexion:
            conexion.execute(text(sentencia))
    with motor_postgres.connect() as conexion:
        assert conexion.execute(text("SELECT COUNT(*) FROM seg.registro_auditoria")).scalar() == 1
    RESULTADOS_SEC_03[sentencia.split()[0]] = "rechazado"


@pytest.fixture(scope="module", autouse=True)
def informe_seguridad():
    yield
    from tests.rnf.conftest import DATOS
    import json

    DATOS.mkdir(parents=True, exist_ok=True)
    if len(RESULTADOS_SEC_02) == len(OPERACIONES) * len(ROLES):
        ok = sum(v == "ok" for v in RESULTADOS_SEC_02.values())
        pendientes = sum(v == "pendiente" for v in RESULTADOS_SEC_02.values())
        fallas = sum(v == "falla" for v in RESULTADOS_SEC_02.values())
        simbolo = {"ok": "✅", "pendiente": "⏳", "falla": "❌"}
        tabla = [{"Operación": op, **{rol: simbolo[RESULTADOS_SEC_02[(op, rol)]] for rol in ROLES}} for op in OPERACIONES]
        datos = {"rnf": "RNF-SEC-02", "titulo": "Facturación solo para Contador y Gerente",
                 "criterio": "Facturación: solo Contador y Gerente; el Cliente solo ve lo suyo; demás roles rechazados",
                 "metodo": "48 pruebas: las 8 operaciones de FIN × los 6 roles de demostración. En las implementadas se "
                           "comprueba que Contador y Gerente pueden y los demás reciben 403 sin que se cree nada (en los "
                           "cargos se cuenta lo que quedó en la base). Las no implementadas cuentan como pendientes; "
                           "«el Cliente solo ve lo suyo» depende de Consultar comprobantes (pendiente).",
                 "resultado": f"{ok} de 48 verificadas, {pendientes} pendientes (5 operaciones sin implementar), {fallas} fallas",
                 "cumple": ("parcial" if pendientes else True) if fallas == 0 else False,
                 "prueba": "tests/rnf/test_rnf_seguridad.py::test_rnf_sec_02_operacion_por_rol", "tabla": tabla}
        (DATOS / "RNF-SEC-02.json").write_text(json.dumps(datos, indent=2, ensure_ascii=False), encoding="utf-8")
    if "emisiones" in RESULTADOS_SEC_03:
        trigger = [RESULTADOS_SEC_03.get(s) for s in ("UPDATE", "DELETE")]
        if None in trigger:
            texto_trigger = "trigger no probado (sin DATABASE_URL_PRUEBAS)"
        else:
            texto_trigger = f"UPDATE {trigger[0]}, DELETE {trigger[1]} en PostgreSQL"
        r = RESULTADOS_SEC_03
        datos = {"rnf": "RNF-SEC-03", "titulo": "Auditoría inalterable",
                 "criterio": "100 % de emisiones, pagos y anulaciones en auditoría inalterable",
                 "metodo": "20 facturas internas emitidas (Contador y Gerente alternados), más 2 intentos rechazados; "
                           "se busca en `seg.registro_auditoria` una entrada con el número de cada comprobante y su "
                           "usuario. Luego se intenta UPDATE y DELETE sobre la tabla en PostgreSQL (trigger PL/pgSQL). "
                           "Pagos y anulaciones están pendientes (sus controladores no están implementados).",
                 "resultado": f"{r['auditadas']} de {r['emisiones']} emisiones en auditoría ({r['con_usuario']} con usuario); "
                              f"{texto_trigger}",
                 "cumple": "parcial" if r["auditadas"] == r["emisiones"] == 20 and trigger == ["rechazado", "rechazado"] else False,
                 "prueba": "tests/rnf/test_rnf_seguridad.py::test_rnf_sec_03_*"}
        (DATOS / "RNF-SEC-03.json").write_text(json.dumps(datos, indent=2, ensure_ascii=False), encoding="utf-8")
