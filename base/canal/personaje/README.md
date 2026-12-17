# El Anónimo: el narrador del canal

Decidido el 16-dic-2026. Es un informante enmascarado de la cultura pop: nunca muestra la cara y te explica las cosas como si las supiera desde dentro. A la audiencia le dice **«anónimos»**. La idea es que la audiencia sienta que pertenece y que tengamos un nombre al que pedirle que nos siga.

- **Nombre:** «El Anónimo», sin apellido ni handle propio. Siempre va pegado al canal («Soy El Anónimo. Esto fue Te Lo Explico En Short»). En la revisión del 16-dic-2026 solo aparecieron choques con canales chicos (@ElAnonimo, de animación, y @NoSoyAnonimo, geek), y la palabra «anónimo» mete mucho ruido en las búsquedas. No importa, porque a la gente la trae el nombre del canal.
- **Voz:** `narrador-comics`, la voz del canal.
- **Look:** capucha negra con forro rojo y máscara crema lisa con un «?» grande. Usa la paleta de `03_sello`. Las 4 direcciones que se exploraron están en `opciones/` (la elegida es B).
- **Dónde sale:**
  - Burbuja abajo a la izquierda en los **largos**: en el hook, en cada bloque que dice «anónimos» y en el cierre (`motor/personaje.py`).
  - En la **pantalla final** se presenta.
  - **No sale** en shorts, miniaturas ni foto de perfil.
- **Animación:** no hay sincronización de labios. Mientras la voz suena, el «?» vibra (±4°), y en los picos de volumen se pone rojo y crece 12 %. La burbuja entra con un pop.

## Capas

| Archivo | Qué es |
|---|---|
| `base.png` | El personaje en burbuja, con la máscara lisa (sin el «?»). 1024×1024 RGBA. |
| `signo.png` | El «?» negro solo, alineado con `base.png`. |
| `signo-rojo.png` | El mismo «?» en rojo (#E3261B), para los picos. |
| `capas.md` | Pivote del «?» (507, 475) y método de extracción. |
| `prueba.gif` | Vista de 2 s de la animación. |

Si cambias las capas, copia `base.png` y `signo.png` también a `base/canal/pantalla-final/assets/anonimo-*.png` y toca `index.html` para que la pantalla final se vuelva a renderizar.

## Piloto

Se prueba en los 3 largos que siguen al 16-dic-2026, comparados contra los anteriores con tres métricas: retención al 10 %, comentarios y suscriptores por cada 1,000 vistas. Con eso se decide si se queda.
