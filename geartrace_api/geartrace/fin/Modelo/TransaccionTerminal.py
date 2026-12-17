"""TransaccionTerminal: clase del diagrama «FIN - Facturación y Contabilidad». Entidad ORM (tabla fin.transaccion_terminal)."""
from __future__ import annotations

from datetime import datetime
from decimal import Decimal

from sqlalchemy import Numeric
from sqlalchemy.orm import Mapped, mapped_column

from geartrace.nucleo_comun.base_datos import Base


class TransaccionTerminal(Base):
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    El diagrama no da identificador: se usa `id` autoincremental (DECISIONES.md).
    """

    __tablename__ = "transaccion_terminal"

    __table_args__ = {"schema": "fin"}

    id: Mapped[int] = mapped_column(primary_key=True)
    codigoAutorizacion: Mapped[str | None]
    resultado: Mapped[str | None]
    monto: Mapped[Decimal] = mapped_column(Numeric(10, 2), default=Decimal("0.00"))
    fechaHora: Mapped[datetime | None]
