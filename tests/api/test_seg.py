"""SEG: inicio y cierre de sesión, token, auditoría y permisos por rol."""
from sqlalchemy import select

from geartrace.seg.Modelo.RegistroAuditoria import RegistroAuditoria


def _acciones(sesion_bd):
    return [r.accion for r in sesion_bd.scalars(select(RegistroAuditoria).order_by(RegistroAuditoria.idRegistro))]


def test_iniciar_sesion_entrega_token_rol_y_permisos(cliente, sesion_bd):
    r = cliente.post("/seg/sesion", json={"nombreUsuario": "contador", "contrasena": "Contador#2026"})
    cuerpo = r.json()
    assert r.status_code == 200 and cuerpo["vista"] is None and cuerpo["token"]
    assert cuerpo["usuario"]["rol"] == "Contador" and sorted(cuerpo["permisos"]) == ["consultar_comprobantes", "emitir_factura"]
    assert "Inicio de sesión" in _acciones(sesion_bd)


def test_iniciar_sesion_contrasena_incorrecta(cliente, sesion_bd):
    r = cliente.post("/seg/sesion", json={"nombreUsuario": "contador", "contrasena": "mala"})
    assert r.json() == {"vista": "mostrarErrorAutenticacion", "texto": "Usuario o contraseña incorrectos."}
    assert "Inicio de sesión fallido: contador" in _acciones(sesion_bd)


def test_iniciar_sesion_campos_vacios(cliente):
    r = cliente.post("/seg/sesion", json={"nombreUsuario": "", "contrasena": ""})
    assert r.json()["vista"] == "mostrarErrorAutenticacion"


def test_sin_token_responde_401(cliente):
    r = cliente.post("/inv/articulos/localizar", json={"txtTerminoBusqueda": "filtro"})
    assert r.status_code == 401 and r.json()["vista"] == "mostrarMensaje"


def test_token_alterado_responde_401(cliente):
    r = cliente.post("/inv/articulos/localizar", json={"txtTerminoBusqueda": "filtro"},
                     headers={"Authorization": "Bearer no-es-un-jwt"})
    assert r.status_code == 401


def test_cerrar_sesion_invalida_el_token(cliente, como, sesion_bd):
    cabeceras = como("Mecánico")
    r = cliente.delete("/seg/sesion", headers=cabeceras)
    assert r.json()["vista"] == "mostrarSesionCerrada"
    assert "Cierre de sesión" in _acciones(sesion_bd)
    r = cliente.post("/inv/articulos/localizar", json={"txtTerminoBusqueda": "filtro"}, headers=cabeceras)
    assert r.status_code == 401


def test_filtrar_auditoria_por_accion(cliente, como, sesion_bd):
    from geartrace.seg.Controlador.ControladorAuditoria import ControladorAuditoria
    from geartrace.seg.entradas import EntradaFiltrarAuditoria

    como("Gerente")
    como("Contador")
    registros = ControladorAuditoria().filtrarAuditoria(EntradaFiltrarAuditoria(accion="Inicio de sesión"), sesion_bd)
    assert len(registros) == 2 and all(r.accion == "Inicio de sesión" for r in registros)
