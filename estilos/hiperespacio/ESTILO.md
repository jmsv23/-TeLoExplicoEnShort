---
nombre: Hiperespacio
voz: narrador-comics
ejemplo: 030-2026-12-starfighter-gosling-skywalker
---

# Estilo «Hiperespacio»

**Cuándo usarlo:** ciencia ficción y ópera espacial: Star Wars, Dune, Voltron, Alien, Star Trek, Interstellar. Sirve para noticias de casting, récords, teorías y versus de personajes. Es la variante espacial de **Esmoquin** (`estilos/bond`): la misma elegancia y el mismo ritmo, en el espacio. No sirve para superhéroes (usa `comic`) ni para gaming (usa `leonida`).

**Video de referencia:** `videos/030-2026-12-starfighter-gosling-skywalker/`.

Planos, entradas y SFX: `./tl planos hiperespacio`. Los parámetros de cada plano están en la función `r_<tipo>` de `estilo.py`.
Miniaturas: `miniatura.css` (skin de los layouts `hero`, `versus` y `portada`).

## Paleta (tokens)

| Token | Hex | Uso |
|---|---|---|
| `--negro` | `#05060b` | fondo: espacio profundo (viñeta radial a `#0e1422`) |
| `--carbon` | `#0c1019` | paneles y fondos de foto |
| `--linea` | `#1f2636` | barras inactivas |
| `--oro` (ámbar) | `#e8a13a` | **solo la palabra clave** (nombre, cifra, pregunta) y la barra destacada |
| `--oro-claro` | `#ffd08a` | brillo del ámbar metálico; valores del lado B en el versus |
| `--holo` | `#6fb6ff` | HUD: etiquetas mono, marcos, retícula, sello CONFIRMADO, lado A en el versus |
| `--holo-claro` | `#bfe0ff` | datos y cifras del HUD |
| `--marfil` | `#ece6da` | texto principal (nunca blanco puro) |
| `--gris` | `#8a93a6` | etiquetas secundarias |
| `--rojo` | `#d6333a` | lo oscuro: «en contra», sello FILTRACIÓN |

El ámbar metálico es de propulsor: un degradado con centro casi blanco que barre **una vez** (1.2 s). Lo demás va en marfil o en azul holograma.

## Tipografía

Las mismas de Esmoquin. **Nunca** la tipografía ni el logo de Star Wars u otra franquicia: el título de la película va en Jost.

| Rol | Fuente | Estilo |
|---|---|---|
| Títulos, nombres | **Jost** | MAYÚSCULAS; peso 300 + 600; tracking .06–.14em |
| Citas, preguntas | **Cormorant Garamond** itálica | sentence case, 56–96 px |
| HUD, datos, cifras | **JetBrains Mono** | etiquetas con tracking .24–.42em, en azul holograma |

## Motivos

- **Campo de estrellas** en 3 capas con paralaje (las cercanas se mueven más rápido) y **nebulosa** azul y ámbar que deriva. Es el «mundo» de fondo; nunca está quieto.
- **Retícula de HUD**: anillo punteado que gira lento con 4 marcas cardinales (en `titulo`, `dato`, `leccion`).
- **Marco HUD**: esquinas de mira en azul (o ámbar con `.amb`, rojo con `.roj`) en lugar de un borde completo. Lleva una etiqueta mono debajo («OBJETIVO · IDENTIFICADO»).
- **Destello anamórfico**: una línea horizontal de luz cruza la palabra clave una vez cuando aparece (`titulo`, `dato`).
- **Sello HUD** (`sello=` en cualquier plano): caja mono con un cuadro de color. CONFIRMADO en azul, TEORÍA en ámbar, FILTRACIÓN en rojo, LECTURA en marfil. Entra como lectura de HUD (se escribe de izquierda a derecha).
- **Letterbox** de 64 px en clips con sonido y citas; **grano** al 6 % y **viñeta** en todo.

## Fotos y clips

- Fotos y fotogramas **a color con grade frío**: sombras hacia el azul, luces hacia el ámbar, saturación −10 %, contraste +7 %. `bn=True` da blanco y negro si hace falta.
- **Largo:** escenas del tráiler con sonido (plano `clip`, ≤ 8 s cada una, ≤ 60 s en total) a pantalla completa con letterbox; b-roll mudo dentro de fichas y fotos.
- **Short:** imágenes y b-roll mudo; sin clips con sonido.
- ⚠ **Derechos:** las escenas con audio original pueden recibir reclamos de Content ID. Comentario antes y después y revisar en YouTube Studio.

## Movimiento: dinámico, no de circo

Las mismas reglas de Esmoquin (`estilos/bond/ESTILO.md` → «Movimiento»): el fondo siempre vivo, algo nuevo cada 1.5–3 s, la pantalla se arma con la voz, máximo 2 movimientos protagonistas a la vez, `expo.out` para entrar y `power3.in` para salir, sin rebotes, glitch ni textos que flotan.

Lo propio de Hiperespacio:
- **Salto a hiperespacio** (entrada `salto`): el plano anterior acelera hacia el centro, un túnel de estrellas estiradas llena la pantalla y el nuevo plano se asienta desde 1.22×. Lleva *riser* + golpe. Úsalo **una vez por sección**, para cambiar de tema; dentro de una sección usa `barrido`, `latigo`, `zoom` o `fundido`.
- Las etiquetas HUD entran «escribiéndose» de izquierda a derecha (`hud()`), no con desenfoque.

### Ritmo
- **Largo:** escenas de 3–6 s con 2–3 cambios internos.
- **Short:** cortes cada ≤ 1.5 s.

### Prohibido (además de lo de Esmoquin)
- El texto que se aleja inclinado del inicio de Star Wars (*crawl*): es identidad de la saga.
- Sables de luz como barras, separadores o barras de progreso.
- Logo, tipografía, fanfarria o efectos de sonido reconocibles de una franquicia.

## Legibilidad

Ningún texto mide menos de **28 px** en 1080p. Las etiquetas mono van a 28 px.

## Sonido

- Cama de **ópera espacial genérica** (ACE-Step): metales heroicos, cuerdas en ostinato, coro grave, timbales. Una versión principal y una de fondo suave. **Nunca** el tema de John Williams ni nada que lo imite.
- SFX: *riser* + golpe en el salto, *whoosh* en barridos, *tick* en cada dato del HUD (ranking, línea, versus, ficha), golpe en las cifras y en el VS, sello en los sellos.
