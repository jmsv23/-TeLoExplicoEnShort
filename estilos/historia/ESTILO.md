---
nombre: Historia en 1 video
voz: narrador-comics
ejemplo: 025-2026-12-dune-1-y-2-resumen
---

# Historia en 1 video

Resúmenes cronológicos narrados de sagas de cine, cómic y videojuegos. La voz lleva la historia; las ilustraciones de papel recortado construyen personajes, lugares y acciones, junto con clips oficiales a pantalla completa.

## Paleta configurable

`video.json → tema` acepta un slug de `TEMAS` o un objeto `{token: hex}` que pisa los tokens. Default `arena`: papel `#f1e3c8`, duna `#d9a35f`, óxido `#9a4f27`, sombra `#2e1c12`, noche `#0f0c0a`, acento `#ff8a1f` (solo palabra clave), acento2 `#4a86e8` (mínimo), veneno `#c2ce38`, texto `#f4ead8`. `noche` cambia a azules y plata y conserva el token ácido `veneno` (`#c8d76b`). CSS y SVG heredan tokens como `var(--papel)`.

## Tipografía

Marcellus para títulos de acto (130–180 px, mayúsculas, tracking .12em); Cormorant Garamond itálica para citas; Jost para etiquetas y nombres. Nada de tipografía registrada de franquicias. Texto mínimo 28 px en 1080p.

## Teatro de papel

Textura de fibra visible sobre todos los planos. Cada fondo combina sol/lunas y al menos dos capas de dunas recortadas con borde irregular y sombra cálida desplazada; el parallax lento separa las profundidades. Las ilustraciones SVG llevan 5–6 capas independientes, también con sombra recortada. Una viñeta suave y grano global rematan la imagen.

La voz marca las entradas mediante `S.w`; algo nuevo aparece cada 2–4 s. Entradas con `expo.out`, salidas con `power3.in`, sin rebotes ni glitch. Cambios de acto con `telon` (capa de papel que barre en ~0.9 s) y SFX de papel y viento; también `corte`, `fundido`, `deslizar` y `zoom`.

## Convención SVG para ilustraciones

1. Archivo en `videos/<video>/ilustraciones/<id>.svg`; el preview también resuelve `preview/ilustraciones/<id>.svg`.
2. `viewBox="0 0 1920 1080"` o `viewBox="0 0 1080 1920"` para vertical.
3. Grupos `<g data-capa="0">`…`<g data-capa="N">`, del fondo al primer plano; cada grupo es una profundidad de parallax.
4. `revela=[("N", S.w("frase"))]` hace entrar esa capa con la voz.
5. Usar únicamente colores del tema con `var(--papel)`, `var(--duna)`, `var(--oxido)`, `var(--sombra)`, `var(--noche)`, `var(--acento)`, `var(--acento2)`, `var(--veneno)` y `var(--texto)`.

## Planos

`acto` (num, titulo, sub), `escena` (svg, cam, revela, kick/l1, sello), `clip` (clip, tag), `foto` (img, pos, kb, l1, l2, sello), `personaje` (img, nombre, rol, casa, pos, t_nombre), `mapa` (lugares, ruta, titulo), `cita` (texto, autor, sello), `dato` (dato, texto, sello), `leccion` (texto, sello), `linea` (marcas, titulo). Sellos CONFIRMADO/TEORÍA/FILTRACIÓN/LECTURA como etiquetas pegadas sobre el papel.

## Clips, fotos y sonido

Clips oficiales a pantalla completa, con grade cálido leve y fibra de papel; máximo 6 s con sonido o mudos como b-roll. Fotos oficiales a color con Ken Burns y borde recortado cuando van en ficha. SFX de papel que desliza o cruje, viento de arena y golpe grave en revelaciones. No quemar subtítulos.
