"""Kit de escenas del tráiler de Beyond the Spider-Verse. NO EDITAR desde las secciones.

toma(s, nombre, id, hasta, ...)  toma muda del catálogo (assets/CATALOGO.md), elegida por id.
    Si la toma dura menos que el plano, congela su último cuadro con zoom lento: nunca deja hueco negro.
clipsc(S, i, ...)                escena con sonido: el i-ésimo [clip: id] de la sección en el guion.
tag(s, "C"|"T"|"L", at)          sello CONFIRMADO / TEORÍA / LECTURA arriba a la izquierda.
"""
import json
import subprocess

FULL = (0, 0, 1920, 1080)
PANEL = (110, 60, 1700, 956)
ESTADO = {"C": ("CONFIRMADO", "heroe"), "T": ("TEORÍA", "multi"), "L": ("LECTURA", "rojo")}
# tomas oscuras: filtro css por id
LUZ = {"tumba": 1.9, "aaron-tumba": 1.6, "aaron-rojo": 1.9, "vacio-hilo": 2.2, "vacio-emblema": 1.3, "glitch": 1.5, "cocina": 1.6,
       "dos-miles": 1.6, "mural-2": 1.7, "mural-zoom": 1.35, "mural-vuelo": 1.4, "ax-mural": 1.4, "ax-otro": 1.4, "ax-atado": 1.6,
       "ax-frente": 1.4, "ax-aaron": 1.4, "miles-confiado": 1.5, "miles-perfil": 1.4, "otro-piensa": 1.3, "otro-parado": 1.5,
       "miles-azotea": 1.3, "descarga": 1.3, "azotea-trato": 1.25, "jeff-puente": 1.2, "otro-cara": 1.2, "miles-atado": 1.2}
_n = [0]


def _base():
    from lib_h import MOTION
    return MOTION / "assets"


def largo_toma(tid):
    f = _base() / f"video/cortes/{tid}.mp4"
    if not f.exists():
        raise SystemExit(f"toma inexistente: {tid} (ver assets/CATALOGO.md)")
    return float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=duration", "-of", "csv=p=0", str(f)],
                                capture_output=True, text=True, check=True).stdout.strip().strip(","))


def cuadro(src, t, nombre):
    """fotograma de assets/video/<src> en t → ruta relativa a assets/img (en caché)"""
    f, dst = _base() / "video" / src, _base() / "img/fr" / f"{nombre}.jpg"
    if not dst.exists() or dst.stat().st_mtime < f.stat().st_mtime:
        dst.parent.mkdir(parents=True, exist_ok=True)
        tmp = dst.with_suffix(f".{__import__('os').getpid()}.jpg")
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{max(0, t):.3f}", "-i", str(f), "-frames:v", "1", "-q:v", "2", str(tmp)], check=True)
        tmp.replace(dst)
    return f"fr/{nombre}.jpg"


def _luz(s, name, tid, luz):
    b = luz or LUZ.get(tid)
    if b:
        s.raw(f"<style>#{s.id(name)} img,#{s.id(name)} video{{filter:brightness({b})}}</style>")


def _aparece(s, name, at):
    if at > s.start + 0.03:
        s.code(f'tl.fromTo(q("#{s.id(name)}"), {{ autoAlpha: 0 }}, {{ autoAlpha: 1, duration: 0.01 }}, {s.T(at - 0.02)});')


def toma(s, name, tid, hasta, at=None, box=FULL, pos="50% 50%", rot=0, zoom=1.08, x=0, y=0, luz=None, label=None):
    """toma muda `tid` desde `at` (por defecto, el inicio de la escena) hasta `hasta` (segundos absolutos)."""
    at = s.start if at is None else at
    l, t, w, h = box
    d, total = largo_toma(tid), max(0.2, hasta - at + 0.15)
    s.img(name + "z", cuadro(f"cortes/{tid}.mp4", d - 0.1, f"{tid}-fin"), l, t, w, h, None, pos=pos, rot=rot, label=label)
    _aparece(s, name + "z", at)
    _luz(s, name + "z", tid, luz)
    s.video(name, f"cortes/{tid}.mp4", 0, at, min(total, d - 0.07), l, t, w, h, pos=pos, rot=rot, slam=False, out=False, bg="transparent", tag=label)
    _luz(s, name, tid, luz)
    for n in (name + "z", name):
        s.code(f'tl.fromTo(q("#{s.id(n)}"), {{ scale: 1, x: 0, y: 0 }}, {{ scale: {zoom}, x: {x}, y: {y}, duration: {total:.3f}, ease: "none", immediateRender: false }}, {s.T(at)});')
    return s


def foto(s, name, tid, box, at, frm="B", t=None, rot=0, label=None, pos="50% 50%", luz=None, kb=None):
    """fotograma fijo de una toma como viñeta que entra volando en `at`. t = segundo dentro de la toma (por defecto, la mitad)."""
    t = largo_toma(tid) / 2 if t is None else t
    l, tp, w, h = box
    s.img(name, cuadro(f"cortes/{tid}.mp4", t, f"{tid}-{t:.2f}"), l, tp, w, h, at, frm=frm, pos=pos, rot=rot, label=label)
    _luz(s, name, tid, luz)
    if kb:
        s.kenburns(name, at + 0.35, kb, scale=1.06)
    return s


def tag(s, k, at, out=None, x=270, y=110):
    _n[0] += 1
    txt, col = ESTADO[k]
    s.sello(f"tag{_n[0]}", txt, x, y, at, color=col, rot=-5, size=46, out=out)
    return s


def clipsc(S, i=0, bg="tinta", enter="cut", box=PANEL, pos="50% 50%", etiqueta="TRÁILER OFICIAL", cap=None, luz=None):
    """escena con sonido. Devuelve (s, clip); clip["start"] y clip["end"] son segundos absolutos."""
    c = S.clip(i)
    s = S.scene(c["start"] - 0.12, bg=bg, enter=enter)
    l, t, w, h = box
    src = f"cortes/{c['clip']}.mp4"
    s.img(f"fa{i}", cuadro(src, 0.3 if c["clip"] != "familia" else 1.6, f"{c['clip']}-ini"), l, t, w, h, None, pos=pos)
    fin = {"trato": 7.5, "trato-corto": 4.1}.get(c["clip"], c["end"] - c["start"] - 0.15)
    s.img(f"fb{i}", cuadro(src, fin, f"{c['clip']}-sale"), l, t, w, h, None, pos=pos)  # al acabar el clip queda su último cuadro
    _aparece(s, f"fb{i}", c["start"] + 0.5)
    s.video(f"clip{i}", src, 0, c["start"], c["end"] - c["start"], l, t, w, h, tag=etiqueta, slam=False, pos=pos, out=False, bg="transparent")
    if luz:
        s.raw(f"<style>#{s.id(f'clip{i}')} video,#{s.id(f'fa{i}')} img,#{s.id(f'fb{i}')} img{{filter:brightness({luz})}}</style>")
    if cap:
        s.cap(f"cap{i}", cap, c["start"] + 0.3, left=60, top=60, width=900)
    return s, c
