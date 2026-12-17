"""Datos de demostración de GearTrace (idempotente: inserta solo lo que falta).

Uso (desde geartrace_api/, después de `alembic upgrade head`):
    python datos_demo.py

Lo normal es ejecutarlo con herramientas/iniciar_bd.sh. Cada registro se busca por su
clave (o nombre único) y solo se crea si no existe, así que correrlo varias veces no
duplica nada ni cambia lo que el usuario modificó. Infraestructura, no es una clase
del diagrama.

Contraseñas: en desarrollo se usan las de demostración de ROLES (públicas, están en el repositorio).
Con GEARTRACE_ENTORNO=produccion (Supabase) NUNCA se usan: cada usuario que se crea recibe la de
la variable CLAVE_INICIAL_<USUARIO> (p. ej. CLAVE_INICIAL_GERENTE) o, si no existe, una aleatoria,
y se muestran una sola vez al terminar. Los usuarios que ya existen no cambian.
"""
from __future__ import annotations

import os
import secrets
from datetime import datetime
from decimal import Decimal

import bcrypt
from sqlalchemy import Integer, select, text
from sqlalchemy.orm import Session

from geartrace.nucleo_comun import configuracion
from geartrace.nucleo_comun import registro_modelos  # registra todas las entidades
from geartrace.aba.Modelo.Proveedor import Proveedor
from geartrace.cli.Modelo.Cliente import Cliente
from geartrace.inv.Modelo.Articulo import Articulo
from geartrace.inv.Modelo.Caja import Caja
from geartrace.inv.Modelo.Categoria import Categoria
from geartrace.inv.Modelo.IndicadorLED import IndicadorLED
from geartrace.inv.Modelo.Inventario import Inventario
from geartrace.seg.Modelo.Gerente import Gerente
from geartrace.seg.Modelo.Permiso import Permiso
from geartrace.seg.Modelo.Rol import Rol
from geartrace.seg.permisos import DESCRIPCIONES, PERMISOS_POR_ROL
from geartrace.seg.Modelo.Usuario import Usuario
from geartrace.ser.Modelo.ActividadServicio import ActividadServicio
from geartrace.ser.Modelo.Mecanico import Mecanico
from geartrace.ser.Modelo.OrdenDeTrabajo import OrdenDeTrabajo
from geartrace.ser.Modelo.Vehiculo import Vehiculo

# ---------------------------------------------------------------- datos
ROLES = [
    # (nombre del rol, descripción, nombreUsuario, contraseña de demostración)
    ("Gerente", "Administra el taller, órdenes de trabajo y reportes", "gerente", "Gerente#2026"),
    ("Mecánico", "Ejecuta servicios y localiza repuestos", "mecanico", "Mecanico#2026"),
    ("Bodeguero", "Gestiona inventario y pedidos de reposición", "bodeguero", "Bodeguero#2026"),
    ("Contador", "Emite comprobantes y registra pagos", "contador", "Contador#2026"),
    ("Cliente", "Consulta el avance de su vehículo y sus comprobantes", "cliente", "Cliente#2026"),
    ("Proveedor", "Responde órdenes de compra e informa entregas", "proveedor", "Proveedor#2026"),
]

# El Usuario «cliente» es la cuenta de María Fernanda Ortiz: el mismo correo que su Cliente, que es como
# ControladorConsultarComprobantes sabe qué comprobantes son suyos (RNF-SEC-02).
CORREO_USUARIO = {"cliente": "mfortiz@correo.ec"}

CAJAS = [  # (codigoCaja, estante, descripción, indiceLed)
    ("CAJA-A", "A", "Estante A · filtros", 0),
    ("CAJA-B", "B", "Estante B · frenos", 1),
    ("CAJA-C", "C", "Estante C · encendido", 2),
    ("CAJA-D", "D", "Estante D · suspensión", 3),
    ("CAJA-E", "E", "Estante E · lubricantes", 4),
]

CATEGORIAS = [  # (idCategoria, nombre, descripción)
    (1, "Motor", "Filtros, bujías y repuestos de motor"),
    (2, "Frenos", "Pastillas, discos y líquidos de freno"),
    (3, "Suspensión", "Amortiguadores, rótulas y bujes"),
]

ARTICULOS = [  # (codigo, nombre, idCategoria, codigoCaja, stockActual, stockMinimo, precio)
    ("FLT-001", "Filtro de aceite", 1, "CAJA-A", 25, 5, "8.50"),
    ("FLT-002", "Filtro de aire", 1, "CAJA-A", 12, 4, "14.90"),
    ("FRN-001", "Pastillas de freno delanteras", 2, "CAJA-B", 3, 4, "38.00"),   # stock bajo
    ("FRN-002", "Disco de freno ventilado", 2, "CAJA-B", 6, 2, "62.50"),
    ("BUJ-001", "Bujía de iridio", 1, "CAJA-C", 40, 10, "11.20"),
    ("BUJ-002", "Bobina de encendido", 1, "CAJA-C", 2, 2, "54.00"),            # stock bajo (= mínimo)
    ("SUS-001", "Amortiguador delantero", 3, "CAJA-D", 8, 2, "95.00"),
    ("SUS-002", "Rótula de suspensión", 3, "CAJA-D", 10, 3, "27.40"),
    ("LUB-001", "Aceite 10W-40 (galón)", 1, "CAJA-E", 30, 6, "32.00"),
    ("LUB-002", "Líquido de frenos DOT 4", 2, "CAJA-E", 15, 4, "9.80"),
]

PROVEEDORES = [  # (ruc, razón social, correo, teléfono, catálogo)
    ("0190012345001", "Repuestos del Austro Cía. Ltda.", "ventas@repuestosaustro.ec", "072800100",
     ["FLT-001", "FLT-002", "LUB-001", "LUB-002"]),
    ("0190067890001", "Frenos y Suspensiones Cuenca S.A.", "pedidos@fscuenca.ec", "072811200",
     ["FRN-001", "FRN-002", "SUS-001", "SUS-002"]),
    ("1790011223001", "Distribuidora Encendido Total", "contacto@encendidototal.ec", "022456789",
     ["BUJ-001", "BUJ-002", "FLT-001"]),
]

CLIENTES = [  # (cedulaRuc, nombres, teléfono, dirección, correo, vehículo)
    ("0102030405", "María Fernanda Ortiz", "0991112233", "Av. Solano 3-45", "mfortiz@correo.ec",
     ("ABC-1234", "Chevrolet", "Aveo", 2018)),
    ("0106070809", "Carlos Andrés Peña", "0984445566", "Calle Larga 7-12", "capena@correo.ec",
     ("PBA-5678", "Toyota", "Hilux", 2021)),
    ("0110111213", "Lucía Valeria Torres", "0977778899", "Av. de las Américas 1-90", "lvtorres@correo.ec",
     ("GBC-9012", "Kia", "Rio", 2016)),
]

MECANICOS = [  # (idMecanico, nombre, especialidad, disponible)
    (1, "Jorge Cárdenas", "Motor", True),
    (2, "Pablo Zhunio", "Frenos y suspensión", True),
    (3, "Andrés Guamán", "Electricidad automotriz", False),
]

ORDENES = [
    # (codigoOrden, placa, idMecanico, fechaIngreso, km, motivo, estado, avance, resumen, actividades)
    # actividad: (idActividad, descripción, horas, codigoRepuesto, cantidadRepuesto)
    ("OT-2026-001", "ABC-1234", 1, datetime(2026, 11, 20, 9, 0), 84500,
     "Mantenimiento de 85 000 km", "Concluido", 100, "Cambio de aceite, filtros y pastillas",
     [(1, "Cambio de aceite y filtro", "1.50", "FLT-001", 1),
      (2, "Cambio de pastillas delanteras", "2.00", "FRN-001", 1),
      (3, "Aceite de motor", "0.25", "LUB-001", 1)]),
    ("OT-2026-002", "PBA-5678", 2, datetime(2026, 11, 25, 14, 30), 32100,
     "Ruido en la suspensión delantera", "Concluido", 100, "Revisión y ajuste; sin cambio de piezas",
     [(4, "Diagnóstico y ajuste de suspensión", "2.50", None, 0)]),
    ("OT-2026-003", "GBC-9012", 1, datetime(2026, 12, 8, 8, 15), 120400,
     "Falla de encendido en frío", "En Proceso", 40, None,
     [(5, "Diagnóstico del sistema de encendido", "1.00", None, 0)]),
]


# ---------------------------------------------------------------- utilidades
def _cifrar(contrasena: str) -> str:
    return bcrypt.hashpw(contrasena.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def _asegurar(sesion: Session, clase, clave, **campos):
    """Devuelve el registro con esa clave primaria; si no existe, lo crea con `campos`."""
    objeto = sesion.get(clase, clave)
    if objeto is None:
        objeto = clase(**campos)
        sesion.add(objeto)
        sesion.flush()
    return objeto


# ---------------------------------------------------------------- carga
def _contrasena_produccion(nombre_usuario: str) -> str:
    """CLAVE_INICIAL_<USUARIO> del entorno o una aleatoria (nunca la de demostración)."""
    return os.environ.get(f"CLAVE_INICIAL_{nombre_usuario.upper()}") or secrets.token_urlsafe(12)


def cargar(sesion: Session, mostrar_contrasenas: bool = False, produccion: bool = False) -> None:
    """produccion=True: los usuarios nuevos no reciben la contraseña de demostración (ver arriba)."""
    creados: list[tuple[str, str, str]] = []
    # SEG: roles y un usuario por rol (el de Gerente es un Gerente: herencia)
    for nombre_rol, descripcion, nombre_usuario, contrasena in ROLES:
        rol = sesion.scalars(select(Rol).where(Rol.nombre == nombre_rol)).first()
        if rol is None:
            rol = Rol(nombre=nombre_rol, descripcion=descripcion)
            sesion.add(rol)
            sesion.flush()
        if sesion.scalars(select(Usuario).where(Usuario.nombreUsuario == nombre_usuario)).first() is None:
            clase = Gerente if nombre_rol == "Gerente" else Usuario
            extra = {"areaResponsable": "Taller"} if clase is Gerente else {}
            if produccion:
                contrasena = _contrasena_produccion(nombre_usuario)
            creados.append((nombre_rol, nombre_usuario, contrasena))
            correo = CORREO_USUARIO.get(nombre_usuario, f"{nombre_usuario}@geartrace.local")
            sesion.add(clase(nombreUsuario=nombre_usuario, correo=correo,
                             contrasenaCifrada=_cifrar(contrasena), activo=True, idRol=rol.idRol, **extra))
            sesion.flush()
        for nombre_permiso in PERMISOS_POR_ROL.get(nombre_rol, []):
            existe = sesion.scalars(select(Permiso).where(Permiso.idRol == rol.idRol,
                                                          Permiso.nombre == nombre_permiso)).first()
            if existe is None:
                sesion.add(Permiso(nombre=nombre_permiso, descripcion=DESCRIPCIONES[nombre_permiso],
                                   idRol=rol.idRol))
                sesion.flush()
    gerente = sesion.scalars(select(Gerente)).first()

    # INV: inventario, cajas con su LED, categorías y artículos
    _asegurar(sesion, Inventario, 1, idInventario=1, fechaActualizacion=configuracion.ahora(), totalArticulos=0)
    for codigo_caja, estante, descripcion, indice in CAJAS:
        _asegurar(sesion, Caja, codigo_caja, codigoCaja=codigo_caja, estante=estante, descripcion=descripcion)
        _asegurar(sesion, IndicadorLED, indice, indiceLed=indice, colorHex="#00FF00", encendido=False,
                  tiempoLimite=30, codigoCaja=codigo_caja)
    for id_categoria, nombre, descripcion in CATEGORIAS:
        _asegurar(sesion, Categoria, id_categoria, idCategoria=id_categoria, nombre=nombre, descripcion=descripcion)
    for codigo, nombre, id_categoria, codigo_caja, stock, minimo, precio in ARTICULOS:
        _asegurar(sesion, Articulo, codigo, codigo=codigo, nombre=nombre, stockActual=stock, stockMinimo=minimo,
                  precioUnitario=Decimal(precio), activo=True, idInventario=1, idCategoria=id_categoria,
                  codigoCaja=codigo_caja)
    inventario = sesion.get(Inventario, 1)
    inventario.totalArticulos = len(inventario.articulos)

    # ABA: proveedores con su catálogo (aba_proveedor_articulo)
    for ruc, razon, correo, telefono, catalogo in PROVEEDORES:
        proveedor = _asegurar(sesion, Proveedor, ruc, ruc=ruc, razonSocial=razon, correoContacto=correo,
                              telefono=telefono, activo=True)
        existentes = {a.codigo for a in proveedor.articulos}
        for codigo in catalogo:
            if codigo not in existentes:
                proveedor.articulos.append(sesion.get(Articulo, codigo))

    # CLI y SER: clientes con su vehículo
    for cedula, nombres, telefono, direccion, correo, (placa, marca, modelo, anio) in CLIENTES:
        _asegurar(sesion, Cliente, cedula, cedulaRuc=cedula, nombresCompletos=nombres, telefono=telefono,
                  direccion=direccion, correo=correo)
        _asegurar(sesion, Vehiculo, placa, placa=placa, marca=marca, modelo=modelo, anio=anio,
                  cedulaPropietario=cedula)

    # SER: mecánicos y órdenes de trabajo
    for id_mecanico, nombre, especialidad, disponible in MECANICOS:
        _asegurar(sesion, Mecanico, id_mecanico, idMecanico=id_mecanico, nombre=nombre,
                  especialidad=especialidad, disponible=disponible)
    for codigo, placa, id_mecanico, fecha, km, motivo, estado, avance, resumen, actividades in ORDENES:
        _asegurar(sesion, OrdenDeTrabajo, codigo, codigoOrden=codigo, placa=placa, idMecanico=id_mecanico,
                  idGerente=gerente.idUsuario if gerente else None, fechaIngreso=fecha, kilometraje=km,
                  motivoIngreso=motivo, estado=estado, porcentajeAvance=avance, resumenFinal=resumen)
        for id_actividad, descripcion, horas, repuesto, cantidad in actividades:
            _asegurar(sesion, ActividadServicio, id_actividad, idActividad=id_actividad, codigoOrden=codigo,
                      descripcion=descripcion, tiempoInvertido=Decimal(horas), codigoRepuesto=repuesto,
                      cantidadRepuesto=cantidad)

    sesion.commit()
    _sincronizar_secuencias(sesion)

    if produccion and creados:
        print("Usuarios creados (anote estas contraseñas: no se vuelven a mostrar):")
        for nombre_rol, nombre_usuario, contrasena in creados:
            print(f"  {nombre_rol:<10} usuario: {nombre_usuario:<10} contraseña: {contrasena}")
    elif mostrar_contrasenas:
        print("Usuarios de demostración (solo desarrollo):")
        for nombre_rol, _, nombre_usuario, contrasena in ROLES:
            print(f"  {nombre_rol:<10} usuario: {nombre_usuario:<10} contraseña: {contrasena}")


def _sincronizar_secuencias(sesion: Session) -> None:
    """PostgreSQL: los id explícitos de la demo no avanzan las secuencias; se ajustan al máximo
    para que las altas posteriores no choquen con la clave primaria. En SQLite no hace falta."""
    if sesion.get_bind().dialect.name != "postgresql":
        return
    for tabla in registro_modelos.metadata.sorted_tables:
        columnas = list(tabla.primary_key.columns)
        if len(columnas) != 1 or not isinstance(columnas[0].type, Integer):
            continue
        for columna in columnas:
            nombre_tabla = f'{tabla.schema}."{tabla.name}"'
            secuencia = sesion.execute(text("SELECT pg_get_serial_sequence(:t, :c)"),
                                       {"t": nombre_tabla, "c": columna.name}).scalar()
            if secuencia:
                sesion.execute(text(
                    f'SELECT setval(:s, COALESCE((SELECT MAX("{columna.name}") FROM {nombre_tabla}), 1), '
                    f'(SELECT MAX("{columna.name}") FROM {nombre_tabla}) IS NOT NULL)'), {"s": secuencia})
    sesion.commit()


def main() -> None:
    from sqlalchemy.engine import make_url

    from geartrace.nucleo_comun.base_datos import FabricaSesion, obtenerMotor

    obtenerMotor()
    with FabricaSesion() as sesion:
        cargar(sesion, mostrar_contrasenas=configuracion.es_desarrollo(),
               produccion=not configuracion.es_desarrollo())
    destino = make_url(configuracion.url_bd()).render_as_string(hide_password=True)
    print(f"Datos de demostración listos en {destino}")


if __name__ == "__main__":
    main()
