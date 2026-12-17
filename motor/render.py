"""Render con HyperFrames (entero o por partes), hoja de contacto a 1 fps y ensamblado del final.

Los largos se pueden renderizar por partes (piezas[].partes en video.json = secciones por parte): cada parte
es su propio proyecto hf-<pieza>-p<a>, se renderiza aparte y se une sin recodificar.
"""
import json
import math
import os
import re
import subprocess
from collections import deque
from pathlib import Path

from . import build as B
from . import personaje
from . import progreso as P
from .mezcla import mezclar
from .proyecto import CONFIG, ROOT, die
from .voz import dur


def npx_render(hf, out, workers=None, draft=False, base=0, total=None):
    """Renderiza un proyecto HyperFrames y devuelve sus cuadros. Reporta el avance a motor/progreso.py; en un render por
    partes, `base` son los cuadros de las partes ya hechas y `total` los de la pieza entera."""
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["npx", "--yes", f"hyperframes@{CONFIG['hyperframes']}", "render", "-o", str(out), "--skill", "hyperframes",
           "--workers", str(workers or CONFIG["workers"])]
    if draft:
        cmd += ["--quality", "draft"]
    log, n = deque(maxlen=200), 0
    with subprocess.Popen(cmd, cwd=hf, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace") as p:
        try:
            for linea in p.stdout:
                if linea.startswith("@hf-progress "):  # {"code":"capture","done":223,"total":300,"pct":66}
                    m = re.search(r'"code":"capture".*?"done":(\d+),"total":(\d+)', linea)
                    if m:
                        n = int(m[2])
                        P.avance(base + int(m[1]), total or n)
                elif not re.match(r"\s*[█░]", linea):  # la barra de HyperFrames no aporta al mensaje de error
                    log.append(linea)
        except BaseException:
            p.kill()
            raise
    if p.returncode or not out.exists():
        die(f"render falló en {hf.name}:\n{''.join(log)[-2500:]}")
    print(f"  ✓ {out.name} ({dur(out):.1f} s)")
    return n


def lint(hf):
    r = subprocess.run(["npx", "--yes", f"hyperframes@{CONFIG['hyperframes']}", "lint"], cwd=hf, capture_output=True, text=True)
    txt = (r.stdout + r.stderr).strip()
    return r.returncode == 0, txt[-1500:]


def render(v, pieza, workers=None, draft=False):
    """build + render (+ partes) + mezcla → build/render/<pieza>-final.mp4"""
    rd = v.build / "render"
    mudo = rd / f"{pieza}-video{'.draft' if draft else ''}.mp4"
    k = v.pieza(pieza).get("partes")
    master = v.build / "audio" / pieza / "master.wav"
    total = round(dur(master) * CONFIG["fps"]) if master.exists() else None
    P.pieza(pieza, total)
    hf, n = B.build(v, pieza)
    E = B.cargar_estilo(v, pieza, hf)
    propio = hasattr(E, "build_pieza")
    if propio:  # motor propio: n = nº de partes del estilo; "partes": true en la pieza → render por partes
        rangos = list(range(n)) if k and n > 1 else []
    else:
        rangos = [(a, min(a + k, n)) for a in range(0, n, k)] if k and n > k else []
    if rangos:
        trozos, base = [], 0
        for r in rangos:
            hfp, _ = B.build(v, pieza, r)
            out = rd / f"{pieza}-p{r[0] if isinstance(r, tuple) else r}.mp4"
            base += npx_render(hfp, out, workers, draft, base, total)
            trozos.append(out)
        lst = rd / f".{pieza}-partes.txt"
        lst.write_text("".join(f"file '{p.resolve()}'\n" for p in trozos))
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(mudo)],
                       check=True)
    else:
        npx_render(hf, mudo, workers, draft)
    final = rd / f"{pieza}-final{'.draft' if draft else ''}.mp4"
    P.paso("mezcla", total)
    if propio and hasattr(E, "mezclar"):
        E.mezclar(v, pieza, mudo, final)
    else:
        mezclar(v, pieza, E, mudo, final)
    if personaje.activo(v, pieza):
        personaje.poner(v, pieza, final)
    if v.pieza(pieza).get("creditos", True):
        if v.pieza(pieza).get("tipo") == "largo":
            pantalla_final(final)
        else:
            credito_short(final)
    return final


FINAL = ROOT / "base/canal/pantalla-final"


def credito_short(final):
    """Shorts: sin pantalla final (cortaría el bucle y la viralidad). Solo un texto chico arriba al centro, todo el video."""
    font = FINAL / "assets/BricolageGrotesque.ttf"
    txt = "Te Lo Explico en Short · Producido por Horizonte Studio"
    vf = (f"drawtext=fontfile='{font}':text='{txt}':fontsize=27:fontcolor=0xF2F0E8@0.92:"
          "x=(w-text_w)/2:y=18:shadowcolor=0x171715@0.85:shadowx=2:shadowy=2:box=1:boxcolor=0x171715@0.35:boxborderw=8")
    tmp = final.with_suffix(".cred.mp4")
    P.paso("credito", round(dur(final) * CONFIG["fps"]))
    P.ffmpeg(["ffmpeg", "-loglevel", "error", "-y", "-i", str(final), "-vf", vf, "-c:v", "libx264", "-preset", "medium",
                    "-crf", "18", "-c:a", "copy", "-movflags", "+faststart", str(tmp)])
    tmp.replace(final)
    print("  ✓ crédito «Producido por Horizonte Studio» arriba al centro")


def pantalla_final(final):
    """Regla del canal (2-dic-2026): cada largo cierra con la pantalla final del canal (base/canal/pantalla-final, 14 s desde el 16-dic-2026):
    zona para el video recomendado y la suscripción (elementos de pantalla final de YouTube), voz de El Anónimo
    («Soy El Anónimo… Suscríbete y únete a los anónimos… aquí te dejo otro video…») y, discreto, «Producido por horizonte.studio · enlace en la
    descripción». Se renderiza una vez (se rehace si cambia index.html) y se pega al final, normalizada al loudness del canal."""
    card = FINAL / "pantalla-final.mp4"
    P.paso("pantalla-final")
    if not card.exists() or card.stat().st_mtime < (FINAL / "index.html").stat().st_mtime:
        npx_render(FINAL, card)
    ln = CONFIG["loudness"]
    tmp = final.with_suffix(".cred.mp4")
    fc = ("[0:v]fps=30,scale=1920:1080,setsar=1,format=yuv420p[v0];[1:v]fps=30,scale=1920:1080,setsar=1,format=yuv420p[v1];"
          "[0:a]aresample=48000,aformat=channel_layouts=stereo[a0];"
          f"[1:a]loudnorm=I={ln['I']}:TP={ln['TP']}:LRA={ln['LRA']},aresample=48000,aformat=channel_layouts=stereo[a1];"
          "[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]")
    P.paso("pantalla-final", round((dur(final) + dur(card)) * 30))
    P.ffmpeg(["ffmpeg", "-loglevel", "error", "-y", "-i", str(final), "-i", str(card), "-filter_complex", fc,
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-c:a", "aac",
                    "-b:a", "192k", "-movflags", "+faststart", str(tmp)])
    tmp.replace(final)
    print(f"  ✓ pantalla final del canal ({dur(final):.1f} s)")


def hoja(video, salida, cada=1.0, ancho=320, cols=10):
    """Hoja de contacto: 1 frame cada `cada` s (por defecto 1 fps, el máximo que usamos para revisar)."""
    d = dur(video)
    n = max(1, int(d / cada))
    filas = math.ceil(n / cols)
    salida.parent.mkdir(parents=True, exist_ok=True)
    vf = (f"fps=1/{cada},scale={ancho}:-2,drawtext=text='%{{pts\\:hms}}':x=6:y=6:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.6,"
          f"tile={cols}x{filas}")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(video), "-vf", vf, "-frames:v", "1", "-q:v", "4", str(salida)],
                   check=True)
    print(f"✓ hoja {salida.relative_to(ROOT)} ({n} frames)")
    return salida


def loudness(video):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(video), "-af", "loudnorm=print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    j = r.stderr[r.stderr.rfind("{"):r.stderr.rfind("}") + 1]
    try:
        x = json.loads(j)
        return float(x["input_i"]), float(x["input_tp"])
    except (ValueError, KeyError):
        return None, None


# HyperFrames no corre desde un ~/.cache escribible por el grupo: caché privada (700) definida en config.json
_cache = Path(CONFIG.get("hyperframes_cache", "~/.local/share/hyperframes-cache")).expanduser()
_cache.mkdir(parents=True, exist_ok=True)
_cache.chmod(0o700)
os.environ.setdefault("HYPERFRAMES_CACHE_DIR", str(_cache))
