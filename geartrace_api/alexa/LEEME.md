# Skill de Alexa «GearTrace» (parte técnica)

La guía paso a paso para crear la skill y configurar Railway, ngrok y la Raspberry está en
[`DESPLIEGUE.md`](../../DESPLIEGUE.md) (sección 6), en la raíz del repositorio. Aquí solo va lo que toca el código.

## Archivos

| Archivo | Qué es |
|---|---|
| `modelo-interaccion.json` | Modelo de interacción (es-US) para pegar en el *JSON Editor* de la consola de Alexa |
| `../geartrace/interprete_voz/skill.py` | Manejadores de la skill (ask-sdk-core) |
| `../geartrace/interprete_voz/rutas.py` | `POST /alexa`: verificación de firma, hora e id de la skill (ask-sdk-webservice-support) |
| `../geartrace/inv/Vista/InBoundInterpreteVoz.py` | Frontera de entrada: `recibirComandoVoz(comando)` |
| `../geartrace/inv/Vista/OutBoundInterpreteVoz.py` | Frontera de salida: `enviarConfirmacionVoz(mensaje)` |

## Endpoint

`https://<app>.up.railway.app/alexa` (la URL pública de la API en Railway). Amazon exige HTTPS con
certificado válido en el puerto 443, así que **no** sirve `http://localhost:8000` ni una IP.

## Modelo de interacción

- Nombre de invocación: **gear trace** («Alexa, abre gear trace»).
- Intent `LocalizarArticuloIntent` con el slot `pieza` de tipo `AMAZON.SearchQuery` (texto libre:
  nombre o código de la pieza). Frases: «dónde está {pieza}», «localiza {pieza}», «en qué caja está
  {pieza}», «busca {pieza}», «necesito {pieza}», entre otras.
- Intents obligatorios de Amazon: `CancelIntent`, `HelpIntent`, `StopIntent`, `NavigateHomeIntent` y
  `FallbackIntent` (este último pide repetir: CU-EXT-01 EX 2.1).

## Flujo en el código

```
Alexa ─POST /alexa─> rutas.py (verifica firma, hora e ALEXA_SKILL_ID)
      └─> skill.LocalizarArticulo ─> InBoundInterpreteVoz.recibirComandoVoz(comando)
          └─> ControladorLocalizarArticulo.procesarComandoVoz(termino)   (mismo flujo que la web, con LED)
              └─> OutBoundInterpreteVoz.enviarConfirmacionVoz(mensaje)  → texto que dice Alexa
```

## Probar sin Amazon

`tests/api/test_cu_ext_01_alexa.py` manda peticiones JSON como las de Alexa (encontrado, no
encontrado, stock bajo, LED caído, slot vacío, bienvenida, ayuda, otra skill, sin firma) con
`ALEXA_VERIFICAR_FIRMA=0`. Esa variable **solo** se pone en 0 en pruebas: en Railway debe quedar en 1.

```bash
pytest -q tests/api/test_cu_ext_01_alexa.py
```
