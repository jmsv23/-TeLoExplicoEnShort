# Registros narrativos

El registro es **cómo habla el narrador**. Es independiente del estilo visual (`estilos/INDEX.md`) y de la sección (`base/canal/series/`). Se elige uno por video con `./tl nuevo … --registro <slug>`, que lo guarda como `"registro"` en video.json. Sin registro, el video usa el tono base.

La skill `crear-video` lee esta tabla para ofrecer las opciones al arrancar un video. Para agregar un registro, crea `<slug>.md` aquí con el narrador, las reglas de lenguaje y la dirección para el TTS, y súmalo a la tabla.

| Slug | Nombre | Cómo suena | Cuándo usarlo | Estado |
|---|---|---|---|---|
| `base` | Explicativo | Narrador de noticias de cultura pop: claro, con energía y aplomo. Responde «qué pasó, qué significa y por qué te importa». Es el tono de `LINEA-EDITORIAL.md` y no tiene archivo propio. | Noticias, guías, explicados, rankings, trivia | Por defecto |
| `casual` | Casual con memes | Millennial que quiere encajar con los chavos: jerga actual sin caricatura y memes de la biblioteca `memes/` como remates. La información y los sellos siguen mandando. Reglas en [`casual.md`](casual.md). | Opiniones, polémicas, reseñas de reseñas, reacciones | En prueba desde dic-2026 |
