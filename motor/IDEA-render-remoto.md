# Idea a futuro: render remoto en otra máquina

> Estado: **idea, no implementada** (2-dic-2026). Objetivo: cuando esta máquina esté ocupada, mandar los renders (drafts y finales) a otra computadora de la red, igual que se hace con Voicebox.

## Por qué es viable

- `./tl build` deja cada pieza como carpeta **autosuficiente** en `build/hf-<pieza>/`: `index.html`, imágenes, clips, fuentes y `audio/master.wav`, todo con rutas relativas (verificado: ningún `index.html` apunta fuera de su carpeta).
- La máquina remota **no necesita el repo, los estilos ni Python**. Solo recibe la carpeta, corre HyperFrames y devuelve el mp4.
- Lo pesado es solo `npx_render()` en `motor/render.py`. El build, la mezcla, los créditos (`creditos` / `credito_short`) y el concat de partes siguen siendo locales con ffmpeg.
- HyperFrames no tiene servidor (a diferencia de Voicebox). Por eso el transporte es **SSH + rsync**, no HTTP.

## Requisitos de la máquina remota

| Qué | Detalle |
|---|---|
| SO | Linux (o WSL2 en Windows) |
| Node.js | 22.x (local: v22.12.0) |
| HyperFrames | la versión de `config.json → hyperframes` (hoy 0.9.70). Precalentar: `npx --yes hyperframes@0.9.70 --version` |
| Chrome headless | HyperFrames baja `chrome-headless-shell` a su caché (~1 GB). Hacer un render de prueba allá para que se descargue. Usar `HYPERFRAMES_CACHE_DIR` privado (700), igual que aquí |
| ffmpeg | lo usa HyperFrames para codificar |
| SSH + rsync | llave sin contraseña: `ssh-copy-id usuario@<ip>`; rsync en ambas máquinas |
| Disco | unos GB libres (un `hf-largo` pesa ~200 MB) |
| Red | cable de preferencia: 200 MB tardan segundos por gigabit, 30 s o más por WiFi |
| CPU/RAM | más núcleos = más `workers` (aquí `workers: 2`) |

## Diseño propuesto (mismo patrón que Voicebox)

`config.json`:

```json
"render": {
  "remoto": "usuario@192.168.0.52",
  "dir_remoto": "~/tl-render",
  "workers_remoto": 6,
  "probe_s": 3
}
```

Flujo de `npx_render(hf, out, workers, draft)`:

1. **Probe:** `ssh -o ConnectTimeout=3 -o BatchMode=yes <remoto> true`. Si falla, se renderiza local (como el respaldo `voicebox.url_local`).
2. **Subir:** `rsync -a --delete build/hf-<pieza>/ <remoto>:<dir_remoto>/<video>/hf-<pieza>/`. Es incremental, así que un re-render tras cambiar el guion casi no transfiere nada.
3. **Render:** `ssh <remoto> "cd … && HYPERFRAMES_CACHE_DIR=… npx --yes hyperframes@<ver> render -o out.mp4 --skill hyperframes --workers N [--quality draft]"`.
4. **Bajar:** `rsync <remoto>:…/out.mp4 build/render/<nombre>.mp4`, verificar que existe y su duración, y seguir con la mezcla local.
5. Errores: devolver el final de stdout/stderr remoto en `die()`, igual que hoy.

Controles:

- `RENDER_HOST=usuario@ip` fija el host y desactiva el respaldo. `RENDER_HOST=local` fuerza el render local (análogo a `VOICEBOX_URL`).
- `./tl render … --local` para forzar el render aquí desde la CLI.
- `lint()` (QA) puede seguir local, porque es ligero.

## Fase 2 (opcional)

- **Partes en paralelo:** los largos por partes (`hf-largo-p0`, `-p1`…) se reparten entre local y remoto y luego se unen con el concat actual.
- **Tarjeta de créditos** (`base/canal/creditos/`): se renderiza una vez y queda cacheada en local, así que no hace falta mandarla.
- Si un día hay varias máquinas o una cola de trabajos, valdría la pena un worker HTTP propio en vez de SSH.

## Pendiente para implementar

- Usuario e IP de la máquina remota (¿la misma `192.168.0.52` de Voicebox?).
- Documentarlo en `AGENTS.md → Cosas que no se ven en el código` cuando exista.
