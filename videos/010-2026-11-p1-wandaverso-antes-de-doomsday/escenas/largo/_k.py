"""Piezas comunes del largo p1 (Wandaverso antes de Doomsday), 16:9.

img(id)                 ruta de una imagen del manifiesto (assets/img/<id>.jpg; las reusadas viven en re/)
tag(s, k, at)           sello de veracidad arriba a la izquierda (C/T/L/F/K)
still(s, name, id, box, at, kb=…)   imagen con ken burns hasta kb
vid(s, name, fuente, tin, at, dur, box)  trozo mudo de una fuente oficial dentro de una viñeta
clipsc(S, i, …)         escena del i-ésimo clip CON AUDIO de la sección, casi a pantalla completa
frame(fuente, t)        fotograma fijo de una fuente (cacheado en assets/img/fr/)
"""
ESTADO = {"C": ("CONFIRMADO", "heroe"), "T": ("TEORÍA", "multi"), "L": ("LECTURA", "rojo"),
          "K": ("EN LOS CÓMICS", "doom"), "F": ("FILTRACIÓN", "rojo")}
_n = [0]
FULL = (130, 60, 1660, 934)
TAGS = {"vq-poscreditos-limpio.mp4": "ESCENA POSCRÉDITOS · VISIONQUEST", "wv-grief.mp4": "WANDAVISION",
        "mom-trailer.mp4": "MULTIVERSE OF MADNESS", "agatha-trailer.mp4": "AGATHA ALL ALONG",
        "vq-i-lost-wanda.mp4": "VISIONQUEST", "vq-trailer.mp4": "VISIONQUEST", "vq-ep8-clip.mp4": "VISIONQUEST · EP. 8"}


def capw(txt):
    """ancho de la caja .cap para que el texto (48 px, sin salto) no quede recortado."""
    return min(1800, 90 + int(len(txt) * 27.5))


def img(i):
    return i + ".jpg"


def tag(s, k, at, out=None):
    _n[0] += 1
    txt, col = ESTADO[k]
    s.sello(f"tag{_n[0]}", txt, 260, 90, at, color=col, rot=-5, size=42, out=out)
    return s


def still(s, name, i, box, at, kb=None, frm="R", label=None, pos="50% 50%", scale=1.12, x=0, y=0, rot=0):
    l, t, w, h = box
    s.img(name, img(i), l, t, w, h, at, frm=frm, pos=pos, label=label, rot=rot)
    if kb:
        s.kenburns(name, at + 0.2, kb, scale=scale, x=x, y=y)
    return s


def vid(s, name, fuente, tin, at, dur, box=FULL, tag_txt=None, frm="R", slam=False, rot=0, pos="50% 50%"):
    l, t, w, h = box
    s.video(name, fuente + ".mp4", tin, at, dur, l, t, w, h, tag=tag_txt, frm=frm, slam=slam, rot=rot, pos=pos)
    return s


def frame(src, t):
    """fotograma completo de assets/video/<src> en t → ruta relativa a IMG (cacheado)."""
    import subprocess
    from lib_h import MOTION, IMG
    name = f"fr/{src.replace('.mp4', '')}-{t:.2f}.jpg"
    dst = MOTION / IMG / name
    if not dst.exists():
        dst.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{t:.3f}", "-i", str(MOTION / "assets/video" / src),
                        "-frames:v", "1", "-q:v", "3", str(dst), "-y"], check=True)
    return name


def clipsc(S, i, bg="tinta", enter="ink", box=FULL, cap=None, cap_at=0.8):
    """escena del clip i con audio; detrás van el primer y último fotograma congelados (sin huecos negros)."""
    c = S.clip(i)
    s = S.scene(c["start"] - 0.3, bg=bg, enter=enter)
    l, t, w, h = box
    d = c["end"] - c["start"]
    s.panel(f"fa{i}", f'<img src="assets/img/{frame(c["src"], c["in"] + 0.05)}" style="width:100%;height:100%;object-fit:cover" />', l, t, w, h, "tinta", 0, s.start + 0.02, "B")
    s.panel(f"fz{i}", f'<img src="assets/img/{frame(c["src"], c["in"] + d - 0.08)}" style="width:100%;height:100%;object-fit:cover" />', l, t, w, h, "tinta", 0, None, "B", sfx=False)
    s.js.append(f'tl.fromTo(q("#{s.id(f"fz{i}")}"), {{ autoAlpha: 0 }}, {{ autoAlpha: 1, duration: 0.01 }}, {s.T(c["end"] - 0.02)});')
    s.video(f"clip{i}", c["src"], c["in"], c["start"], d, l, t, w, h, tag=TAGS.get(c["src"], "MARVEL STUDIOS"), frm="B", slam=False, bg="transparent")
    if cap:
        s.cap(f"cap{i}", cap, c["start"] + cap_at, left=60, top=60, width=capw(cap))
    return s, c
