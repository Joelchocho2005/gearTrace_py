"""tablas de los seis módulos (autogenerada desde Base.metadata, un esquema por módulo)

Revisión: 0002
Anterior: 0001
Fecha: 2026-12-10 08:24:55.606831
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = '0002'
down_revision: Union[str, Sequence[str], None] = '0001'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table('proveedor',
    sa.Column('ruc', sa.String(), nullable=False),
    sa.Column('razonSocial', sa.String(), nullable=False),
    sa.Column('correoContacto', sa.String(), nullable=True),
    sa.Column('telefono', sa.String(), nullable=True),
    sa.Column('activo', sa.Boolean(), nullable=False),
    sa.PrimaryKeyConstraint('ruc'),
    schema='aba'
    )
    op.create_table('cliente',
    sa.Column('cedulaRuc', sa.String(), nullable=False),
    sa.Column('nombresCompletos', sa.String(), nullable=False),
    sa.Column('telefono', sa.String(), nullable=True),
    sa.Column('direccion', sa.String(), nullable=True),
    sa.Column('correo', sa.String(), nullable=True),
    sa.PrimaryKeyConstraint('cedulaRuc'),
    schema='cli'
    )
    op.create_table('comprobante',
    sa.Column('numeroComprobante', sa.String(), nullable=False),
    sa.Column('fechaEmision', sa.DateTime(timezone=True), nullable=True),
    sa.Column('total', sa.Numeric(precision=10, scale=2), nullable=False),
    sa.Column('estado', sa.String(), nullable=True),
    sa.Column('numeroAutorizacion', sa.String(), nullable=True),
    sa.Column('motivoAnulacion', sa.String(), nullable=True),
    sa.Column('codigoOrden', sa.String(), nullable=True),
    sa.Column('cedulaCliente', sa.String(), nullable=True),
    sa.PrimaryKeyConstraint('numeroComprobante'),
    schema='fin'
    )
    op.create_table('transaccion_terminal',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('codigoAutorizacion', sa.String(), nullable=True),
    sa.Column('resultado', sa.String(), nullable=True),
    sa.Column('monto', sa.Numeric(precision=10, scale=2), nullable=False),
    sa.Column('fechaHora', sa.DateTime(timezone=True), nullable=True),
    sa.PrimaryKeyConstraint('id'),
    schema='fin'
    )
    op.create_table('caja',
    sa.Column('codigoCaja', sa.String(), nullable=False),
    sa.Column('estante', sa.String(), nullable=False),
    sa.Column('descripcion', sa.String(), nullable=True),
    sa.PrimaryKeyConstraint('codigoCaja'),
    schema='inv'
    )
    op.create_table('categoria',
    sa.Column('idCategoria', sa.Integer(), nullable=False),
    sa.Column('nombre', sa.String(), nullable=False),
    sa.Column('descripcion', sa.String(), nullable=True),
    sa.PrimaryKeyConstraint('idCategoria'),
    sa.UniqueConstraint('nombre'),
    schema='inv'
    )
    op.create_table('inventario',
    sa.Column('idInventario', sa.Integer(), nullable=False),
    sa.Column('fechaActualizacion', sa.DateTime(timezone=True), nullable=True),
    sa.Column('totalArticulos', sa.Integer(), nullable=True),
    sa.PrimaryKeyConstraint('idInventario'),
    schema='inv'
    )
    op.create_table('rol',
    sa.Column('idRol', sa.Integer(), nullable=False),
    sa.Column('nombre', sa.String(), nullable=False),
    sa.Column('descripcion', sa.String(), nullable=True),
    sa.PrimaryKeyConstraint('idRol'),
    sa.UniqueConstraint('nombre'),
    schema='seg'
    )
    op.create_table('mecanico',
    sa.Column('idMecanico', sa.Integer(), nullable=False),
    sa.Column('nombre', sa.String(), nullable=False),
    sa.Column('especialidad', sa.String(), nullable=True),
    sa.Column('disponible', sa.Boolean(), nullable=False),
    sa.PrimaryKeyConstraint('idMecanico'),
    schema='ser'
    )
    op.create_table('vehiculo',
    sa.Column('placa', sa.String(), nullable=False),
    sa.Column('marca', sa.String(), nullable=True),
    sa.Column('modelo', sa.String(), nullable=True),
    sa.Column('anio', sa.Integer(), nullable=True),
    sa.Column('cedulaPropietario', sa.String(), nullable=True),
    sa.PrimaryKeyConstraint('placa'),
    schema='ser'
    )
    op.create_table('pedido_reposicion',
    sa.Column('codigoPedido', sa.String(), nullable=False),
    sa.Column('fechaEmision', sa.DateTime(timezone=True), nullable=True),
    sa.Column('fechaEntregaEstimada', sa.DateTime(timezone=True), nullable=True),
    sa.Column('estado', sa.String(), nullable=True),
    sa.Column('total', sa.Numeric(precision=10, scale=2), nullable=False),
    sa.Column('ruc', sa.String(), nullable=False),
    sa.ForeignKeyConstraint(['ruc'], ['aba.proveedor.ruc'], ),
    sa.PrimaryKeyConstraint('codigoPedido'),
    schema='aba'
    )
    op.create_table('cuenta_cliente',
    sa.Column('correo', sa.String(), nullable=False),
    sa.Column('contrasenaCifrada', sa.String(), nullable=False),
    sa.Column('fechaRegistro', sa.DateTime(timezone=True), nullable=True),
    sa.Column('activa', sa.Boolean(), nullable=False),
    sa.Column('cedulaRuc', sa.String(), nullable=False),
    sa.ForeignKeyConstraint(['cedulaRuc'], ['cli.cliente.cedulaRuc'], ),
    sa.PrimaryKeyConstraint('correo'),
    schema='cli'
    )
    op.create_table('notificacion_servicio',
    sa.Column('idNotificacion', sa.Integer(), nullable=False),
    sa.Column('mensaje', sa.String(), nullable=False),
    sa.Column('fechaEnvio', sa.DateTime(timezone=True), nullable=True),
    sa.Column('leida', sa.Boolean(), nullable=False),
    sa.Column('cedulaRuc', sa.String(), nullable=True),
    sa.ForeignKeyConstraint(['cedulaRuc'], ['cli.cliente.cedulaRuc'], ),
    sa.PrimaryKeyConstraint('idNotificacion'),
    schema='cli'
    )
    op.create_table('solicitud_reclamo',
    sa.Column('idSolicitud', sa.Integer(), nullable=False),
    sa.Column('tipo', sa.String(), nullable=True),
    sa.Column('asunto', sa.String(), nullable=True),
    sa.Column('descripcion', sa.String(), nullable=True),
    sa.Column('estado', sa.String(), nullable=True),
    sa.Column('respuesta', sa.String(), nullable=True),
    sa.Column('cedulaRuc', sa.String(), nullable=True),
    sa.ForeignKeyConstraint(['cedulaRuc'], ['cli.cliente.cedulaRuc'], ),
    sa.PrimaryKeyConstraint('idSolicitud'),
    schema='cli'
    )
    op.create_table('pago',
    sa.Column('idPago', sa.Integer(), nullable=False),
    sa.Column('monto', sa.Numeric(precision=10, scale=2), nullable=False),
    sa.Column('metodoPago', sa.String(), nullable=True),
    sa.Column('fechaPago', sa.DateTime(timezone=True), nullable=True),
    sa.Column('numeroComprobante', sa.String(), nullable=False),
    sa.Column('idTransaccionTerminal', sa.Integer(), nullable=True),
    sa.ForeignKeyConstraint(['idTransaccionTerminal'], ['fin.transaccion_terminal.id'], ),
    sa.ForeignKeyConstraint(['numeroComprobante'], ['fin.comprobante.numeroComprobante'], ),
    sa.PrimaryKeyConstraint('idPago'),
    schema='fin'
    )
    op.create_table('articulo',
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
    sa.ForeignKeyConstraint(['codigoCaja'], ['inv.caja.codigoCaja'], ),
    sa.ForeignKeyConstraint(['idCategoria'], ['inv.categoria.idCategoria'], ),
    sa.ForeignKeyConstraint(['idInventario'], ['inv.inventario.idInventario'], ),
    sa.PrimaryKeyConstraint('codigo'),
    schema='inv'
    )
    op.create_table('indicador_led',
    sa.Column('indiceLed', sa.Integer(), autoincrement=False, nullable=False),
    sa.Column('colorHex', sa.String(), nullable=False),
    sa.Column('encendido', sa.Boolean(), nullable=False),
    sa.Column('tiempoLimite', sa.Integer(), nullable=False),
    sa.Column('codigoCaja', sa.String(), nullable=False),
    sa.ForeignKeyConstraint(['codigoCaja'], ['inv.caja.codigoCaja'], ),
    sa.PrimaryKeyConstraint('indiceLed'),
    schema='inv'
    )
    op.create_table('permiso',
    sa.Column('idPermiso', sa.Integer(), nullable=False),
    sa.Column('nombre', sa.String(), nullable=False),
    sa.Column('descripcion', sa.String(), nullable=True),
    sa.Column('idRol', sa.Integer(), nullable=True),
    sa.ForeignKeyConstraint(['idRol'], ['seg.rol.idRol'], ),
    sa.PrimaryKeyConstraint('idPermiso'),
    schema='seg'
    )
    op.create_table('usuario',
    sa.Column('idUsuario', sa.Integer(), nullable=False),
    sa.Column('nombreUsuario', sa.String(), nullable=False),
    sa.Column('correo', sa.String(), nullable=True),
    sa.Column('contrasenaCifrada', sa.String(), nullable=False),
    sa.Column('activo', sa.Boolean(), nullable=False),
    sa.Column('idRol', sa.Integer(), nullable=True),
    sa.Column('tipoUsuario', sa.String(), nullable=False),
    sa.ForeignKeyConstraint(['idRol'], ['seg.rol.idRol'], ),
    sa.PrimaryKeyConstraint('idUsuario'),
    sa.UniqueConstraint('nombreUsuario'),
    schema='seg'
    )
    op.create_table('linea_pedido',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('codigoArticulo', sa.String(), nullable=False),
    sa.Column('cantidad', sa.Integer(), nullable=False),
    sa.Column('precioUnitario', sa.Numeric(precision=10, scale=2), nullable=False),
    sa.Column('subtotal', sa.Numeric(precision=10, scale=2), nullable=False),
    sa.Column('codigoPedido', sa.String(), nullable=False),
    sa.ForeignKeyConstraint(['codigoArticulo'], ['inv.articulo.codigo'], ),
    sa.ForeignKeyConstraint(['codigoPedido'], ['aba.pedido_reposicion.codigoPedido'], ),
    sa.PrimaryKeyConstraint('id'),
    schema='aba'
    )
    op.create_table('proveedor_articulo',
    sa.Column('ruc', sa.String(), nullable=False),
    sa.Column('codigoArticulo', sa.String(), nullable=False),
    sa.ForeignKeyConstraint(['codigoArticulo'], ['inv.articulo.codigo'], ),
    sa.ForeignKeyConstraint(['ruc'], ['aba.proveedor.ruc'], ),
    sa.PrimaryKeyConstraint('ruc', 'codigoArticulo'),
    schema='aba'
    )
    op.create_table('solicitud_reposicion',
    sa.Column('idSolicitud', sa.Integer(), nullable=False),
    sa.Column('codigoArticulo', sa.String(), nullable=True),
    sa.Column('cantidadSugerida', sa.Integer(), nullable=True),
    sa.Column('fechaSolicitud', sa.DateTime(timezone=True), nullable=True),
    sa.Column('estado', sa.String(), nullable=True),
    sa.Column('observacion', sa.String(), nullable=True),
    sa.Column('codigoPedido', sa.String(), nullable=True),
    sa.ForeignKeyConstraint(['codigoPedido'], ['aba.pedido_reposicion.codigoPedido'], ),
    sa.PrimaryKeyConstraint('idSolicitud'),
    schema='aba'
    )
    op.create_table('ajuste_stock',
    sa.Column('idAjuste', sa.Integer(), nullable=False),
    sa.Column('codigoArticulo', sa.String(), nullable=False),
    sa.Column('cantidadAnterior', sa.Integer(), nullable=True),
    sa.Column('cantidadContada', sa.Integer(), nullable=True),
    sa.Column('motivo', sa.String(), nullable=True),
    sa.Column('fechaHora', sa.DateTime(timezone=True), nullable=True),
    sa.Column('usuarioResponsable', sa.String(), nullable=True),
    sa.ForeignKeyConstraint(['codigoArticulo'], ['inv.articulo.codigo'], ),
    sa.PrimaryKeyConstraint('idAjuste'),
    schema='inv'
    )
    op.create_table('gerente',
    sa.Column('idUsuario', sa.Integer(), nullable=False),
    sa.Column('areaResponsable', sa.String(), nullable=True),
    sa.ForeignKeyConstraint(['idUsuario'], ['seg.usuario.idUsuario'], ),
    sa.PrimaryKeyConstraint('idUsuario'),
    schema='seg'
    )
    op.create_table('registro_auditoria',
    sa.Column('idRegistro', sa.Integer(), nullable=False),
    sa.Column('accion', sa.String(), nullable=False),
    sa.Column('fechaHora', sa.DateTime(timezone=True), nullable=False),
    sa.Column('detalle', sa.String(), nullable=True),
    sa.Column('idUsuario', sa.Integer(), nullable=True),
    sa.ForeignKeyConstraint(['idUsuario'], ['seg.usuario.idUsuario'], ),
    sa.PrimaryKeyConstraint('idRegistro'),
    schema='seg'
    )
    op.create_table('sesion',
    sa.Column('idSesion', sa.Integer(), nullable=False),
    sa.Column('token', sa.String(), nullable=False),
    sa.Column('fechaInicio', sa.DateTime(timezone=True), nullable=True),
    sa.Column('fechaExpiracion', sa.DateTime(timezone=True), nullable=True),
    sa.Column('idUsuario', sa.Integer(), nullable=False),
    sa.ForeignKeyConstraint(['idUsuario'], ['seg.usuario.idUsuario'], ),
    sa.PrimaryKeyConstraint('idSesion'),
    schema='seg'
    )
    op.create_table('cita',
    sa.Column('idCita', sa.Integer(), nullable=False),
    sa.Column('fechaPreferida', sa.DateTime(timezone=True), nullable=True),
    sa.Column('fechaProgramada', sa.DateTime(timezone=True), nullable=True),
    sa.Column('motivo', sa.String(), nullable=True),
    sa.Column('estado', sa.String(), nullable=True),
    sa.Column('placa', sa.String(), nullable=True),
    sa.Column('idGerente', sa.Integer(), nullable=True),
    sa.ForeignKeyConstraint(['idGerente'], ['seg.gerente.idUsuario'], ),
    sa.ForeignKeyConstraint(['placa'], ['ser.vehiculo.placa'], ),
    sa.PrimaryKeyConstraint('idCita'),
    schema='ser'
    )
    op.create_table('orden_de_trabajo',
    sa.Column('codigoOrden', sa.String(), nullable=False),
    sa.Column('fechaIngreso', sa.DateTime(timezone=True), nullable=True),
    sa.Column('kilometraje', sa.Integer(), nullable=True),
    sa.Column('motivoIngreso', sa.String(), nullable=True),
    sa.Column('estado', sa.String(), nullable=False),
    sa.Column('porcentajeAvance', sa.Integer(), nullable=False),
    sa.Column('resumenFinal', sa.String(), nullable=True),
    sa.Column('placa', sa.String(), nullable=False),
    sa.Column('idMecanico', sa.Integer(), nullable=True),
    sa.Column('idGerente', sa.Integer(), nullable=True),
    sa.ForeignKeyConstraint(['idGerente'], ['seg.gerente.idUsuario'], ),
    sa.ForeignKeyConstraint(['idMecanico'], ['ser.mecanico.idMecanico'], ),
    sa.ForeignKeyConstraint(['placa'], ['ser.vehiculo.placa'], ),
    sa.PrimaryKeyConstraint('codigoOrden'),
    schema='ser'
    )
    op.create_table('cargo',
    sa.Column('idCargo', sa.Integer(), nullable=False),
    sa.Column('tipo', sa.String(), nullable=True),
    sa.Column('concepto', sa.String(), nullable=True),
    sa.Column('monto', sa.Numeric(precision=10, scale=2), nullable=False),
    sa.Column('codigoOrden', sa.String(), nullable=False),
    sa.Column('numeroComprobante', sa.String(), nullable=True),
    sa.ForeignKeyConstraint(['codigoOrden'], ['ser.orden_de_trabajo.codigoOrden'], ),
    sa.ForeignKeyConstraint(['numeroComprobante'], ['fin.comprobante.numeroComprobante'], ),
    sa.PrimaryKeyConstraint('idCargo'),
    schema='fin'
    )
    op.create_table('actividad_servicio',
    sa.Column('idActividad', sa.Integer(), nullable=False),
    sa.Column('descripcion', sa.String(), nullable=True),
    sa.Column('tiempoInvertido', sa.Numeric(precision=10, scale=2), nullable=False),
    sa.Column('codigoRepuesto', sa.String(), nullable=True),
    sa.Column('cantidadRepuesto', sa.Integer(), nullable=False),
    sa.Column('codigoOrden', sa.String(), nullable=False),
    sa.ForeignKeyConstraint(['codigoOrden'], ['ser.orden_de_trabajo.codigoOrden'], ),
    sa.ForeignKeyConstraint(['codigoRepuesto'], ['inv.articulo.codigo'], ),
    sa.PrimaryKeyConstraint('idActividad'),
    schema='ser'
    )
    op.create_table('diagnostico',
    sa.Column('idDiagnostico', sa.Integer(), nullable=False),
    sa.Column('hallazgosTecnicos', sa.String(), nullable=True),
    sa.Column('observaciones', sa.String(), nullable=True),
    sa.Column('fecha', sa.DateTime(timezone=True), nullable=True),
    sa.Column('codigoOrden', sa.String(), nullable=False),
    sa.ForeignKeyConstraint(['codigoOrden'], ['ser.orden_de_trabajo.codigoOrden'], ),
    sa.PrimaryKeyConstraint('idDiagnostico'),
    schema='ser'
    )


def downgrade() -> None:
    op.drop_table('diagnostico', schema='ser')
    op.drop_table('actividad_servicio', schema='ser')
    op.drop_table('cargo', schema='fin')
    op.drop_table('orden_de_trabajo', schema='ser')
    op.drop_table('cita', schema='ser')
    op.drop_table('sesion', schema='seg')
    op.drop_table('registro_auditoria', schema='seg')
    op.drop_table('gerente', schema='seg')
    op.drop_table('ajuste_stock', schema='inv')
    op.drop_table('solicitud_reposicion', schema='aba')
    op.drop_table('proveedor_articulo', schema='aba')
    op.drop_table('linea_pedido', schema='aba')
    op.drop_table('usuario', schema='seg')
    op.drop_table('permiso', schema='seg')
    op.drop_table('indicador_led', schema='inv')
    op.drop_table('articulo', schema='inv')
    op.drop_table('pago', schema='fin')
    op.drop_table('solicitud_reclamo', schema='cli')
    op.drop_table('notificacion_servicio', schema='cli')
    op.drop_table('cuenta_cliente', schema='cli')
    op.drop_table('pedido_reposicion', schema='aba')
    op.drop_table('vehiculo', schema='ser')
    op.drop_table('mecanico', schema='ser')
    op.drop_table('rol', schema='seg')
    op.drop_table('inventario', schema='inv')
    op.drop_table('categoria', schema='inv')
    op.drop_table('caja', schema='inv')
    op.drop_table('transaccion_terminal', schema='fin')
    op.drop_table('comprobante', schema='fin')
    op.drop_table('cliente', schema='cli')
    op.drop_table('proveedor', schema='aba')
