# Idea a futuro: avatar del narrador en un círculo (solo largos)

> Estado: **idea, no implementada** (2-dic-2026). Objetivo: darle cara a la voz `narrador-comics` con un avatar animado (lip-sync) dentro de un círculo en una esquina de los **videos largos**. Los shorts no lo llevan.

## Por qué

- Hoy el canal se identifica por el estilo `comic` y la voz. Una cara recurrente ayuda a que el público reconozca el canal entre otros de noticias de cultura pop.
- La misma cara, con una expresión de reacción, puede ir en un rincón de la miniatura (encima del patrón de fotograma real + insignias).
- Las expresiones pueden reforzar los sellos: escéptico para TEORÍA y FILTRACIÓN, «te lo dije» para CONFIRMADO.

## Motor: ya existe

`~/projects/personal/content-creator/mi-avatar/` (especificación en su `prompt.md`) ya tiene:

- poses PNG generadas en ChatGPT sobre verde → `avatar prepare` (recorte, normalización, anclajes);
- boca SVG con 7 visemas, parpadeo y lip-sync por grafemas desde WhisperX;
- `timeline.py`, que reparte poses por reglas (pregunta → `encogerse`, enumeración → `contar`…);
- render con HyperFrames y el modo `ORIGINAL+PIP` (avatar chico en una esquina) en la especificación.

Ese avatar es la **identidad personal** del usuario. Para el canal hace falta un **personaje nuevo**, con los mismos scripts.

## Personaje: pensado para el círculo

Dentro del círculo solo se ve cabeza y hombros:

- **Encuadre de los prompts:** pecho para arriba, cabeza grande en el cuadro (no cintura para arriba como en `mi-avatar`).
- **Las expresiones pesan más que los gestos:** neutral, sorpresa, duda, guiño, «te lo dije», escéptico.
- **Pocas poses, con las manos cerca de la cara:** hablar, señalar arriba, mano al mentón, encogerse.
- **Trazo del estilo `comic`:** tinta gruesa, Ben-Day y la paleta del canal, para que no parezca pegado encima.

Direcciones que se barajaron (sin decidir):

| Concepto | Idea |
|---|---|
| El dibujante | Lentes, lápiz en la oreja, manchas de tinta: «el que te lo explica» desde su mesa de dibujo. |
| El archivista | Misterioso, con capucha o gabardina, como el narrador de los cómics de terror clásicos. Le queda a TEORÍA y FILTRACIÓN. |
| Mascota no humana | Robot o criatura con pantalla. Más fácil de mantener consistente y de leer en un círculo chico. |

## Lugar en pantalla

Revisado sobre el largo de Wandaverso (`videos/010-2026-11-p1-wandaverso-antes-de-doomsday`):

| Esquina | Qué hay hoy |
|---|---|
| Arriba a la derecha | «FALTAN N DÍAS» |
| Arriba a la izquierda | Citas «…» (a veces) |
| Abajo a la izquierda | «PARTE n / 5» |
| Abajo a la derecha | Badge @TeLoExplicoEnShort (chico) |

**Propuesta:** abajo a la derecha, unos 260 px de diámetro en 1920×1080, borde de tinta negro y aro amarillo o rojo. El badge del handle va encima del círculo o integrado en el aro.

**Choque conocido:** los pósters verticales a la derecha («El puente», «Visionquest») llegan a esa esquina. En esas escenas, o el estilo corre el póster, o la escena apaga el avatar.

## Integración propuesta

Una pasada más en `motor/render.py`, como `credito_short` y `pantalla_final`:

1. Tomar la voz ya generada del largo → WhisperX → `mi-avatar timeline` (poses y visemas).
2. Modo nuevo `circulo` en `mi-avatar`: render 1:1 con fondo sólido (sin alfa). El círculo se recorta con ffmpeg al sobreponerlo.
3. Overlay con ffmpeg en la esquina **antes** de `pantalla_final()`. La pantalla final queda sin avatar.
4. Control: `"avatar": true` en la pieza larga de `video.json`. Cada escena puede apagarlo con `avatar=False`, por ejemplo cuando la tapa un póster o un clip a pantalla completa.

## Cómo validarlo

Ponerlo en 3-4 largos y comparar contra los anteriores (con `channel-insights`):

- CTR de la miniatura;
- retención de los primeros 30 s.

Si no mejora, se quita: solo se pierde el diseño de las poses.
