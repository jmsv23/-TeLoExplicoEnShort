# @TeLoExplicoEnShort: producción de videos del canal

Canal de YouTube de cultura pop (cómics y superhéroes, cine, videojuegos) en español, con tono explicativo/noticias. Aquí se produce cada video de punta a punta: investigación → brief → guion → assets → voz → montaje → entrega. Todo es para este canal y nada más.

## Cuando te pidan un video

«Crea un video de X», «hagamos un video sobre X» o «un short de X»: invoca la skill **`crear-video`**. Ella pregunta el formato, el estilo visual y el estilo narrativo (registro), crea la carpeta y lleva el video por las fases con 3 pausas para aprobación.

«¿De qué hago el próximo video?», «qué está pasando», «busca tendencias»: invoca la skill **`radar`**. Barre noticias, filtraciones y comunidad; verifica las historias, mide demanda y saturación en YouTube en español, y deja un reporte puntuado en `research/radar/<fecha>/reporte.md`. La historia elegida pasa a `crear-video`. Para correrlo en segundo plano está el subagente `radar`.

Para rehacer una sola fase de un video que ya existe, usa su skill directamente:

| Fase | Skill | Ejemplos de pedido |
|---|---|---|
| radar de tendencias (qué publicar) | `radar` | «corre el radar», «qué es tendencia hoy» |
| investigación + brief | `investigar` | «investiga más el ángulo de X», «rehaz el brief» |
| guion + escenas | `guion` | «reescribe el short 2», «cambia el hook» |
| imágenes y clips | `assets` | «busca mejores fotos de Y», «corta otra escena» |
| voz, música, render | `montaje` | «regenera la voz», «renderiza el largo» |
| miniaturas, títulos, descripción, QA | `entrega` | «rehaz la miniatura», «otro título para el short» |
| estilo visual nuevo | `nuevo-estilo` | «agrega un estilo basado en esta referencia» |

## Capas: base → estilo → video

Cada regla vive en **un solo lugar**. Un video solo escribe lo que lo hace distinto.

- **Base del canal** (`base/`)
  - `canal/LINEA-EDITORIAL.md`: nicho, tono, secciones del canal y reglas de viralidad.
  - `canal/series/`: la fórmula, la inspiración y los datos de cada sección fija (por ejemplo, `ranking-de-poder.md`). Un video de una sección lleva `"serie": "<slug>"` en video.json y sigue esa ficha.
  - `guion/REGLAS.md`: formato del guion y cómo se escribe para TTS.
  - `guion/registros/`: los registros narrativos (cómo habla el narrador). Se elige uno por video con `"registro"` en video.json; sin él, el tono base. La galería está en `registros/INDEX.md`.
  - `memes/` (en la raíz, no en `base/`): la biblioteca de memes compartida (`./tl memes`, reglas y rolling gags en `memes/README.md`).
  - `publicacion/`: títulos, descripción, tags, miniaturas y plantilla de PUBLICACION.md.
  - `pronunciacion.json`: cómo dice el TTS los nombres propios.
  - `canal/identidad/`: arte activo, 03_sello.
  - `canal/personaje/`: El Anónimo, el narrador enmascarado (capas de la burbuja y ficha). Lo pone `motor/personaje.py`.
- **Estilo** (`estilos/<slug>/`)
  - La galería está en `estilos/INDEX.md`.
  - Cada estilo es un plugin del motor (`estilo.py`) más su ficha (`ESTILO.md`), su skin de miniaturas (`miniatura.css`) y sus fuentes.
  - El contrato del plugin está en `estilos/CONTRATO.md`.
- **Video** (`videos/NNN-AAAA-MM-<slug>/`)
  - `NNN` es la numeración continua (001, 002…) en el orden en que se crean los videos, para que la carpeta los liste así. La pone `./tl nuevo`. Los comandos aceptan la carpeta completa, el número (`./tl estado 34`) o el slug solo.
  - `video.json` es la fuente de verdad: formato, estilo, voz, piezas, música, estado de cada fase y URLs.
  - Personalizaciones: `pronunciacion` en video.json, `publicacion.override.md`, layouts y textos de `miniaturas.json`.

Una **pieza** es cada render que sale de un video: `largo` (16:9) o `short-NN` (9:16).

## Motor y CLI

`./tl -h` lista los comandos (`nuevo`, `estado`, `voz`, `build`, `render`, `hoja`, `miniaturas`, `qa`, `entrega`, `publicado`, `limpiar`, `regenerar`, `assets …`, `voces …`), y cada uno acepta `-h`. Su código está en `motor/`.

«¿Cómo va el render?»: lee `videos/<video>/build/render/.progreso.json` (pieza, paso, %, `eta_s` del paso actual y cola). Se reescribe cada segundo: si `actualizado` tiene más de 20 s y `paso` no es `listo` ni `error`, el proceso murió.

## Git: solo lo que no se regenera

- **Se versiona:** texto y decisiones (guiones, escenas, brief, investigación, video.json, manifiestos, PUBLICACION.md), estilos, muestras de voz, SFX y prompts de música.
- **Queda fuera** (ver `.gitignore`): `build/`, los archivos de `assets/`, los mp4/png de `entrega/` y la música generada. `./tl regenerar <video>` los reconstruye.
- **Limpieza:** `./tl limpiar --todos-publicados` dice primero cuánto libera, y solo borra con `--si`. Antes de pasar `--si`, confírmalo con el usuario.

## Cosas que no se ven en el código

- **Voicebox** corre en `192.168.0.52:17493` (`config.json → voicebox.url`). Si no responde en 3 s, el motor usa el local `127.0.0.1:17493` (`voicebox.url_local`). `VOICEBOX_URL` fija uno y desactiva el respaldo.
  - Si falta un perfil: `./tl voces restaurar <slug>`.
  - Si cambias de proveedor de TTS, `voces/<slug>/` tiene la muestra original y su texto.
- **HyperFrames** desde la terminal del agente: `rtk proxy npx hyperframes …`, porque rtk rompe el `npx hyperframes` sin proxy. El motor ya lo llama sin rtk.
- **Revisar video a 1 fps como máximo** (`./tl hoja`, `./tl assets hoja`): ahorra tokens. Para mapear fuentes largas usa la skill `gemini-video-map`.
- **Sellos de veracidad:** CONFIRMADO / TEORÍA / FILTRACIÓN / LECTURA. Nunca presentes un rumor como hecho. El sello sale de `investigacion/fuentes.md` y se usa igual en el guion y en pantalla.
- **Cierre y crédito de producción (desde el 2-dic-2026):** todo video lleva «Te Lo Explico en Short · Producido por Horizonte Studio».
  - Cada largo cierra con la **pantalla final del canal** (`base/canal/pantalla-final/`, 14 s): zona para el video recomendado y la suscripción (se colocan encima en Studio como elementos de pantalla final), la burbuja y la voz de El Anónimo («Soy El Anónimo. Esto fue Te Lo Explico En Short: la cultura pop, sin secretos… o casi. Suscríbete y únete a los anónimos. Y aquí te dejo otro video que te va a encantar.») y, discreto abajo, «Producido por horizonte.studio · enlace en la descripción». `./tl render` la pega sola; `"creditos": false` en la pieza la quita. Si cambias `index.html`, se vuelve a renderizar.
  - Los shorts **no** llevan tarjeta (cortaría el bucle y su posible viralidad): `./tl render` les pone solo un texto chico arriba al centro, «Te Lo Explico en Short · Producido por Horizonte Studio», todo el video.
  - Cada descripción, largo y short, lleva `https://horizonte.studio` (reglas en `base/publicacion/REGLAS.md`; el QA lo exige).
  - La marca (logos, fondos, sting, tono) vive en `~/projects/personal/video-generation-agency/brand/`.
- **Origen del proyecto:** los videos de noviembre 2026 se migraron desde `~/projects/personal/content-creator/explicando/`. Esa carpeta es el archivo original: solo se lee, nunca se edita.
