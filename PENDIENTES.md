# Pendientes

El código ya está hecho. Solo falta lo siguiente. El historial de decisiones está en [`DECISIONES.md`](DECISIONES.md).

## Diagramas (draw.io)

Después de editar el draw.io, regenerar `docs/clases.json` y correr `pytest tests/test_nombres_diagrama.py`.

- [ ] **D1 · INV:** agregar a `ControladorApagarIndicadorLed` el atributo `validarRol` y la dependencia hacia `ControladorValidarRol`.
- [ ] **D2 · INV:** agregar a `IndicadorLED` el atributo `fechaEncendido: Date`.
- [ ] **D3 · ABA:** agregar a `ControladorCrearPedidoReposicion` la operación `generarPdf(pedido)`.
- [ ] **D4 · INV:** que `OutBoundTiraLed` tenga la misma firma en el diagrama de clases y en el documento de interfaces: `enviarEncendidoLed(indice, color)`.
- [ ] **D5 · Despliegue y componentes:** quitar los nodos de la app móvil, la tablet, la PWA y la app de escritorio, con sus interfaces `IPantallasMovil` e `IVentanasEscritorio`.
- [ ] **D6 · SEG y CLI:** dibujar una asociación `Usuario` → `Cliente`. Hoy se emparejan por el correo.
- [ ] **D7 · INV y ABA:** decir a dónde van las alertas de `OutBoundAlertaStock` y `OutBoundNotificacionRetraso`: una pantalla o el registro de la API.
- [ ] **D8 · Vistas (opcional):** una operación «al abrir la pantalla» en las Vistas que cargan una lista inicial.

## Documentos

- [ ] **C1 · DDS:** quitar de la tabla de componentes el servicio de facturación electrónica simulado.
- [ ] **C2 · ERS:** actualizar el stack de REQ-IU-01, REQ-IS-02, REQ-IS-03, 2.5 y 2.6. Debe quedar Jinja2 + HTMX, FastAPI, PostgreSQL en Supabase, Railway, Vercel y Raspberry Pi, sin Docker.
- [ ] **C3 · DCE:** cambiar Python 3.12 por 3.13, quitar Docker y PostgreSQL local, y poner Railway, Supabase, Vercel y Raspberry con ngrok.
- [ ] **C4 · Matriz de trazabilidad:** confirmar con la ERS el reparto de RF por paso de cada flujo.
- [ ] **C5 · `docs/interfaces-y-despliegue.md` y `docs/estandar-diseno-visual-v1.2.md`:** quitar la PWA y la app de escritorio.
- [ ] **C6 · Penpot y `docs/pantallas.md`:** agregar la pantalla «Consultar comprobantes».

## Tareas fuera del código

- [ ] Desplegar siguiendo `DESPLIEGUE.md`.
- [ ] Medir el LED en producción, que debe tardar 2 s o menos:
  `python herramientas/medir_produccion.py --api https://<tu-api>.up.railway.app --usuario bodeguero --contrasena '<clave>'`
- [ ] Medir que la voz responda en 3 s o menos, desde la pestaña *Test* de la consola de Alexa.
- [ ] Comprobar que la red del laboratorio deja salir el túnel de ngrok.
