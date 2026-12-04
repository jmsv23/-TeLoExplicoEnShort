"""Piezas comunes de «Lo que revelaron los TV spots de Doomsday».

Experimento: más imagen real (fotogramas de los spots a pantalla grande), el cómic queda de acento.

Fuentes en assets/video (tiempos en s):
  VUELA = spot-steve-vuela (subs turcos + logo; se recorta con CROP)
     1 Magneto · 2-4 Doom energía verde · 7-8 ojos de Doom · 10 Thor azul · 11-12 rayo y figura encapuchada
     17-21 casa de Steve / hijo · 23 los Vengadores · 26 «¿puedes volar?» · 27-28 rayo azul
     30-32 Antorcha Humana · 35-36 Steve y Peggy · 37 hijo · 38-38.6 la tumba (antorchas) + rayo · 39 Thor puerta redonda
     40 «hace lo que hay que hacer» · 41 ciudad con Steve y Thor
  M31 = spot-marvel-31 (oficial, limpio)
     0.5 Thor con Mjolnir · 1.5 Steve y Thor (cuarto redondo) · 2.5 Steve · 4.5 Doom levanta Centinelas · 5.5 armadura
     8.5 Steve sonríe · 10.5 Cuatro Fantásticos · 13.5 Thor · 14.5 rayo de Thor · 25.5 Steve con Mjolnir · 28.5 Bifrost
  CEN = spot-centinelas (subs japoneses en 2-7) · 1-3 Thor rayo · 8-11 batalla con Centinelas (limpio)
  TRO = spot-trono (subs coreanos + cabecera) · 1 salón del trono · 7-8 Cíclope · 9-11 rayo de Thor · 21 Doom y Centinelas · 23-25 Doom en el trono
  DYW = dyw-trailer · 35 Wolverine en el desierto · 43-46 Deadpool y Wolverine · 56-59 pelea · 72-80 calle
"""
VUELA = "spot-steve-vuela.mp4"
M31 = "spot-marvel-31.mp4"
CEN = "spot-centinelas.mp4"
TRO = "spot-trono.mp4"
DYW = "dyw-trailer.mp4"
TGV = "spot-tgv.mp4"
FR = "fr/"

ESTADO = {"C": ("CONFIRMADO", "heroe"), "T": ("TEORÍA", "multi"), "L": ("LECTURA", "rojo"),
          "F": ("FILTRACIÓN", "rojo")}
_n = [0]
FULL = (0, 0, 1920, 1080)
PANEL = (110, 60, 1700, 956)
# cuánto escalar cada fuente para sacar subtítulos quemados y logos de las esquinas
CROP = {VUELA: (1.7, 0.40), CEN: (1.7, 0.40), TRO: (1.7, 0.40), M31: (1.0, 0.5), DYW: (1.05, 0.5), TGV: (1.0, 0.5)}


def _crop(src, zoom=None):
    z, o = CROP.get(src, (1.0, 0.5))
    return (zoom or z), o


def tag(s, k, at, out=None):
    _n[0] += 1
    txt, col = ESTADO[k]
    s.sello(f"tag{_n[0]}", txt, 250, 110, at, color=col, rot=-5, size=44, out=out)
    return s


def tv(s, name, src, tin, at, dur, box=FULL, frm="B", slam=False, pos="50% 50%", tag_txt=None, out=True, zoom=None, lim=None):
    """trozo de spot sin audio; recorta subtítulos/logos con un scale del <video>.
    lim: segundos limpios de la toma. Si la escena dura más, el clip se corta ahí y queda
    un fotograma congelado (con zoom lento) para no colar letreros ni logos de la toma siguiente."""
    l, t, w, h = box
    lim = LIM.get((src, tin), 1.0) if lim is None else lim
    if dur > lim + 0.05:
        fzt = tin + lim - 0.12
        s.img(name + "z", frame(src, fzt), l, t, w, h, None if at <= s.start + 0.05 else at, frm=frm, pos=pos)
        s.kenburns(name + "z", at + lim - 0.1, at + dur, scale=1.1)
        dur = lim
    s.video(name, src, tin, at, dur, l, t, w, h, tag=tag_txt, frm=frm, slam=slam, pos=pos, out=out, bg="transparent" if not slam else "tinta")
    z, o = _crop(src, zoom)
    if z != 1.0:
        s.raw(f'<style>#{s.id(name)}-v{{transform:scale({z});transform-origin:50% {o*100:.0f}%}}</style>')
    return s


# duración limpia (s) de cada toma usada, por (fuente, inicio)
LIM = {}


def _lims():
    VU, M, C, T, D, G = VUELA, M31, CEN, TRO, DYW, TGV
    for k, v in {(D, 73.0): 4.0, (D, 43.0): 3.0, (D, 131.5): 2.4, (G, 6.2): 2.4, (G, 6.3): 2.3, (G, 8.6): 2.0,
                 (T, 24.55): 1.35, (T, 1.2): 1.3, (T, 7.3): 1.2, (M, 4.72): 0.85, (M, 1.26): 0.62, (M, 8.42): 0.3,
                 (M, 10.31): 0.45, (M, 13.56): 0.8, (M, 24.9): 0.9, (M, 27.7): 0.85, (C, 8.0): 1.75, (C, 8.2): 1.5,
                 (C, 1.0): 1.3, (VU, 18.1): 1.0, (VU, 26.1): 0.9, (VU, 30.3): 0.9, (VU, 35.5): 0.9, (VU, 40.0): 1.3,
                 (VU, 42.1): 0.6}.items():
        LIM[k] = v


def frame(src, t):
    """fotograma de la fuente en t → ruta relativa a assets/img (cacheado, ya recortado como CROP)."""
    import subprocess
    from lib_h import MOTION, IMG
    name = f"f-{src[:-4]}-{t:.2f}.jpg"
    dst = MOTION / IMG / FR / name
    if not dst.exists():
        dst.parent.mkdir(parents=True, exist_ok=True)
        z, o = _crop(src)
        y0 = o - o / z
        vf = f"crop=iw/{z}:ih/{z}:(iw-ow)/2:ih*{y0:.4f}" if z != 1.0 else "null"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{t:.3f}", "-i", str(MOTION / "assets/video" / src),
                        "-frames:v", "1", "-vf", vf, "-q:v", "3", str(dst), "-y"], check=True)
    return FR + name


def fz(s, name, src, t, box=FULL, at=None, kb=None, frm="B", pos="50% 50%", scale=1.12, x=0, y=0, rot=0, label=None):
    """fotograma fijo de un spot con ken burns."""
    l, tp, w, h = box
    s.img(name, frame(src, t), l, tp, w, h, at, frm=frm, pos=pos, label=label, rot=rot)
    if kb:
        s.kenburns(name, (at or s.start) + 0.1, kb, scale=scale, x=x, y=y)
    return s


def still(s, name, f, box, at, kb=None, frm="R", label=None, pos="50% 50%", scale=1.12, x=0, y=0, rot=0):
    l, t, w, h = box
    s.img(name, f, l, t, w, h, at, frm=frm, pos=pos, label=label, rot=rot)
    if kb:
        s.kenburns(name, at + 0.2, kb, scale=scale, x=x, y=y)
    return s


def clipsc(S, i, bg="tinta", enter="ink", box=PANEL, cap=None, cap_at=0.6):
    c = S.clip(i)
    s = S.scene(c["start"] - 0.3, bg=bg, enter=enter)
    l, t, w, h = box
    d = c["end"] - c["start"]
    src = c["src"]
    s.img(f"fa{i}", frame(src, c["in"] + 0.05), l, t, w, h, s.start + 0.02, frm="B", pos="50% 50%")
    s.video(f"clip{i}", src, c["in"], c["start"], d, l, t, w, h, tag="SPOT OFICIAL", frm="B", slam=False, bg="transparent", out=False)
    if cap:
        s.cap(f"cap{i}", cap, c["start"] + cap_at, left=60, top=60, width=900)
    return s, c


_lims()
