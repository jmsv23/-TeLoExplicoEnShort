# Mejora: mod para monitorear el progreso de los renders

**Estado:** implementada (15-dic-2026): `motor/progreso.py` y el mod `skills/progreso-render/`. El panel se abre solo al empezar un render; `/renders` lo abre a mano.
**Esfuerzo estimado:** ~1 hora.

## Problema

`./tl render` solo imprime una línea al terminar cada paso, por ejemplo «✓ short-01-video.draft.mp4». Mientras renderiza no se sabe:

- en qué cuadro va;
- cuánto falta;
- qué pieza o paso sigue en la cola (short → largo → final).

Un render del largo tarda varios minutos y la única forma de seguirlo es esperar.

## Propuesta

### 1. El motor reporta el progreso (`motor/`)

`./tl render` escribe y actualiza `build/render/.progreso.json`:

```json
{
  "video": "025-2026-12-dune-1-y-2-resumen",
  "pieza": "largo",
  "modo": "draft",
  "paso": "video",
  "cola": ["short-01", "largo"],
  "cuadros": 12750,
  "total": 21249,
  "pct": 60.0,
  "eta_s": 240,
  "inicio": "2026-12-14T18:40:00",
  "actualizado": "2026-12-14T18:44:10"
}
```

- `paso`: `video` (HyperFrames), `mezcla` (voz + música + SFX), `credito` o `pantalla-final`.
- `cuadros` sale de la salida de HyperFrames o del conteo de cuadros en la carpeta temporal `build/render/work-*`.
- `total` = duración × fps.
- `eta_s` se calcula con la velocidad media desde `inicio`.
- Al terminar: `paso: "listo"`. Si falla: `paso: "error"` con el mensaje.
- Son unas 30-40 líneas, sobre todo en la función de render del motor.

### 2. Mod de Claude Code (skill `plugin-authoring`)

El mod lee `.progreso.json` del video activo y lo muestra:

- **Barra de estado:** `🎬 largo · video 60 % · ~4 min`.
- **Panel opcional** junto al chat que se actualiza solo. Muestra la cola completa (short, largo, final) con el estado de cada pieza; sirve cuando hay varios renders seguidos.
- Si no hay ningún render en curso, el mod no muestra nada.

### 3. Uso por el agente

El agente también puede leer `.progreso.json` para responder «¿cómo va el render?» sin abrir la salida del proceso.

## Criterios de aceptación

- Durante `./tl render`, `.progreso.json` se actualiza al menos cada 2 s.
- La barra de estado muestra pieza, paso, porcentaje y tiempo restante, y desaparece al terminar.
- Un render que falla queda marcado como error en la barra.
- No cambia nada en los videos producidos; el archivo de progreso no entra en git porque ya vive en `build/`.
