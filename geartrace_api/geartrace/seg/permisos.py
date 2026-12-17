"""Tabla de permisos por rol (ERS 2.4, RNF-SEC-02). Infraestructura de SEG, no es una clase del diagrama.

Cada permiso es una fila de Permiso ligada a un Rol (Rol ◇→ Permiso).
Los controladores piden un permiso por nombre con validarRol.validarRol(usuario, permiso).
datos_demo.py los carga (idempotente: en una base existente agrega los que falten).
El Gerente tiene todos los permisos (ERS 2.4: administra el taller).
"""
LOCALIZAR_ARTICULO = "localizar_articulo"
APAGAR_INDICADOR_LED = "apagar_indicador_led"
REGISTRAR_ORDEN_TRABAJO = "registrar_orden_trabajo"
CONSULTAR_CATALOGO_PROVEEDOR = "consultar_catalogo_proveedor"
CREAR_PEDIDO_REPOSICION = "crear_pedido_reposicion"
EMITIR_FACTURA = "emitir_factura"
CONSULTAR_COMPROBANTES = "consultar_comprobantes"

DESCRIPCIONES = {
    LOCALIZAR_ARTICULO: "Localizar artículo y encender el LED de su caja (CU-INV-07)",
    APAGAR_INDICADOR_LED: "Confirmar el retiro del artículo y apagar el LED de la caja (Gerente y Bodeguero)",
    REGISTRAR_ORDEN_TRABAJO: "Registrar orden de trabajo (CU-SER-04)",
    CONSULTAR_CATALOGO_PROVEEDOR: "Consultar proveedores activos y su catálogo",
    CREAR_PEDIDO_REPOSICION: "Crear pedido de reposición (CU-ABA-05)",
    EMITIR_FACTURA: "Emitir factura interna (CU-FIN-01); solo Contador y Gerente (RNF-SEC-02)",
    CONSULTAR_COMPROBANTES: "Consultar comprobantes; el Cliente solo ve los suyos (RNF-SEC-02)",
}

PERMISOS_POR_ROL = {
    "Gerente": list(DESCRIPCIONES),
    "Mecánico": [LOCALIZAR_ARTICULO],
    "Bodeguero": [LOCALIZAR_ARTICULO, APAGAR_INDICADOR_LED, CONSULTAR_CATALOGO_PROVEEDOR, CREAR_PEDIDO_REPOSICION],
    "Contador": [EMITIR_FACTURA, CONSULTAR_COMPROBANTES],
    "Cliente": [CONSULTAR_COMPROBANTES],
    "Proveedor": [],
}
