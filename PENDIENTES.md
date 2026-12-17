# Pendientes

Solo falta poner el sistema en la nube. El historial de decisiones está en [`DECISIONES.md`](DECISIONES.md).

- [ ] Desplegar siguiendo `DESPLIEGUE.md`: Supabase, GitHub Actions, Railway, Raspberry, Vercel y Alexa.
- [ ] Medir el LED en producción, que debe tardar 2 s o menos:
  `python herramientas/medir_produccion.py --api https://<tu-api>.up.railway.app --usuario bodeguero --contrasena '<clave>'`
- [ ] Medir que la voz responda en 3 s o menos, desde la pestaña *Test* de la consola de Alexa.
- [ ] Comprobar que la red del laboratorio deja salir el túnel de ngrok.
