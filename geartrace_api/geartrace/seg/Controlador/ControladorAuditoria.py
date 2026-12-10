"""ControladorAuditoria: clase del diagrama «SEG - Usuarios y Seguridad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import select

from geartrace.nucleo_comun import configuracion

if TYPE_CHECKING:
    from geartrace.seg.Modelo.RegistroAuditoria import RegistroAuditoria


class ControladorAuditoria:
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.registroAuditoria: RegistroAuditoria | None = None

    def filtrarAuditoria(self, datos, sesion):
        """Registros de auditoría filtrados por usuario, texto de la acción y rango de fechas.

        Sin ruta todavía: la pantalla de auditoría es de la fase 8 (PENDIENTES.md, fase 3).
        """
        from geartrace.seg.Modelo.RegistroAuditoria import RegistroAuditoria

        consulta = select(RegistroAuditoria).order_by(RegistroAuditoria.fechaHora.desc(),
                                                      RegistroAuditoria.idRegistro.desc())
        if datos.idUsuario is not None:
            consulta = consulta.where(RegistroAuditoria.idUsuario == datos.idUsuario)
        if datos.accion:
            consulta = consulta.where(RegistroAuditoria.accion.contains(datos.accion, autoescape=True))
        if datos.desde is not None:
            consulta = consulta.where(RegistroAuditoria.fechaHora >= datos.desde)
        if datos.hasta is not None:
            consulta = consulta.where(RegistroAuditoria.fechaHora <= datos.hasta)
        return list(sesion.scalars(consulta))

    def registrarAccion(self, usuario, accion, sesion):
        """Inserta y confirma un registro en seg.registro_auditoria (solo inserción, RNF-SEC-03).

        `usuario` puede ser None (p. ej. comando de voz o inicio de sesión con usuario inexistente).
        """
        from geartrace.seg.Modelo.RegistroAuditoria import RegistroAuditoria

        self.registroAuditoria = RegistroAuditoria(
            accion=accion, fechaHora=configuracion.ahora(),
            idUsuario=usuario.idUsuario if usuario is not None else None,
        )
        sesion.add(self.registroAuditoria)
        sesion.commit()
        return self.registroAuditoria
