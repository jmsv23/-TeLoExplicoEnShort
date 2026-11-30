"""Piezas comunes de «Magneto vs Doom».

SPOT = spot oficial de 15 s (TGV, limpio, 1280x530). Tiempos en segundos del spot.
I    = fotogramas fijos (assets/img/lf/mvd/*.jpg)
tag(s, k, at)            sello de estado arriba a la izquierda
tv(s, name, tin, at, dur, box, src)   trozo de video sin audio dentro de una viñeta
clipsc(S, i, ...)        escena del i-ésimo clip CON AUDIO de la sección
still(s, name, f, box, at, kb)        fotograma fijo con ken burns hasta kb
"""
SPOT = "spot-tgv.mp4"
SL = "special-look.mp4"
RET = "the-return.mp4"
I = "lf/mvd/"

ESTADO = {"C": ("CONFIRMADO", "heroe"), "T": ("TEORÍA", "multi"), "L": ("LECTURA", "rojo"),
          "K": ("DATO DE CÓMIC", "doom"), "F": ("FILTRACIÓN", "rojo")}
_n = [0]
FULL = (130, 60, 1660, 934)


def tag(s, k, at, out=None):
    _n[0] += 1
    txt, col = ESTADO[k]
    s.sello(f"tag{_n[0]}", txt, 230, 90, at, color=col, rot=-5, size=42, out=out)
    return s


def tv(s, name, tin, at, dur, box=FULL, src=SPOT, tag_txt="SPOT OFICIAL", frm="R", slam=True, rot=0, pos="50% 50%"):
    l, t, w, h = box
    s.video(name, src, tin, at, dur, l, t, w, h, tag=tag_txt, frm=frm, slam=slam, rot=rot, pos=pos)
    return s


def frame(t, src=SPOT):
    """fotograma completo de la fuente en t → archivo relativo a IMG (cacheado)."""
    import subprocess
    from lib_h import MOTION, IMG
    name = f"f-{src[:-4]}-{t:.2f}.jpg"
    dst = MOTION / IMG / I / name
    if not dst.exists():
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{t:.3f}", "-i", str(MOTION / "assets/video" / src),
                        "-frames:v", "1", "-q:v", "3", str(dst), "-y"], check=True)
    return I + name


def clipsc(S, i, bg="tinta", enter="ink", box=FULL, cap=None, cap_at=0.8, tag_txt="SPOT OFICIAL"):
    c = S.clip(i)
    s = S.scene(c["start"] - 0.3, bg=bg, enter=enter)
    l, t, w, h = box
    d = c["end"] - c["start"]
    src = c["src"]
    s.panel(f"fa{i}", f'<img src="assets/img/{frame(c["in"] + 0.05, src)}" style="width:100%;height:100%;object-fit:cover" />', l, t, w, h, "tinta", 0, s.start + 0.02, "B")
    s.panel(f"fz{i}", f'<img src="assets/img/{frame(c["in"] + d - 0.08, src)}" style="width:100%;height:100%;object-fit:cover" />', l, t, w, h, "tinta", 0, None, "B", sfx=False)
    s.js.append(f'tl.fromTo(q("#{s.id(f"fz{i}")}"), {{ autoAlpha: 0 }}, {{ autoAlpha: 1, duration: 0.01 }}, {s.T(c["end"] - 0.02)});')
    s.video(f"clip{i}", src, c["in"], c["start"], d, l, t, w, h, tag=tag_txt, frm="B", slam=False, bg="transparent")
    if cap:
        s.cap(f"cap{i}", cap, c["start"] + cap_at, left=60, top=60, width=900)
    return s, c


def still(s, name, f, box, at, kb=None, frm="R", label=None, pos="50% 50%", scale=1.12, x=0, y=0, rot=0):
    l, t, w, h = box
    s.img(name, I + f + ".jpg", l, t, w, h, at, frm=frm, pos=pos, label=label, rot=rot)
    if kb:
        s.kenburns(name, at + 0.2, kb, scale=scale, x=x, y=y)
    return s
