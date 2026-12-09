"""esquema inicial de los seis modulos

Revisión: 0001
Anterior: 
Fecha: 2026-12-09 10:16:52.550084
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = '0001'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table('aba_proveedor',
    sa.Column('ruc', sa.String(), nullable=False),
    sa.Column('razonSocial', sa.String(), nullable=False),
    sa.Column('correoContacto', sa.String(), nullable=True),
    sa.Column('telefono', sa.String(), nullable=True),
    sa.Column('activo', sa.Boolean(), nullable=False),
    sa.PrimaryKeyConstraint('ruc')
    )
    op.create_table('cli_cliente',
    sa.Column('cedulaRuc', sa.String(), nullable=False),
    sa.Column('nombresCompletos', sa.String(), nullable=False),
    sa.Column('telefono', sa.String(), nullable=True),
    sa.Column('direccion', sa.String(), nullable=True),
    sa.Column('correo', sa.String(), nullable=True),
    sa.PrimaryKeyConstraint('cedulaRuc')
    )
    op.create_table('fin_comprobante',
    sa.Column('numeroComprobante', sa.String(), nullable=False),
    sa.Column('fechaEmision', sa.DateTime(), nullable=True),
    sa.Column('total', sa.Numeric(precision=10, scale=2), nullable=False),
    sa.Column('estado', sa.String(), nullable=True),
    sa.Column('numeroAutorizacion', sa.String(), nullable=True),
    sa.Column('motivoAnulacion', sa.String(), nullable=True),
    sa.Column('codigoOrden', sa.String(), nullable=True),
    sa.Column('cedulaCliente', sa.String(), nullable=True),
    sa.PrimaryKeyConstraint('numeroComprobante')
    )
    op.create_table('fin_transaccion_terminal',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('codigoAutorizacion', sa.String(), nullable=True),
    sa.Column('resultado', sa.String(), nullable=True),
    sa.Column('monto', sa.Numeric(precision=10, scale=2), nullable=False),
    sa.Column('fechaHora', sa.DateTime(), nullable=True),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_table('inv_caja',
    sa.Column('codigoCaja', sa.String(), nullable=False),
    sa.Column('estante', sa.String(), nullable=False),
    sa.Column('descripcion', sa.String(), nullable=True),
    sa.PrimaryKeyConstraint('codigoCaja')
    )
    op.create_table('inv_categoria',
    sa.Column('idCategoria', sa.Integer(), nullable=False),
    sa.Column('nombre', sa.String(), nullable=False),
    sa.Column('descripcion', sa.String(), nullable=True),
    sa.PrimaryKeyConstraint('idCategoria'),
    sa.UniqueConstraint('nombre')
    )
    op.create_table('inv_inventario',
    sa.Column('idInventario', sa.Integer(), nullable=False),
    sa.Column('fechaActualizacion', sa.DateTime(), nullable=True),
    sa.Column('totalArticulos', sa.Integer(), nullable=True),
    sa.PrimaryKeyConstraint('idInventario')
    )
    op.create_table('seg_rol',
    sa.Column('idRol', sa.Integer(), nullable=False),
    sa.Column('nombre', sa.String(), nullable=False),
    sa.Column('descripcion', sa.String(), nullable=True),
    sa.PrimaryKeyConstraint('idRol'),
    sa.UniqueConstraint('nombre')
    )
    op.create_table('ser_mecanico',
    sa.Column('idMecanico', sa.Integer(), nullable=False),
    sa.Column('nombre', sa.String(), nullable=False),
    sa.Column('especialidad', sa.String(), nullable=True),
    sa.Column('disponible', sa.Boolean(), nullable=False),
    sa.PrimaryKeyConstraint('idMecanico')
    )
    op.create_table('ser_vehiculo',
    sa.Column('placa', sa.String(), nullable=False),
    sa.Column('marca', sa.String(), nullable=True),
    sa.Column('modelo', sa.String(), nullable=True),
    sa.Column('anio', sa.Integer(), nullable=True),
    sa.Column('cedulaPropietario', sa.String(), nullable=True),
    sa.PrimaryKeyConstraint('placa')
    )
    op.create_table('aba_pedido_reposicion',
    sa.Column('codigoPedido', sa.String(), nullable=False),
    sa.Column('fechaEmision', sa.DateTime(), nullable=True),
    sa.Column('fechaEntregaEstimada', sa.DateTime(), nullable=True),
    sa.Column('estado', sa.String(), nullable=True),
    sa.Column('total', sa.Numeric(precision=10, scale=2), nullable=False),
    sa.Column('ruc', sa.String(), nullable=False),
    sa.ForeignKeyConstraint(['ruc'], ['aba_proveedor.ruc'], ),
    sa.PrimaryKeyConstraint('codigoPedido')
    )
    op.create_table('cli_cuenta_cliente',
    sa.Column('correo', sa.String(), nullable=False),
    sa.Column('contrasenaCifrada', sa.String(), nullable=False),
    sa.Column('fechaRegistro', sa.DateTime(), nullable=True),
    sa.Column('activa', sa.Boolean(), nullable=False),
    sa.Column('cedulaRuc', sa.String(), nullable=False),
    sa.ForeignKeyConstraint(['cedulaRuc'], ['cli_cliente.cedulaRuc'], ),
    sa.PrimaryKeyConstraint('correo')
    )
    op.create_table('cli_notificacion_servicio',
    sa.Column('idNotificacion', sa.Integer(), nullable=False),
    sa.Column('mensaje', sa.String(), nullable=False),
    sa.Column('fechaEnvio', sa.DateTime(), nullable=True),
    sa.Column('leida', sa.Boolean(), nullable=False),
    sa.Column('cedulaRuc', sa.String(), nullable=True),
    sa.ForeignKeyConstraint(['cedulaRuc'], ['cli_cliente.cedulaRuc'], ),
    sa.PrimaryKeyConstraint('idNotificacion')
    )
    op.create_table('cli_solicitud_reclamo',
    sa.Column('idSolicitud', sa.Integer(), nullable=False),
    sa.Column('tipo', sa.String(), nullable=True),
    sa.Column('asunto', sa.String(), nullable=True),
    sa.Column('descripcion', sa.String(), nullable=True),
    sa.Column('estado', sa.String(), nullable=True),
    sa.Column('respuesta', sa.String(), nullable=True),
    sa.Column('cedulaRuc', sa.String(), nullable=True),
    sa.ForeignKeyConstraint(['cedulaRuc'], ['cli_cliente.cedulaRuc'], ),
    sa.PrimaryKeyConstraint('idSolicitud')
    )
    op.create_table('fin_pago',
    sa.Column('idPago', sa.Integer(), nullable=False),
    sa.Column('monto', sa.Numeric(precision=10, scale=2), nullable=False),
    sa.Column('metodoPago', sa.String(), nullable=True),
    sa.Column('fechaPago', sa.DateTime(), nullable=True),
    sa.Column('numeroComprobante', sa.String(), nullable=False),
    sa.Column('idTransaccionTerminal', sa.Integer(), nullable=True),
    sa.ForeignKeyConstraint(['idTransaccionTerminal'], ['fin_transaccion_terminal.id'], ),
    sa.ForeignKeyConstraint(['numeroComprobante'], ['fin_comprobante.numeroComprobante'], ),
    sa.PrimaryKeyConstraint('idPago')
    )
    op.create_table('inv_articulo',
    sa.Column('codigo', sa.String(), nullable=False),
    sa.Column('nombre', sa.String(), nullable=False),
    sa.Column('descripcion', sa.String(), nullable=True),
    sa.Column('stockActual', sa.Integer(), nullable=False),
    sa.Column('stockMinimo', sa.Integer(), nullable=False),
    sa.Column('precioUnitario', sa.Numeric(precision=10, scale=2), nullable=False),
    sa.Column('activo', sa.Boolean(), nullable=False),
    sa.Column('idInventario', sa.Integer(), nullable=False),
    sa.Column('idCategoria', sa.Integer(), nullable=True),
    sa.Column('codigoCaja', sa.String(), nullable=True),
    sa.ForeignKeyConstraint(['codigoCaja'], ['inv_caja.codigoCaja'], ),
    sa.ForeignKeyConstraint(['idCategoria'], ['inv_categoria.idCategoria'], ),
    sa.ForeignKeyConstraint(['idInventario'], ['inv_inventario.idInventario'], ),
    sa.PrimaryKeyConstraint('codigo')
    )
    op.create_table('inv_indicador_led',
    sa.Column('indiceLed', sa.Integer(), autoincrement=False, nullable=False),
    sa.Column('colorHex', sa.String(), nullable=False),
    sa.Column('encendido', sa.Boolean(), nullable=False),
    sa.Column('tiempoLimite', sa.Integer(), nullable=False),
    sa.Column('codigoCaja', sa.String(), nullable=False),
    sa.ForeignKeyConstraint(['codigoCaja'], ['inv_caja.codigoCaja'], ),
    sa.PrimaryKeyConstraint('indiceLed')
    )
    op.create_table('seg_permiso',
    sa.Column('idPermiso', sa.Integer(), nullable=False),
    sa.Column('nombre', sa.String(), nullable=False),
    sa.Column('descripcion', sa.String(), nullable=True),
    sa.Column('idRol', sa.Integer(), nullable=True),
    sa.ForeignKeyConstraint(['idRol'], ['seg_rol.idRol'], ),
    sa.PrimaryKeyConstraint('idPermiso')
    )
    op.create_table('seg_usuario',
    sa.Column('idUsuario', sa.Integer(), nullable=False),
    sa.Column('nombreUsuario', sa.String(), nullable=False),
    sa.Column('correo', sa.String(), nullable=True),
    sa.Column('contrasenaCifrada', sa.String(), nullable=False),
    sa.Column('activo', sa.Boolean(), nullable=False),
    sa.Column('idRol', sa.Integer(), nullable=True),
    sa.Column('tipoUsuario', sa.String(), nullable=False),
    sa.ForeignKeyConstraint(['idRol'], ['seg_rol.idRol'], ),
    sa.PrimaryKeyConstraint('idUsuario'),
    sa.UniqueConstraint('nombreUsuario')
    )
    op.create_table('aba_linea_pedido',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('codigoArticulo', sa.String(), nullable=False),
    sa.Column('cantidad', sa.Integer(), nullable=False),
    sa.Column('precioUnitario', sa.Numeric(precision=10, scale=2), nullable=False),
    sa.Column('subtotal', sa.Numeric(precision=10, scale=2), nullable=False),
    sa.Column('codigoPedido', sa.String(), nullable=False),
    sa.ForeignKeyConstraint(['codigoArticulo'], ['inv_articulo.codigo'], ),
    sa.ForeignKeyConstraint(['codigoPedido'], ['aba_pedido_reposicion.codigoPedido'], ),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_table('aba_proveedor_articulo',
    sa.Column('ruc', sa.String(), nullable=False),
    sa.Column('codigoArticulo', sa.String(), nullable=False),
    sa.ForeignKeyConstraint(['codigoArticulo'], ['inv_articulo.codigo'], ),
    sa.ForeignKeyConstraint(['ruc'], ['aba_proveedor.ruc'], ),
    sa.PrimaryKeyConstraint('ruc', 'codigoArticulo')
    )
    op.create_table('aba_solicitud_reposicion',
    sa.Column('idSolicitud', sa.Integer(), nullable=False),
    sa.Column('codigoArticulo', sa.String(), nullable=True),
    sa.Column('cantidadSugerida', sa.Integer(), nullable=True),
    sa.Column('fechaSolicitud', sa.DateTime(), nullable=True),
    sa.Column('estado', sa.String(), nullable=True),
    sa.Column('observacion', sa.String(), nullable=True),
    sa.Column('codigoPedido', sa.String(), nullable=True),
    sa.ForeignKeyConstraint(['codigoPedido'], ['aba_pedido_reposicion.codigoPedido'], ),
    sa.PrimaryKeyConstraint('idSolicitud')
    )
    op.create_table('inv_ajuste_stock',
    sa.Column('idAjuste', sa.Integer(), nullable=False),
    sa.Column('codigoArticulo', sa.String(), nullable=False),
    sa.Column('cantidadAnterior', sa.Integer(), nullable=True),
    sa.Column('cantidadContada', sa.Integer(), nullable=True),
    sa.Column('motivo', sa.String(), nullable=True),
    sa.Column('fechaHora', sa.DateTime(), nullable=True),
    sa.Column('usuarioResponsable', sa.String(), nullable=True),
    sa.ForeignKeyConstraint(['codigoArticulo'], ['inv_articulo.codigo'], ),
    sa.PrimaryKeyConstraint('idAjuste')
    )
    op.create_table('seg_gerente',
    sa.Column('idUsuario', sa.Integer(), nullable=False),
    sa.Column('areaResponsable', sa.String(), nullable=True),
    sa.ForeignKeyConstraint(['idUsuario'], ['seg_usuario.idUsuario'], ),
    sa.PrimaryKeyConstraint('idUsuario')
    )
    op.create_table('seg_registro_auditoria',
    sa.Column('idRegistro', sa.Integer(), nullable=False),
    sa.Column('accion', sa.String(), nullable=False),
    sa.Column('fechaHora', sa.DateTime(), nullable=False),
    sa.Column('detalle', sa.String(), nullable=True),
    sa.Column('idUsuario', sa.Integer(), nullable=True),
    sa.ForeignKeyConstraint(['idUsuario'], ['seg_usuario.idUsuario'], ),
    sa.PrimaryKeyConstraint('idRegistro')
    )
    op.create_table('seg_sesion',
    sa.Column('idSesion', sa.Integer(), nullable=False),
    sa.Column('token', sa.String(), nullable=False),
    sa.Column('fechaInicio', sa.DateTime(), nullable=True),
    sa.Column('fechaExpiracion', sa.DateTime(), nullable=True),
    sa.Column('idUsuario', sa.Integer(), nullable=False),
    sa.ForeignKeyConstraint(['idUsuario'], ['seg_usuario.idUsuario'], ),
    sa.PrimaryKeyConstraint('idSesion')
    )
    op.create_table('ser_cita',
    sa.Column('idCita', sa.Integer(), nullable=False),
    sa.Column('fechaPreferida', sa.DateTime(), nullable=True),
    sa.Column('fechaProgramada', sa.DateTime(), nullable=True),
    sa.Column('motivo', sa.String(), nullable=True),
    sa.Column('estado', sa.String(), nullable=True),
    sa.Column('placa', sa.String(), nullable=True),
    sa.Column('idGerente', sa.Integer(), nullable=True),
    sa.ForeignKeyConstraint(['idGerente'], ['seg_gerente.idUsuario'], ),
    sa.ForeignKeyConstraint(['placa'], ['ser_vehiculo.placa'], ),
    sa.PrimaryKeyConstraint('idCita')
    )
    op.create_table('ser_orden_de_trabajo',
    sa.Column('codigoOrden', sa.String(), nullable=False),
    sa.Column('fechaIngreso', sa.DateTime(), nullable=True),
    sa.Column('kilometraje', sa.Integer(), nullable=True),
    sa.Column('motivoIngreso', sa.String(), nullable=True),
    sa.Column('estado', sa.String(), nullable=False),
    sa.Column('porcentajeAvance', sa.Integer(), nullable=False),
    sa.Column('resumenFinal', sa.String(), nullable=True),
    sa.Column('placa', sa.String(), nullable=False),
    sa.Column('idMecanico', sa.Integer(), nullable=True),
    sa.Column('idGerente', sa.Integer(), nullable=True),
    sa.ForeignKeyConstraint(['idGerente'], ['seg_gerente.idUsuario'], ),
    sa.ForeignKeyConstraint(['idMecanico'], ['ser_mecanico.idMecanico'], ),
    sa.ForeignKeyConstraint(['placa'], ['ser_vehiculo.placa'], ),
    sa.PrimaryKeyConstraint('codigoOrden')
    )
    op.create_table('fin_cargo',
    sa.Column('idCargo', sa.Integer(), nullable=False),
    sa.Column('tipo', sa.String(), nullable=True),
    sa.Column('concepto', sa.String(), nullable=True),
    sa.Column('monto', sa.Numeric(precision=10, scale=2), nullable=False),
    sa.Column('codigoOrden', sa.String(), nullable=False),
    sa.Column('numeroComprobante', sa.String(), nullable=True),
    sa.ForeignKeyConstraint(['codigoOrden'], ['ser_orden_de_trabajo.codigoOrden'], ),
    sa.ForeignKeyConstraint(['numeroComprobante'], ['fin_comprobante.numeroComprobante'], ),
    sa.PrimaryKeyConstraint('idCargo')
    )
    op.create_table('ser_actividad_servicio',
    sa.Column('idActividad', sa.Integer(), nullable=False),
    sa.Column('descripcion', sa.String(), nullable=True),
    sa.Column('tiempoInvertido', sa.Numeric(precision=10, scale=2), nullable=False),
    sa.Column('codigoRepuesto', sa.String(), nullable=True),
    sa.Column('cantidadRepuesto', sa.Integer(), nullable=False),
    sa.Column('codigoOrden', sa.String(), nullable=False),
    sa.ForeignKeyConstraint(['codigoOrden'], ['ser_orden_de_trabajo.codigoOrden'], ),
    sa.ForeignKeyConstraint(['codigoRepuesto'], ['inv_articulo.codigo'], ),
    sa.PrimaryKeyConstraint('idActividad')
    )
    op.create_table('ser_diagnostico',
    sa.Column('idDiagnostico', sa.Integer(), nullable=False),
    sa.Column('hallazgosTecnicos', sa.String(), nullable=True),
    sa.Column('observaciones', sa.String(), nullable=True),
    sa.Column('fecha', sa.DateTime(), nullable=True),
    sa.Column('codigoOrden', sa.String(), nullable=False),
    sa.ForeignKeyConstraint(['codigoOrden'], ['ser_orden_de_trabajo.codigoOrden'], ),
    sa.PrimaryKeyConstraint('idDiagnostico')
    )


def downgrade() -> None:
    op.drop_table('ser_diagnostico')
    op.drop_table('ser_actividad_servicio')
    op.drop_table('fin_cargo')
    op.drop_table('ser_orden_de_trabajo')
    op.drop_table('ser_cita')
    op.drop_table('seg_sesion')
    op.drop_table('seg_registro_auditoria')
    op.drop_table('seg_gerente')
    op.drop_table('inv_ajuste_stock')
    op.drop_table('aba_solicitud_reposicion')
    op.drop_table('aba_proveedor_articulo')
    op.drop_table('aba_linea_pedido')
    op.drop_table('seg_usuario')
    op.drop_table('seg_permiso')
    op.drop_table('inv_indicador_led')
    op.drop_table('inv_articulo')
    op.drop_table('fin_pago')
    op.drop_table('cli_solicitud_reclamo')
    op.drop_table('cli_notificacion_servicio')
    op.drop_table('cli_cuenta_cliente')
    op.drop_table('aba_pedido_reposicion')
    op.drop_table('ser_vehiculo')
    op.drop_table('ser_mecanico')
    op.drop_table('seg_rol')
    op.drop_table('inv_inventario')
    op.drop_table('inv_categoria')
    op.drop_table('inv_caja')
    op.drop_table('fin_transaccion_terminal')
    op.drop_table('fin_comprobante')
    op.drop_table('cli_cliente')
    op.drop_table('aba_proveedor')
