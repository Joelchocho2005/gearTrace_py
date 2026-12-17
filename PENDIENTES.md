# Pendientes

Solo lo que **todavía falta**. Todo lo que se resolvió en el código ya no está aquí: el historial de decisiones está en [`DECISIONES.md`](DECISIONES.md). Última revisión: 2026-12-16.

## 1. Cambios que el grupo debe hacer en los diagramas (draw.io)

El código ya funciona así; falta dibujarlo para que el diagrama y el código coincidan. Después de editar el draw.io hay que regenerar `docs/clases.json` y `docs/clases-por-modulo.md` y correr `pytest tests/test_nombres_diagrama.py`.

| # | Diagrama | Qué cambiar | Por qué | Dónde está en el código |
|---|---|---|---|---|
| D1 | INV, clases | Agregar el atributo `validarRol` a `ControladorApagarIndicadorLed` y la dependencia `ControladorApagarIndicadorLed ..> ControladorValidarRol` (paquete externo SEG) | La API solo deja apagar el LED a Gerente y Bodeguero (permiso `apagar_indicador_led`) | `inv/Controlador/ControladorApagarIndicadorLed.py` |
| D2 | INV, clases (Modelo) y esquema DatosInventario | Agregar el atributo `fechaEncendido: Date` a `IndicadorLED` | El apagado automático cuenta `tiempoLimite` desde el encendido real, aunque la API se reinicie | `inv/Modelo/IndicadorLED.py`, migración `0006` |
| D3 | ABA, clases | Agregar la operación `generarPdf(pedido)` a `ControladorCrearPedidoReposicion` | El CU pide un PDF imprimible del pedido (RNF-COM-01) y no había operación | `aba/Controlador/ControladorCrearPedidoReposicion.py` |
| D4 | INV, clases e interfaz LED | Unificar la firma de `OutBoundTiraLed`: el diagrama de clases usa `enviarEncendidoLed(indice, color)` y el documento de interfaces usa `enviarEncendidoLed(solicitud: SolicitudLed): RespuestaLed`. Recomendado: dejar la del diagrama de clases y, en el documento de interfaces, decir que `SolicitudLed` se arma por dentro | Que los dos documentos digan lo mismo | `inv/Vista/OutBoundTiraLed.py` (firma del diagrama de clases) |
| D5 | «Despliegue hecho en clases» y «Componentes y Despliegue» | Quitar los nodos y artefactos de la app móvil, la tablet, la PWA y la app de escritorio (o marcarlos «no implementado»), y sus interfaces `IPantallasMovil` e `IVentanasEscritorio`. El único cliente es `geartrace_web` en Vercel | Decisión del 16-dic-2026: solo web | — |
| D6 | SEG y CLI, clases | Dibujar cómo se sabe qué Cliente es un Usuario con rol Cliente. Recomendado: una asociación `Usuario` → `Cliente`. Hoy se empareja `Usuario.correo` = `Cliente.correo` | El Cliente solo debe ver sus comprobantes (RNF-SEC-02) | `fin/Controlador/ControladorConsultarComprobantes.py` |
| D7 | INV y ABA, clases | Decir a dónde van las alertas de `OutBoundAlertaStock` y `OutBoundNotificacionRetraso`. Opciones: una pantalla de alertas (p. ej. usar `VistaEmitirAlertaStockBajo`) o dejarlas en el registro | Las alertas son solo dentro de la app (sin correo). Hoy quedan en el registro `geartrace.alertas` de la API | `inv/Vista/OutBoundAlertaStock.py`, `aba/Vista/OutBoundNotificacionRetraso.py` |
| D8 | Vistas (opcional) | Si se quiere, una operación «al abrir la pantalla» en las Vistas que cargan una lista inicial (proveedores en ABA, órdenes en FIN, comprobantes) | Hoy la ruta de la página llama a la API sin una operación del diagrama | `geartrace_web/aba/rutas.py`, `geartrace_web/fin/rutas.py` |

Firmas que ya siguen la regla del proyecto y no necesitan cambio en el diagrama: las operaciones que usan la base reciben `sesion` al final, y las que necesitan datos de pantalla reciben `datos` (regla 4 de `CLAUDE.md`). Por ejemplo `procesarVerificacionStock(fecha, sesion)`, `verificarPlazos(fecha, sesion)`, `consultarComprobantes(datos, sesion)`. Si el ingeniero las quiere dibujadas, hay que agregar `datos` y `sesion` a cada operación.

## 2. Correcciones en los documentos

| # | Documento | Qué corregir |
|---|---|---|
| C1 | DDS, tabla de componentes | Quitar el «servicio de facturación electrónica simulado» y la API «REST hacia el de facturación»: las facturas las emite el propio taller. `InBound/OutBoundFacturacionElectronica` existen como clases, pero no llaman a ningún servicio |
| C2 | ERS | Stack viejo: REQ-IU-01 (React SPA → web con Jinja2 + HTMX), REQ-IS-02 (PostgreSQL 16 → PostgreSQL en Supabase), REQ-IS-03 (Flask → FastAPI), 2.6 (Vercel/Docker → Railway, Supabase, Vercel y Raspberry Pi, sin Docker), 2.5 (autorización por un servicio externo de facturación → el taller emite sus comprobantes) |
| C3 | DCE (configuración del entorno) | Dice Python 3.12, Docker y PostgreSQL local. Debe decir Python 3.13, sin Docker, Railway, Supabase, Vercel y la Raspberry con ngrok. Los pasos reales están en `DESPLIEGUE.md` |
| C4 | Matriz de trazabilidad | El reparto de RF por paso de cada flujo es una propuesta (`CASOS` en `herramientas/matriz_trazabilidad.py`), porque `docs/casos-de-uso.md` solo da los RF de cada CU. El grupo debe confirmarlo con la ERS |
| C5 | `docs/interfaces-y-despliegue.md` y `docs/estandar-diseno-visual-v1.2.md` | Todavía describen la PWA (`geartrace_movil`), la app de escritorio (`geartrace_escritorio`, pywebview) y sus interfaces. Claude no edita `docs/`: corríjanlo ustedes o pidan que se haga |
| C6 | `docs/pantallas.md` y Penpot | No tienen la pantalla «Consultar comprobantes». Se hizo con los atributos del diagrama (`txtFiltroClienteOEstado`, `tablaComprobantes`) y el estilo de las demás; conviene agregar su diseño |
| C7 | Documento de interfaces (LED) | Igual que D4: que la firma de `OutBoundTiraLed` coincida con el diagrama de clases |

## 3. Tareas tuyas fuera del código

1. **Desplegar** siguiendo `DESPLIEGUE.md`: Supabase, GitHub Actions, Railway, Raspberry, Vercel y Alexa. Al desplegar se aplica sola la migración `0006`.
2. **Medir la latencia del LED en producción (RNF-PER-01, ≤ 2 s):**
   ```bash
   python herramientas/medir_produccion.py --api https://<tu-api>.up.railway.app --usuario bodeguero --contrasena '<clave>'
   ```
   Deja `informes/datos/RNF-PER-01-produccion.json`. Si no cumple, revisar la región de Railway y el túnel de ngrok.
3. **Medir la voz (RNF-PER-02, ≤ 3 s)** desde la pestaña *Test* de la consola de Alexa, con «Alexa, abre gear trace y busca filtro de aceite».
4. **Red del laboratorio:** comprobar que deja salir el túnel de ngrok (puerto 443 de salida). Si no, usar los datos del celular en la Raspberry el día de la demo.
