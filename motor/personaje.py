"""El Anónimo: el narrador enmascarado del canal (desde el 16-dic-2026) en una burbuja abajo a la izquierda del largo.

Sale solo mientras habla en tres momentos (base/canal/personaje/README.md):
  hook      el primer bloque de voz del video
  anónimos  cada bloque de voz que le habla a la audiencia («anónimos»), por ejemplo la pregunta de debate
  cierre    los bloques de voz de la última sección
No hay sincronización de labios: el «?» de la máscara vibra mientras la voz suena y se pone rojo y crece en los picos.
Las capas (base.png, signo.png y signo-rojo.png) y el pivote del «?» están en base/canal/personaje/.

Se activa con "personaje": true en video.json (./tl nuevo lo pone en los videos con largo) y una pieza lo quita con
"personaje": false. Los shorts nunca lo llevan (cortaría el bucle). "personaje_beats": ["<id de bloque>", …] en la
pieza agrega momentos a mano (ids en build/timeline-<pieza>.json).
"""
import json
import re
import subprocess

import numpy as np

from . import progreso as P
from .proyecto import ROOT
from .voz import dur

DIR = ROOT / "base/canal/personaje"
FPS = 30
ALTO = 0.18        # lado de la burbuja / alto del video
MARGEN = 0.035     # separación de los bordes / alto del video
PIVOTE = (507 / 1024, 475 / 1024)   # centro del «?» en las capas (capas.md)
PICO = 1.12        # escala del «?» rojo
LE_HABLA = re.compile(r"\banónim[oa]s\b", re.I)


def activo(v, pieza):
    p = v.pieza(pieza)
    return p.get("tipo") == "largo" and v.meta.get("personaje", False) and p.get("personaje", True)


def momentos(v, pieza):
    """[(inicio, fin)] en segundos del video: hook, bloques que le hablan a «los anónimos» y cierre."""
    tl = json.loads((v.build / f"timeline-{pieza}.json").read_text())
    vo = [b for b in tl["beats"] if b["type"] == "vo"]
    if not vo:
        return []
    extra = set(v.pieza(pieza).get("personaje_beats", []))
    ultima = tl["sections"][-1]["id"]
    sel = [vo[0]] + [b for b in vo[1:] if LE_HABLA.search(b["text"]) or b["id"] in extra or b["sec"] == ultima]
    tramos = []
    for b in sel:
        a, z = max(0.0, b["start"] - 0.15), b["end"] + 0.35
        if tramos and a - tramos[-1][1] < 1.0:  # dos bloques seguidos: la burbuja no parpadea entre ellos
            tramos[-1][1] = z
        else:
            tramos.append([a, z])
    return [tuple(t) for t in tramos]


def _envolvente(master):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(master), "-ac", "1", "-ar", "8000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32)
    n = 8000 // FPS
    x = x[: len(x) // n * n].reshape(-1, n)
    return 20 * np.log10(np.sqrt((x ** 2).mean(axis=1)) + 1e-9)   # dB por cuadro


def _intervalos(mask, minimo=3, hueco=3):
    """Cuadros activos → [(inicio_s, fin_s)], sin tramos de menos de `minimo` cuadros ni huecos de menos de `hueco`."""
    out = []
    i, n = 0, len(mask)
    while i < n:
        if mask[i]:
            j = i
            while j < n and mask[j]:
                j += 1
            if out and i - out[-1][1] < hueco:
                out[-1][1] = j
            else:
                out.append([i, j])
            i = j
        else:
            i += 1
    return [(a / FPS, b / FPS) for a, b in out if b - a >= minimo]


def _expr(tramos):
    return "+".join(f"between(t,{a:.3f},{b:.3f})" for a, b in tramos) or "0"


def poner(v, pieza, final):
    """Superpone la burbuja de El Anónimo sobre build/render/<pieza>-final.mp4 (antes de la pantalla final)."""
    tramos = momentos(v, pieza)
    if not tramos:
        return
    db = _envolvente(v.build / "audio" / pieza / "master.wav")
    en = np.zeros(len(db), bool)
    for a, z in tramos:
        en[int(a * FPS): int(z * FPS)] = True
    ref = np.percentile(db[en], 95) if en.any() else db.max()
    habla = _intervalos(en & (db > ref - 20))
    picos = _intervalos(en & (db > ref - 1.5), minimo=3, hueco=2)

    w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                                    "-of", "csv=p=0", str(final)], capture_output=True, text=True).stdout.strip().split(","))
    s = round(h * ALTO / 2) * 2
    sr = round(s * PICO / 2) * 2
    dx, dy = round(PIVOTE[0] * (sr - s)), round(PIVOTE[1] * (sr - s))
    x, y = round(h * MARGEN), h - s - round(h * MARGEN)
    # entrada con «pop»: sube 40 px y se asienta en 0.18 s al empezar cada tramo
    pop = "+".join(f"between(t,{a:.3f},{a + 0.18:.3f})*(1-(t-{a:.3f})/0.18)*40" for a, _ in tramos)
    total = dur(final)
    fc = (f"[1:v]scale={s}:{s},format=rgba[b];"
          f"[2:v]scale={s}:{s},format=rgba,rotate=a='({_expr(habla)})*0.07*sin(2*PI*5*t)':c=none[s];"
          f"[3:v]scale={sr}:{sr},format=rgba[r];"
          f"[b][s]overlay=0:0:enable='not({_expr(picos)})'[bs];"
          f"[bs][r]overlay=-{dx}:-{dy}:enable='{_expr(picos)}'[bub];"
          f"[0:v][bub]overlay=x={x}:y='{y}+{pop}':eval=frame:enable='{_expr(tramos)}'[v]")
    script = v.build / "render" / f".{pieza}-personaje.fc"
    script.write_text(fc)
    capa = lambda f: ["-loop", "1", "-framerate", str(FPS), "-t", f"{total:.3f}", "-i", str(DIR / f)]  # noqa: E731
    tmp = final.with_suffix(".anon.mp4")
    P.paso("personaje", round(total * FPS))
    P.ffmpeg(["ffmpeg", "-loglevel", "error", "-y", "-i", str(final), *capa("base.png"), *capa("signo.png"),
              *capa("signo-rojo.png"), "-filter_complex_script", str(script), "-map", "[v]", "-map", "0:a",
              "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-c:a", "copy", "-movflags", "+faststart", str(tmp)])
    tmp.replace(final)
    print(f"  ✓ El Anónimo en {len(tramos)} momentos ({sum(z - a for a, z in tramos):.0f} s): "
          + ", ".join(f"{a:.0f}-{z:.0f}s" for a, z in tramos))
