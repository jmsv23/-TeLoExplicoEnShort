"""Piezas comunes del largo «Doomsday: qué dicen los youtubers» (16:9, registro casual).

ytclip(S, i, key, ver=None)   clip i (con audio) de un youtuber: panel grande con su nombre, avatar y, si da su
                              veredicto, el sello A FAVOR / MIXTA / EN CONTRA
memeclip(S, i, sub)           meme i con audio, en viñeta inclinada con subtítulo en español
mudo(s, name, meme, at, dur, box)   meme sin audio (b-roll de memes/) dentro de una viñeta
avatar(s, name, key, x, y, at)      sticker redondo del canal
marcador(s, name, a, m, c, at, box) tablero A / M / C
still(s, name, f, box, at, kb)      imagen de assets/img con ken burns
spot(s, name, src, tin, at, dur, box, tag)   trozo mudo de un spot oficial

Fuentes oficiales mudas (tiempos en s):
  M31 = spot-marvel-31.mp4 (con barras: scale 1.36) · 0.5 Thor con Mjolnir · 1.5 Steve y Thor · 4.5 Doom levanta Centinelas
        · 5.5 armadura · 10.5 Cuatro Fantásticos · 13.5 Thor · 14.5 rayo · 25.5 Steve con Mjolnir · 28.5 Bifrost
  TGV = spot-tgv.mp4 · 6.1-10.9 «I am Doom»
"""
import subprocess

from lib_h import IMG, MOTION

INK = "#0B0B14"
M31 = "spot-marvel-31.mp4"
TGV = "spot-tgv.mp4"

CANAL = {
    "peli": ("PELICOMIC", "av-peli"), "tc": ("THE TOP COMICS", "av-tc"), "fdf": ("FUERA DE FOCO", "av-fdf"),
    "kandor": ("LA BOTELLA DE KANDOR", "av-kandor"), "cem": ("CÁMARA EN MANO", "av-cem"),
    "combo": ("ESTOES COMBO", "av-combo"), "andru": ("ANDRU", "av-andru"), "nik": ("NIK STRANGE", "av-nik"),
    "hdc": ("HABLEMOS DE CINE", "av-hdc"), "strip": ("STRIP MARVEL", "av-strip"),
}
VER = {"A": ("A FAVOR", "heroe"), "M": ("MIXTA", "multi"), "C": ("EN CONTRA", "rojo")}
COL = {"A": "#1E5BFF", "M": "#8A2BE2", "C": "#E8212B"}
FULL = (130, 60, 1660, 934)
CLIPBOX = (330, 90, 1480, 833)
_n = [0]


def frame(src, t):
    """fotograma de assets/video/<src> en t → archivo relativo a assets/img (cacheado)."""
    name = f"f-{src.replace('/', '_')[:-4]}-{t:.2f}.jpg"
    dst = MOTION / IMG / "fr" / name
    if not dst.exists():
        dst.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{max(0, t):.3f}", "-i", str(MOTION / "assets/video" / src),
                        "-frames:v", "1", "-q:v", "3", str(dst), "-y"], check=True)
    return "fr/" + name


def avatar_html(key, size=180, ring=INK):
    return (f'<div style="width:{size}px;height:{size}px;border-radius:50%;overflow:hidden;border:8px solid {ring};'
            f'background:#fff;box-shadow:10px 10px 0 {INK}"><img src="{IMG}{CANAL[key][1]}.jpg" '
            f'style="width:100%;height:100%;object-fit:cover;display:block" /></div>')


def avatar(s, name, key, x, y, at, size=180, how="pop", rot=0, ring=INK, label=None, sfx=True):
    inner = avatar_html(key, size, ring)
    if label:
        inner = (f'<div style="display:flex;flex-direction:column;align-items:center;gap:10px">{inner}'
                 f'<div style="background:{INK};color:#FFD400;font:400 {max(30, size // 5)}px/1 Anton;padding:6px 12px;'
                 f'white-space:nowrap">{label}</div></div>')
    s.obj(name, inner, x, y, at, how=how, rot=rot, sfx=sfx)
    return s


def _freeze(s, i, c, box):
    l, t, w, h = box
    d = c["end"] - c["start"]
    s.panel(f"fa{i}", f'<img src="{IMG}{frame(c["src"], c["in"] + 0.05)}" style="width:100%;height:100%;object-fit:cover" />',
            l, t, w, h, "tinta", 0, s.start + 0.02, "B")
    s.panel(f"fz{i}", f'<img src="{IMG}{frame(c["src"], c["in"] + d - 0.1)}" style="width:100%;height:100%;object-fit:cover" />',
            l, t, w, h, "tinta", 0, None, "B", sfx=False)
    s.js.append(f'tl.fromTo(q("#{s.id(f"fz{i}")}"), {{ autoAlpha: 0 }}, {{ autoAlpha: 1, duration: 0.01 }}, {s.T(c["end"] - 0.02)});')


def ytclip(S, i, key, ver=None, bg="papel", enter="ink", cap=None):
    """clip con audio de un youtuber. El nombre del canal se ve todo el tiempo (crédito)."""
    c = S.clip(i)
    s = S.scene(c["start"] - 0.3, bg=bg, enter=enter)
    _freeze(s, i, c, CLIPBOX)
    l, t, w, h = CLIPBOX
    s.video(f"yc{i}", c["src"], c["in"], c["start"], c["end"] - c["start"], l, t, w, h, tag=CANAL[key][0],
            frm="B", slam=False, bg="transparent")
    avatar(s, f"av{i}", key, 190, 250, s.start + 0.1, size=230, rot=-6)
    s.cinta(f"cn{i}", CANAL[key][0], color="amarillo", top=930, rot=-3, at=s.start + 0.25, left=-120)
    if ver:
        txt, col = VER[ver]
        s.sello(f"ver{i}", txt, 190, 560, c["start"] + min(2.0, (c["end"] - c["start"]) * 0.5), color=col, rot=-10, size=54)
    if cap:
        s.cap(f"cp{i}", cap, c["start"] + 0.6, left=420, top=20, width=1000)
    return s, c


def memeclip(S, i, sub=None, bg="tinta", ono=None, box=(260, 110, 1400, 788), rot=-2):
    c = S.clip(i)
    s = S.scene(c["start"] - 0.15, bg=bg, enter="cut")
    l, t, w, h = box
    s.img(f"mf{i}", frame(c["src"], c["in"] + 0.05), l, t, w, h, None, frm="B", pos="50% 50%", rot=rot)
    s.video(f"mc{i}", c["src"], c["in"], c["start"], c["end"] - c["start"], l, t, w, h, frm="B", slam=False,
            bg="transparent", rot=rot)
    s.speed(f"sp{i}", c["start"], mode="radial", dur=0.4)
    if sub:
        s.text(f"ms{i}", sub, "kw", "amarillo", 960, 970, c["start"] + 0.25, size=66, rot=-2, sfx=False)
    if ono:
        s.text(f"mo{i}", ono, "ono", "rojo", 1620, 200, c["start"] + 0.4, size=150, rot=8)
    return s, c


def mudo(s, name, meme, at, dur, box, rot=3, frm="R", label=None):
    """meme sin audio (assets/video/cortes/<meme>.mp4) en una viñeta: reacción en pantalla, el narrador sigue."""
    l, t, w, h = box
    s.video(name, f"cortes/{meme}.mp4", 0.0, at, dur, l, t, w, h, tag=label, frm=frm, slam=True, rot=rot)
    return s


def marcador_html(a, m, c, big=False):
    fs = 120 if big else 64
    lf = 40 if big else 26
    cel = lambda k, n: (f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;'  # noqa: E731
                        f'background:{COL[k]};border-left:5px solid {INK}">'
                        f'<div style="font:400 {fs}px/0.95 Anton;color:#FFF3D6;-webkit-text-stroke:4px {INK};paint-order:stroke">{n}</div>'
                        f'<div style="font:400 {lf}px/1 Anton;color:#FFF3D6">{VER[k][0]}</div></div>')
    return (f'<div style="position:absolute;inset:0;display:flex;background:#FFF3D6">'
            f'<div style="writing-mode:vertical-rl;transform:rotate(180deg);font:400 {lf}px/1 Anton;color:{INK};padding:8px;'
            f'background:#FFD400;text-align:center">MARCADOR</div>{cel("A", a)}{cel("M", m)}{cel("C", c)}</div>')


def marcador(s, name, a, m, c, at, box=(1480, 860, 420, 190), rot=2, big=False, frm="R"):
    l, t, w, h = box
    s.panel(name, marcador_html(a, m, c, big), l, t, w, h, "papel", rot, at, frm)
    return s


def still(s, name, f, box, at, kb=None, frm="R", label=None, pos="50% 35%", scale=1.12, x=0, y=0, rot=0):
    l, t, w, h = box
    s.img(name, f, l, t, w, h, at, frm=frm, pos=pos, label=label, rot=rot)
    if kb:
        s.kenburns(name, (at if at is not None else s.start) + 0.2, kb, scale=scale, x=x, y=y)
    return s


def spot(s, name, src, tin, at, dur, box=FULL, tag=None, frm="R", slam=True, rot=0):
    l, t, w, h = box
    s.video(name, src, tin, at, dur, l, t, w, h, tag=tag, frm=frm, slam=slam, rot=rot)
    if src == M31:
        s.raw(f'<style>#{s.id(name)}-v{{transform:scale(1.36)}}</style>')
    return s
