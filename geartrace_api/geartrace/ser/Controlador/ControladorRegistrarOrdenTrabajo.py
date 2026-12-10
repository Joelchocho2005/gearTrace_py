"""ControladorRegistrarOrdenTrabajo: clase del diagrama «SER - Vehículos y Servicio Técnico». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

from geartrace.nucleo_comun import configuracion
from geartrace.nucleo_comun.correlativos import siguiente_codigo
from geartrace.seg import permisos
from geartrace.seg.Modelo.Gerente import Gerente
from geartrace.ser.Modelo.Mecanico import Mecanico
from geartrace.ser.Modelo.OrdenDeTrabajo import ESTADO_INICIAL, OrdenDeTrabajo
from geartrace.ser.Modelo.Vehiculo import Vehiculo

if TYPE_CHECKING:
    from geartrace.ser.Controlador.ControladorAsignarMecanico import ControladorAsignarMecanico
    from geartrace.ser.Controlador.ControladorRegistrarVehiculo import ControladorRegistrarVehiculo
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol


class ControladorRegistrarOrdenTrabajo:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(
        self,
        asignarMecanico: ControladorAsignarMecanico | None = None,
        registrarVehiculo: ControladorRegistrarVehiculo | None = None,
        validarRol: ControladorValidarRol | None = None,
    ) -> None:
        self.vehiculo: Vehiculo | None = None
        self.ordenDeTrabajo: OrdenDeTrabajo | None = None
        self.asignarMecanico = asignarMecanico
        self.registrarVehiculo = registrarVehiculo
        self.validarRol = validarRol

    def buscarPlaca(self, datos, sesion):
        """CU-SER-04 pasos 1-5 (docs/secuencias.md 1-7), con ALT 2.1, EX 3.1 y EX 4.1."""
        self.validarRol.validarRol(datos.usuario, permisos.REGISTRAR_ORDEN_TRABAJO)
        placa = _normalizar_placa(datos.txtPlacaVehiculo)
        if not placa:
            return {"vista": "mostrarAlertaOrden", "texto": TEXTO_PLACA_VACIA}

        # 3. consultarPorPlaca(placa) → ALT 2.1: vehículo no registrado
        self.vehiculo = Vehiculo.consultarPorPlaca(placa, sesion)
        if self.vehiculo is None:
            return {"vista": "mostrarAlertaOrden", "texto": TEXTO_NO_REGISTRADO.format(placa=placa),
                    "permiteRegistrarVehiculo": True}
        # 4. consultarOrdenActiva(placa) → alt [EX 3.1] 5. mostrarAlertaOrden()
        activa = OrdenDeTrabajo.consultarOrdenActiva(placa, sesion)
        if activa is not None:
            return {"vista": "mostrarAlertaOrden", "texto": TEXTO_ORDEN_ACTIVA.format(codigo=activa.codigoOrden),
                    "codigoOrdenActiva": activa.codigoOrden}
        # 6. consultarDisponibles() → EX 4.1: sin mecánicos
        mecanicos = Mecanico.consultarDisponibles(sesion)
        if not mecanicos:
            return {"vista": "mostrarAlertaOrden", "texto": TEXTO_SIN_MECANICOS}
        # 7. mostrarDatosVehiculoYMecanicos()
        return {
            "vista": "mostrarDatosVehiculoYMecanicos",
            "vehiculo": _vehiculo(self.vehiculo),
            "ultimoKilometraje": OrdenDeTrabajo.consultarUltimoKilometraje(placa, sesion),
            "mecanicos": [{"idMecanico": m.idMecanico, "nombre": m.nombre, "especialidad": m.especialidad}
                          for m in mecanicos],
        }

    def confirmarOrden(self, datos, sesion):
        """CU-SER-04 pasos 6-10 (docs/secuencias.md 8-11), con ALT 7.1 y ALT 7.2."""
        self.validarRol.validarRol(datos.usuario, permisos.REGISTRAR_ORDEN_TRABAJO)
        alerta = self.validarDatosOrden(datos, sesion)  # paso 7
        if alerta is not None:
            return alerta

        # 10. «create» OrdenDeTrabajo, con código del paso 8 y estado «En Diagnóstico» (paso 9)
        usuario = datos.usuario
        self.ordenDeTrabajo = OrdenDeTrabajo(
            codigoOrden=self.generarCodigoOrden(sesion),
            placa=self.vehiculo.placa,
            fechaIngreso=configuracion.ahora(),
            kilometraje=datos.txtKilometraje,
            motivoIngreso=datos.txtMotivoIngreso.strip(),
            estado=ESTADO_INICIAL,
            porcentajeAvance=0,
            idGerente=usuario.idUsuario if isinstance(usuario, Gerente) else None,
        )
        try:
            sesion.add(self.ordenDeTrabajo)
            sesion.flush()
            self.asignarMecanico.asignarMecanicoDisponible(self.ordenDeTrabajo.codigoOrden, sesion)
            sesion.commit()
        except Exception:
            sesion.rollback()
            return {"vista": "mostrarAlertaOrden", "texto": TEXTO_ERROR_GUARDAR}

        # 11. mostrarFichaOrdenCreada()
        orden = self.ordenDeTrabajo
        return {
            "vista": "mostrarFichaOrdenCreada",
            "codigoOrden": orden.codigoOrden,
            "estado": orden.estado,
            "fechaIngreso": orden.fechaIngreso,
            "kilometraje": orden.kilometraje,
            "motivoIngreso": orden.motivoIngreso,
            "vehiculo": _vehiculo(self.vehiculo),
            "mecanico": {"idMecanico": orden.mecanico.idMecanico, "nombre": orden.mecanico.nombre}
            if orden.mecanico else None,
        }

    def validarDatosOrden(self, datos, sesion):
        """Paso 7. Devuelve None si todo es válido o la alerta mostrarAlertaOrden a devolver.

        Vuelve a comprobar vehículo y OT activa (pudieron cambiar desde buscarPlaca), luego
        ALT 7.1 (datos incompletos o mecánico no disponible) y ALT 7.2 (kilometraje menor
        al último servicio: con confirmarKilometraje=True se continúa).
        """
        placa = _normalizar_placa(datos.txtPlacaVehiculo)
        self.vehiculo = Vehiculo.consultarPorPlaca(placa, sesion) if placa else None
        if self.vehiculo is None:
            return {"vista": "mostrarAlertaOrden", "texto": TEXTO_NO_REGISTRADO.format(placa=placa),
                    "permiteRegistrarVehiculo": True}
        activa = OrdenDeTrabajo.consultarOrdenActiva(placa, sesion)
        if activa is not None:
            return {"vista": "mostrarAlertaOrden", "texto": TEXTO_ORDEN_ACTIVA.format(codigo=activa.codigoOrden),
                    "codigoOrdenActiva": activa.codigoOrden}

        faltan = []
        if datos.txtKilometraje is None or datos.txtKilometraje < 0:
            faltan.append("txtKilometraje")
        if not (datos.txtMotivoIngreso or "").strip():
            faltan.append("txtMotivoIngreso")
        if datos.cmbMecanicoDisponible is None:
            faltan.append("cmbMecanicoDisponible")
        if faltan:  # ALT 7.1
            return {"vista": "mostrarAlertaOrden", "texto": TEXTO_DATOS_INCOMPLETOS, "camposFaltantes": faltan}

        disponibles = {m.idMecanico: m for m in Mecanico.consultarDisponibles(sesion)}
        if not disponibles:  # EX 4.1
            return {"vista": "mostrarAlertaOrden", "texto": TEXTO_SIN_MECANICOS}
        if datos.cmbMecanicoDisponible not in disponibles:
            return {"vista": "mostrarAlertaOrden", "texto": TEXTO_MECANICO_NO_DISPONIBLE,
                    "camposFaltantes": ["cmbMecanicoDisponible"]}
        self.asignarMecanico.mecanico = disponibles[datos.cmbMecanicoDisponible]

        ultimo = OrdenDeTrabajo.consultarUltimoKilometraje(placa, sesion)
        if ultimo is not None and datos.txtKilometraje < ultimo and not datos.confirmarKilometraje:  # ALT 7.2
            return {"vista": "mostrarAlertaOrden",
                    "texto": TEXTO_KILOMETRAJE_MENOR.format(km=datos.txtKilometraje, ultimo=ultimo),
                    "requiereConfirmacion": True, "ultimoKilometraje": ultimo}
        return None

    def generarCodigoOrden(self, sesion):
        """Paso 8: OT-YYYY-NNN, correlativo por año."""
        return siguiente_codigo(sesion, OrdenDeTrabajo.codigoOrden, "OT")


TEXTO_PLACA_VACIA = "Ingrese la placa del vehículo."
TEXTO_NO_REGISTRADO = ("El vehículo con placa {placa} no está registrado. "
                       "Regístrelo para poder crear la orden de trabajo.")
TEXTO_ORDEN_ACTIVA = "El vehículo ya tiene la orden {codigo} activa."
TEXTO_SIN_MECANICOS = "No existen mecánicos disponibles por el momento."
TEXTO_DATOS_INCOMPLETOS = "Complete el kilometraje, el motivo de ingreso y el mecánico asignado."
TEXTO_MECANICO_NO_DISPONIBLE = "El mecánico seleccionado ya no está disponible. Elija otro."
TEXTO_KILOMETRAJE_MENOR = ("El kilometraje ingresado ({km} km) es menor al del último servicio ({ultimo} km). "
                           "Confirme el valor para continuar.")
TEXTO_ERROR_GUARDAR = "Error al registrar la orden de trabajo. Intente nuevamente."


def _normalizar_placa(placa) -> str:
    return (placa or "").strip().upper()


def _vehiculo(vehiculo) -> dict:
    return {"placa": vehiculo.placa, "marca": vehiculo.marca, "modelo": vehiculo.modelo,
            "anio": vehiculo.anio, "cedulaPropietario": vehiculo.cedulaPropietario}
