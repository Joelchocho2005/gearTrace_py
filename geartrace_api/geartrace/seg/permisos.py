"""Tabla de permisos por rol (ERS 2.4, RNF-SEC-02). Infraestructura de SEG, no es una clase del diagrama.

Cada permiso es una fila de Permiso ligada a un Rol (Rol ◇→ Permiso, PENDIENTES.md fase 2).
Los controladores piden un permiso por nombre con validarRol.validarRol(usuario, permiso).
datos_demo.py los carga. Los demás CU agregarán sus permisos en la fase 8.
"""
LOCALIZAR_ARTICULO = "localizar_articulo"
REGISTRAR_ORDEN_TRABAJO = "registrar_orden_trabajo"
CREAR_PEDIDO_REPOSICION = "crear_pedido_reposicion"
EMITIR_FACTURA = "emitir_factura"

DESCRIPCIONES = {
    LOCALIZAR_ARTICULO: "Localizar artículo y encender el LED de su caja (CU-INV-07)",
    REGISTRAR_ORDEN_TRABAJO: "Registrar orden de trabajo (CU-SER-04)",
    CREAR_PEDIDO_REPOSICION: "Crear pedido de reposición (CU-ABA-05)",
    EMITIR_FACTURA: "Emitir factura interna (CU-FIN-01); solo Contador y Gerente (RNF-SEC-02)",
}

PERMISOS_POR_ROL = {
    "Gerente": [LOCALIZAR_ARTICULO, REGISTRAR_ORDEN_TRABAJO, CREAR_PEDIDO_REPOSICION, EMITIR_FACTURA],
    "Mecánico": [LOCALIZAR_ARTICULO],
    "Bodeguero": [LOCALIZAR_ARTICULO, CREAR_PEDIDO_REPOSICION],
    "Contador": [EMITIR_FACTURA],
    "Cliente": [],
    "Proveedor": [],
}
