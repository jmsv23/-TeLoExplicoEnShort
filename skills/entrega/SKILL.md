---
name: entrega
description: Prepara lo necesario para publicar un video en YouTube (miniaturas A/B, portadas de shorts, títulos, descripción con capítulos, tags, comentario fijado) y corre el QA final hacia entrega/. Úsala para miniaturas, títulos, descripciones, QA o para registrar una URL publicada.
---

# Entrega: todo lo que se sube a YouTube

Reglas: `base/publicacion/REGLAS.md` y `base/publicacion/MINIATURAS.md`. Lo que el video quiera distinto va en `publicacion.override.md`, que gana sobre la base.

## 1. Miniaturas

1. Escribe `miniaturas.json` (ejemplo: `base/publicacion/miniaturas.ejemplo.json`):
   - largo → `miniatura-A` y `miniatura-B`, con ángulos distintos;
   - cada short → `portada-short-NN`.
   - Layouts: `hero`, `versus`, `portada`, o `html` propio con las clases del estilo.
2. `./tl miniaturas <video>` → `entrega/*.png`.
3. **Míralas** a tamaño de feed. ¿Se leen en chico? ¿La cara manda? ¿Complementan al título? Ajusta y repite.
4. Pásalas por «Lo que dicen los datos del canal» de `MINIATURAS.md`: una cara famosa, un sustantivo que se entiende solo, una tensión clara, sin insignias, y que se vean distintas de los últimos videos del mismo tema. Compáralas en una tira junto a las que ganaron (Starfighter B, Bond).

## 2. PUBLICACION.md

Parte de `base/publicacion/PUBLICACION.template.md`, aplica las reglas y el override, y llena **cada pieza**:
- títulos A/B más uno de respaldo;
- descripción con capítulos: tiempos reales de `build/timeline-largo.json`, el inicio de cada sección con su título;
- tags del autocompletado (`youtube-trends`);
- comentario fijado;
- playlist;
- en cada short: título `#shorts`, descripción y «Video relacionado: el largo»;
- orden y calendario sugeridos.

## 3. QA y entrega

`./tl entrega <video>` corre el QA (duración, loudness, lint, miniaturas, PUBLICACION.md, enlaces short → largo, sellos y hojas a 1 fps) y, si no hay errores, deja los finales en `entrega/`.
- **Mira las hojas** que genera (`build/revision/`).
- Corrige cada error en su fase. `--forzar` solo si el usuario lo decide.

Se completa cuando `./tl qa <video>` termina sin errores y `entrega/` tiene cada pieza, cada miniatura y PUBLICACION.md.

## 4. Versión de TikTok de los shorts

**Pregunta siempre** al usuario si quiere la versión de TikTok de los shorts. Nunca la hagas por tu cuenta ni la des por hecha.

Si dice que sí, es el mismo short final con el badge del canal (logo de YouTube y «@teloexplicoenshort · Míralo completo en YouTube») arriba a la izquierda:

```bash
ffmpeg -y -i entrega/<short>.mp4 -i ../../base/canal/identidad/tiktok-badge.png \
  -filter_complex "[0:v][1:v]overlay=30:150:format=auto,format=yuv420p" \
  -c:v libx264 -preset slow -crf 20 -r 30 -c:a copy -movflags +faststart entrega/<short>-tiktok.mp4
```

- Revisa un fotograma: el badge no debe tapar el sello ni ningún texto.
- En PUBLICACION.md agrega una sección `## TikTok` con el texto del video (hashtags y «el video completo está en YouTube: @teloexplicoenshort»), el comentario fijado y la fecha. TikTok no deja poner enlaces en el texto, así que el enlace va en la bio.

## Después de publicar

El usuario pasa las URLs → `./tl publicado <video> <pieza> <url>` por cada pieza. Cuando todas están, el video queda `publicado` y entra a `./tl limpiar --todos-publicados`.
