# Análisis de referencias: estilo de la sección «Ranking de poder»

Hay dos referencias:
- Marvel con Tony:
  - 6 miniaturas: `scratchpad/tony/hoja.png`;
  - minutos 0–3 de «Los 10 Personajes Más ROTOS De Marvel» (2.7 M), en una hoja cada 4 s: `scratchpad/tony/vid/hoja.jpg`.
- La ficha de personaje con barras de poder del borrador de perfiles: `videos/012-2026-11-p3-perfiles-doomsday/brief.md`.

## Paleta
- **Miniatura de Tony:**
  - fondo blanco puro `#FFFFFF`;
  - texto negro `#111111`, con subrayado negro en la palabra clave;
  - el color sale de los personajes (renders saturados).
- **Video de Tony:**
  - papel blanco arrugado (`~#EDEDED` con sombras `#CFCFCF`) de fondo en todo el video;
  - la etiqueta del personaje en tinta negra.
- **Nuestra propuesta:** papel claro `#F6F4EF` con textura fina (no arrugado) y tinta `#121212`. El color de acento va **por tier**, con los colores clásicos de la tier list:

| Tier | Hex |
|---|---|
| S | `#E5383B` (rojo) |
| A | `#F28C28` (naranja) |
| B | `#F2C230` (amarillo) |
| C | `#3FA34D` (verde) |
| D | `#3A7BD5` (azul) |

  Es neutral para cualquier universo: no es el verde Doom ni el rojo de Marvel.

## Tipografía
- **Tony:**
  - miniaturas en sans condensada negrita en MAYÚSCULAS (tipo Impact o Bebas);
  - en el video, una etiqueta tipo cómic manuscrita: «10.-Wanda Maximoff».
- **Propuesta:**

| Rol | Fuente |
|---|---|
| Nombres, letras de tier y números | **Anton** (ya está en el repo) |
| Datos, etiquetas y barras | **Jost** 500–700 (ya está en el repo) |
| Sellos | Jost 700 en MAYÚSCULAS con tracking |

  Nada de fuentes de franquicia.

## Composición y recursos gráficos
- **Miniatura de Tony:**
  - de 3 a 6 columnas iguales separadas por un filete negro vertical;
  - en cada columna, un personaje de cuerpo completo (recorte sin fondo) con su nombre arriba;
  - una palabra subrayada;
  - una variante: la mitad con texto y la otra con una tele de «EN VIVO».
- **Video de Tony:**
  - un **collage sobre papel**: fotogramas y clips en rectángulos sin marco, a veces 2–3 superpuestos;
  - recortes de personajes sin fondo encima;
  - páginas de cómic completas;
  - **una X roja** sobre lo que se descarta;
  - una **etiqueta fija arriba a la derecha** con el número y el nombre («10.-Wanda Maximoff») durante todo el segmento, y el mismo texto grande bajo la imagen cuando entra el personaje.
- **Lo que agregamos nosotros:**
  - el **tablero de tiers** S/A/B/C/D, donde cada personaje cae en su fila cuando se decide;
  - la **ficha** con barras de poder;
  - los sellos.

## Ritmo de cortes
- **Tony:** ~4 s por imagen; dentro de un plano entra una segunda imagen cada 2–3 s; un segmento por personaje dura de 1.5 a 2.7 min (Wanda ~2:40 de 3:00).
- **Propuesta:** algo nuevo cada 1.5–3 s (contrato). Los tiers bajos van en ráfaga, de 20 a 40 s por personaje; los tiers A y S, de 60 a 120 s.

## Transiciones
- **Tony:** cortes secos, o la imagen que aparece sobre el papel sin animación. Casi nada de movimiento: es un collage estático.
- **Propuesta:** entradas limpias de objeto sobre papel: la imagen que cae o se desliza con sombra, el chip que vuela a su fila, el sello que se estampa. Sin rebotes ni glitch.

## Tratamiento de foto y video
- **Tony:** fotogramas a color, sin corrección; algunos clips de la película (tamaño medio); páginas de cómic escaneadas; personajes recortados (PNG sin fondo).
- **Propuesta:**
  - fotogramas reales a color con contraste +5 %;
  - las páginas de cómic con su borde blanco;
  - **recortes sin fondo:** hoy no hay herramienta (no está rembg; sí está onnxruntime). Se puede instalar `rembg` en un venv. Si no, los retratos van en tarjeta rectangular o en columna.

## Sonido
- **Tony** (no se oyó, solo vimos frames): por el formato, narración continua con música de fondo.
- **Propuesta:**
  - **Música:** cinematográfica híbrida de tensión que sube del tier D al S (pulso de percusión y cuerdas), sin tema de franquicia.
  - **SFX:** «tick» al llenar cada barra, golpe seco al caer en su tier, estampado del sello, whoosh suave al entrar las imágenes.
