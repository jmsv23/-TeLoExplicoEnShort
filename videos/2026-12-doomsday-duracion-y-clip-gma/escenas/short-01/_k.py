"""Helpers verticales (1080x1920) de los dos shorts. short-02 importa este módulo.

Fuentes en assets/video (tiempos en s):
  GMA = clip-gma (oficial, 48.6 s, oscuro: se aclara con BRI)
     0-5 X-Men en el balcón (lejos) · 6-7 portal redondo · 8-11 Cíclope, Gambito, Bestia, Mística (grupo)
     12-14 Cíclope/Gambito/Bestia · 15-17 Shang-Chi en la mansión (fondo «falso») · 18-20 Shang-Chi y Yelena en el portal
     21 Yelena · 22 Rondador «Boo!» (oscuro) · 23 Yelena · 28-32 Bestia · 33-35 Gambito · 36/38-39 Yelena
     40 Gambito y Rondador · 41-44 Shang-Chi y Sam (Cap) · 45+ logo
  TS = thor-steve (oficial) · 4-6 Thor de cuerpo entero · 7-10 Steve · 11-12 Thor perfil · 32-33 Thor habla
  TT = thor-teaser · 39-56 Thor en el bosque (cara, plegaria)
  FT = final-trailer (2.39:1) · 84-85 Doom encapuchado (verde) · 97-100 Thor rayos y máscara de Doom · 137-139 Doom en la batalla
  DYW = dyw-trailer · 35 Wolverine
"""
GMA = "clip-gma.mp4"
TS = "thor-steve.mp4"
TT = "thor-teaser.mp4"
FT = "final-trailer.mp4"
DYW = "dyw-trailer.mp4"

ESTADO = {"C": ("CONFIRMADO", "heroe"), "T": ("TEORÍA", "multi"), "L": ("LECTURA", "rojo"),
          "F": ("FILTRACIÓN", "rojo"), "R": ("REACCIÓN DEL PÚBLICO", "rojo")}
_n = [0]
BOX = (0, 560, 1080, 800)
BIG = (0, 420, 1080, 1080)
FULL = (0, 0, 1080, 1920)
BRI = "brightness(1.45) contrast(1.08) saturate(1.1)"
TAGS = {GMA: "CLIP OFICIAL", TT: "TEASER OFICIAL", TS: "CLIP OFICIAL"}


def tag(s, k, at, out=None):
    _n[0] += 1
    txt, col = ESTADO[k]
    s.sello(f"tag{_n[0]}", txt, 300 if k == "R" else 250, 330, at, color=col, rot=-5, size=46, out=out)
    return s


def frame(src, t, bri=False):
    import subprocess
    from lib_h import MOTION, IMG
    name = f"fr/{src.replace('.mp4', '')}-{t:.2f}{'-b' if bri else ''}.jpg"
    dst = MOTION / IMG / name
    if not dst.exists():
        dst.parent.mkdir(parents=True, exist_ok=True)
        vf = "eq=brightness=0.08:contrast=1.12:saturation=1.1:gamma=1.25" if bri else "null"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{t:.3f}", "-i", str(MOTION / "assets/video" / src),
                        "-frames:v", "1", "-vf", vf, "-q:v", "3", str(dst), "-y"], check=True)
    return name


def _bri(s, name, src):
    if src == GMA:
        s.raw(f'<style>#{s.id(name)} video, #{s.id(name)}-v{{filter:{BRI}}}</style>')


def tv(s, name, src, tin, at, dur, box=BIG, pos="50% 50%", frm="B"):
    """trozo de video sin audio (vivo desde el primer cuadro si at es el inicio de la escena)."""
    l, t, w, h = box
    s.video(name, src, tin, at, dur, l, t, w, h, frm=frm, slam=False, pos=pos, bg="transparent")
    _bri(s, name, src)
    return s


def fz(s, name, src, t, box=BIG, at=None, kb=None, pos="50% 50%", scale=1.12, x=0, y=0, frm="B", rot=0, label=None):
    """fotograma fijo con ken burns (los del clip de GMA salen aclarados)."""
    l, tp, w, h = box
    s.img(name, frame(src, t, bri=(src == GMA)), l, tp, w, h, at, frm=frm, pos=pos, rot=rot, label=label)
    if kb:
        s.kenburns(name, (at or s.start) + 0.05, kb, scale=scale, x=x, y=y)
    return s


def still(s, name, i, box, at, kb=None, frm="R", label=None, pos="50% 50%", scale=1.12, x=0, y=0, rot=0):
    l, t, w, h = box
    s.img(name, i + ".jpg", l, t, w, h, at, frm=frm, pos=pos, label=label, rot=rot)
    if kb:
        s.kenburns(name, at + 0.2, kb, scale=scale, x=x, y=y)
    return s


def clipsc(S, i, bg="tinta", enter="cut", box=BIG):
    """clip con audio en vertical: banda central grande, con fotogramas congelados detrás (sin negros)."""
    c = S.clip(i)
    s = S.scene(c["start"] - 0.25, bg=bg, enter=enter)
    l, t, w, h = box
    d = c["end"] - c["start"]
    bri = c["src"] == GMA
    for k, (ft, at) in enumerate([(c["in"] + 0.05, s.start + 0.02), (c["in"] + d - 0.08, None)]):
        s.panel(f"f{k}{i}", f'<img src="assets/img/{frame(c["src"], ft, bri)}" style="width:100%;height:100%;object-fit:cover" />', l, t, w, h, "tinta", 0, at, "B", sfx=False)
    s.js.append(f'tl.fromTo(q("#{s.id(f"f1{i}")}"), {{ autoAlpha: 0 }}, {{ autoAlpha: 1, duration: 0.01 }}, {s.T(c["end"] - 0.02)});')
    s.video(f"clip{i}", c["src"], c["in"], c["start"], d, l, t, w, h, tag=TAGS.get(c["src"]), frm="B", slam=False, bg="transparent")
    _bri(s, f"clip{i}", c["src"])
    return s, c
