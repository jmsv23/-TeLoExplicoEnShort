---
nombre: Ranking
voz: narrador-comics
ejemplo: 028-2026-12-personajes-doomsday-ranking-de-poder
---

# Estilo «Ranking»

**Solo para la sección «Ranking de poder»** (`base/canal/series/ranking-de-poder.md`): catálogos de personajes del más débil al más poderoso, de Marvel, DC o Dragon Ball. No se usa en noticias ni explicados. Así la sección se reconoce a primera vista y siempre se ve igual.

La sección se inspiró en Marvel con Tony, cuyo análisis visual está en `REFERENCIA.md` y el de canal en la ficha de la sección. De ahí tomamos el catálogo de personajes sobre fondo claro y la etiqueta fija del personaje. Lo propio del estilo es:
- el **tablero de tiers**;
- la **ficha con barras de poder**;
- los **sellos estampados**;
- el **movimiento sobrio-dinámico** (Tony casi no anima).

Planos, entradas y SFX: `./tl planos ranking`. Miniaturas: `miniatura.css`.

## Personajes: recortes sin fondo

- Cada personaje es un **fotograma real sin fondo**, no un personaje generado.
- **Cómo se hacen:**
  1. En el manifiesto, la imagen lleva `"recorte": true`, o el modelo: `"persona"` para gente real o `"anime"` para cómic, anime o Dragon Ball.
  2. `./tl assets recortar <video>` crea `assets/img/<id>-recorte.png` con la skill global `remove-background`.
- **En las escenas** se usa el id con `-recorte`. Cualquier otro id es un fotograma normal y va dentro de una tarjeta blanca.
- **Revisa cada recorte**: el pelo, las capas y las armas son lo que más se corta. Si un recorte sale mal, usa el fotograma en tarjeta.
- Busca imágenes de **cuerpo completo** o de medio cuerpo, con el personaje bien separado del fondo.

## Paleta

| Token | Hex | Uso |
|---|---|---|
| `--papel` | `#F6F4EF` | fondo: papel claro con textura fina y una luz que lo cruza despacio |
| `--tinta` | `#121212` | texto, filetes, bordes y la etiqueta fija |
| `--gris` | `#6B6760` | alias y etiquetas secundarias |
| `--S` | `#E5383B` | tier S (rojo), la X roja y el «¿?» |
| `--A` | `#F28C28` | tier A (naranja) |
| `--B` | `#F2C230` | tier B (amarillo, con texto en tinta) |
| `--C` | `#3FA34D` | tier C (verde) |
| `--D` | `#3A7BD5` | tier D (azul) |

- El color **solo sale de los tiers**: el subrayado del nombre, la barra de poder y la letra de su tier. Nada de colores de franquicia.
- **Sellos:**

| Sello | Color |
|---|---|
| LECTURA | azul `#1E40AF` |
| EN LOS CÓMICS / EN PANTALLA | tinta |
| CONFIRMADO | verde `#1F8A4C` |
| TEORÍA | naranja `#C2410C` |
| FILTRACIÓN | rojo `#B91C1C` |

## Tipografía

| Rol | Fuente |
|---|---|
| Nombres, letras de tier, títulos, cifras | **Anton**, en MAYÚSCULAS |
| Kicks, etiquetas de barra, sellos | **Jost** 600–800, en MAYÚSCULAS con tracking .16–.24em |
| Frases y datos | **Jost** 500 |

La palabra clave del nombre va **subrayada** con el color de su tier (param `u`), como en la miniatura. Ningún texto mide menos de 28 px.

## Motivos

1. **Columnas** (`columnas`): el catálogo de la miniatura, de 3 a 6 personajes de cuerpo completo con su nombre arriba, separados por filetes negros. La última columna puede ser un «¿?» rojo.
2. **Ficha** (`ficha`): el recorte grande a la izquierda y, a la derecha, el alias, el nombre, de 3 a 5 barras de poder (0–10) que se llenan con un número que cuenta, un dato, la letra de su tier estampada y su sello.
3. **Tablero** (`tablero`): filas S/A/B/C/D. Los personajes ya colocados quedan fijos (`ya`) y el nuevo cae en su fila. Es el resumen que vuelve al terminar cada tier.
4. **Hazaña** (`hazana`): un fotograma, un clip mudo o una **página de cómic** (`pagina=True`) en tarjeta, más el texto. Con `x=True`, una **X roja** tacha lo que no cuenta.
5. **Compara** (`compara`): dos personajes cara a cara con barras enfrentadas. Sirve para «¿por qué X va arriba de Y?».
6. **Revela** (`revela`): el Nº 1 aparece como silueta negra y se revela a color, con una S roja gigante detrás.
7. **Pregunta** (`pregunta`): «¿En qué tier pondrías a …?» con las cinco letras. Va a mitad del video.
8. **Reglas** (`reglas`) y **título** (`titulo`): la apertura y el criterio del ranking.
9. **Etiqueta fija** (`etq=(n, nombre)`): «Nº 07 · THOR» arriba a la derecha durante todo su segmento.

## Movimiento: sobrio-dinámico

- **El mundo nunca se detiene:** la luz cruza el papel, los recortes respiran (escala 1→1.035) y las fotos llevan Ken Burns.
- **Algo nuevo cada 1.5–3 s** en el largo y cada ≤1.5 s en el short.
- **Los objetos caen o se deslizan sobre el papel con sombra.** El sello y la letra de tier se **estampan** (de escala 1.6 a 1 en 0.28 s). Las barras se llenan con `power3.out`.
- **Entradas:** corte, fundido, desliza (página que entra desde la derecha), crece y látigo.
- **Prohibido:** rebotes elásticos, sacudidas, glitch, zoom-punch, emojis y brillos.

## Fotos y clips

- **A color siempre**, con un contraste suave (+5 %).
- **Páginas de cómic** completas, en tarjeta vertical, para respaldar el sello EN LOS CÓMICS.
- **Escenas con sonido:** 1 o 2 por personaje del tier A o S, de 4 a 8 s, en el plano `clip`. Lleva comentario antes y después, y hay que revisar Content ID.
- Ritmo por tier:
  - D y C: de 20 a 40 s por personaje, en ráfaga;
  - B: unos 45 s;
  - A y S: de 60 a 120 s, con hazaña, clip y compara.

## Sonido

- **Voz:** `narrador-comics`.
- **Música:** cinematográfica híbrida de tensión que **sube por tramos**: D–C con pulso bajo, B–A con más percusión y cuerdas, S con un crescendo completo. Sin tema de franquicia. Se genera con ACE-Step; los prompts se anotan en `audio-lib/musica/PROMPTS.md`.
- **SFX:**
  - `tick` al llenar cada barra;
  - `golpe` cuando un personaje cae en su tier o al revelar al Nº 1;
  - `sello` al estampar;
  - `lapiz` en la X roja;
  - `papel` en la entrada «desliza».

## Miniatura

`miniatura.css` le da piel a los layouts del motor. La composición de la serie se arma como `html` propio del video, con las clases de la skin:
- fondo de papel claro;
- de 3 a 5 columnas de recortes de cuerpo completo, separadas por filetes negros;
- el nombre arriba en Anton, con una palabra subrayada;
- la última columna con un «¿?» rojo.

Plantilla: `estilos/ranking/miniatura-catalogo.html`. Cópiala a `miniaturas/` del video y cambia ids y nombres. El color del subrayado va inline con el color del tier. Para recortes de cuerpo completo agrega la clase `cuerpo` al `img.rec`; si no, el recorte llena la columna desde arriba.
