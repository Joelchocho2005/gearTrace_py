"""Gerente: clase del diagrama «SEG - Usuarios y Seguridad». Entidad ORM (tabla seg_gerente)."""
from __future__ import annotations

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from geartrace.seg.Modelo.Usuario import Usuario


class Gerente(Usuario):
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    Relaciones: herencia (generalización) Gerente → Usuario, tabla unida seg_gerente.
    """

    __tablename__ = "seg_gerente"

    idUsuario: Mapped[int] = mapped_column(ForeignKey("seg_usuario.idUsuario"), primary_key=True)
    areaResponsable: Mapped[str | None]

    __mapper_args__ = {"polymorphic_identity": "gerente"}
