"""Piezas comunes de «¿Quién es Doctor Doom?» (storytelling por capítulos).

Imágenes: ids de assets/manifest.json (archivo img/<id>.jpg salvo que se indique la extensión).
Fuentes de video (assets/video/*.mp4): RET = The Return (Comic-Con, Doomsday), SPOT = spot «I am Doom», RIV = tráiler de Rivals.
tag(s, k, at)                  sello de veracidad arriba a la izquierda
cap_anio(S, s, anio, titulo)   tarjeta de capítulo: el año enorme + el título (sustituye al contador de datos)
still(s, name, id, box, at, kb)  imagen con ken burns hasta kb
tv(s, name, tin, at, dur, box, src)  trozo de video sin audio en una viñeta
clipsc(S, i, …)                escena del i-ésimo clip CON AUDIO de la sección
"""
RET = "the-return.mp4"
SPOT = "spot-tgv.mp4"
RIV = "rivals-s12-doom.mp4"
I = "fr/"

ESTADO = {"C": ("CONFIRMADO", "heroe"), "T": ("TEORÍA", "multi"), "L": ("LECTURA", "rojo"),
          "K": ("EN LOS CÓMICS", "doom"), "F": ("FILTRACIÓN", "rojo")}
_n = [0]
FULL = (130, 60, 1660, 934)
EXT = {"foto-lee-kirby": ".jpeg", "doomsday-logo": ".png", "doom-recorte": ".png", "reed-recorte": ".png", "strange-recorte": ".png"}


def f(i):
    return i + EXT.get(i, ".jpg")


def tag(s, k, at, out=None):
    _n[0] += 1
    txt, col = ESTADO[k]
    s.sello(f"tag{_n[0]}", txt, 250, 90, at, color=col, rot=-5, size=42, out=out)
    return s


def cap_anio(S, anio, titulo, at=None, bg="tinta", n=None):
    """Tarjeta de capítulo: año gigante con misregistro + título en cinta. Devuelve la escena."""
    at = S.t0 if at is None else at
    s = S.scene(at, bg=bg, enter="halftone", color="doom" if bg == "doom" else None) if bg == "doom" else S.scene(at, bg=bg, enter="halftone")
    s.speed("spa", at + 0.02, mode="radial", dur=0.6)
    s.text("anio", anio, "ttl", "amarillo", 960, 470, at + 0.05, size=330, rot=-5, misreg=True, zoom=True)
    s.cinta("tit", titulo.upper(), color="rojo", top=700, rot=-4, at=at + 0.35, left=-60)
    if n:
        s.text("capn", f"CAPÍTULO {n}", "kw", "papel", 960, 180, at + 0.2, size=70, rot=-3)
    s.sfx("pageflip", at, -4)
    return s


def still(s, name, iid, box, at, kb=None, frm="R", label=None, pos="50% 50%", scale=1.12, x=0, y=0, rot=0):
    l, t, w, h = box
    s.img(name, f(iid), l, t, w, h, at, frm=frm, pos=pos, label=label, rot=rot)
    if kb:
        s.kenburns(name, at + 0.2, kb, scale=scale, x=x, y=y)
    return s


def tv(s, name, tin, at, dur, box=FULL, src=RET, tag_txt="OFICIAL", frm="R", slam=True, rot=0, pos="50% 50%"):
    l, t, w, h = box
    s.video(name, src, tin, at, dur, l, t, w, h, tag=tag_txt, frm=frm, slam=slam, rot=rot, pos=pos)
    return s


def frame(t, src):
    """fotograma completo de la fuente en t → archivo relativo a IMG (cacheado)."""
    import subprocess
    from lib_h import MOTION, IMG
    name = f"f-{src[:-4]}-{t:.2f}.jpg"
    dst = MOTION / IMG / I / name
    dst.parent.mkdir(parents=True, exist_ok=True)
    if not dst.exists():
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{t:.3f}", "-i", str(MOTION / "assets/video" / src),
                        "-frames:v", "1", "-q:v", "3", str(dst), "-y"], check=True)
    return I + name


def clipsc(S, i, bg="tinta", enter="ink", box=FULL, cap=None, cap_at=0.8, tag_txt="OFICIAL"):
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
