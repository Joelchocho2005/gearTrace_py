"""ControladorValidarRol: clase del diagrama «SEG - Usuarios y Seguridad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

from geartrace.nucleo_comun.errores import AccesoDenegado

if TYPE_CHECKING:
    from geartrace.seg.Modelo.Permiso import Permiso
    from geartrace.seg.Modelo.Rol import Rol
    from geartrace.seg.Modelo.Usuario import Usuario


class ControladorValidarRol:
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.usuario: Usuario | None = None
        self.rol: Rol | None = None
        self.permiso: Permiso | None = None

    def verificarPermiso(self):
        """True si el usuario está activo y su rol tiene el permiso elegido en validarRol."""
        return bool(self.usuario is not None and self.usuario.activo and self.rol is not None
                    and self.permiso is not None and self.permiso.idRol == self.rol.idRol)

    def validarRol(self, usuario, permiso):
        """Autoriza a `usuario` (Usuario) para el permiso de nombre `permiso` (seg/permisos.py).

        Lanza AccesoDenegado (HTTP 403) si el rol no lo tiene (RNF-SEC-02).
        """
        self.usuario = usuario
        self.rol = usuario.rol if usuario is not None else None
        self.permiso = next((p for p in self.rol.permisos if p.nombre == permiso), None) if self.rol else None
        if not self.verificarPermiso():
            nombre_rol = self.rol.nombre if self.rol else "sin rol"
            raise AccesoDenegado(f"El rol «{nombre_rol}» no tiene permiso para realizar esta acción.")
        return True
