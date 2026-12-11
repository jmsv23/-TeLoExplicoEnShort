"""Piezas comunes de «Las teorías más locas de Avengers: Doomsday».

Imagen real a pantalla grande (fotogramas de los spots y del video base), el cómic de acento.
Cada teoría cierra con el MEDIDOR DE PISTAS (0-5).

Fuentes en assets/video (tiempos en s):
  REF = ref-ttc (The Top Comics). Rótulos abajo-izq → se recorta con zoom 1.27 anclado arriba (CROP).
     15 héroes en batalla · 35 Steve y Peggy en casa · 44 Steve barbado · 55 portada Secret Empire (Cap Hydra)
     70 Kobik aparece · 80 cara de Kobik · 90 «Hail Hydra» · 100 Cap Hydra con el Mjolnir · 110 Cap Hydra en el trono
     160 Steve y Thor en la nave · 185 Loki en el trono · 208 Steve anciano · 265 Loki (2012) · 275 Steve y Peggy beso
     300 Tony con armadura · 305 Doom (salón verde) · 352 Feige en SDCC · 370 Doom · 400 ojo de Doom · 440 Tony (Endgame)
     480 portada Demon in an Armor · 488 portada Infamous Iron Man · 515 Doom deforme (cómic)
     548 Tobey · 565 Magneto e incursión · 570 dodecaedro rojo · 575 ciudad vacía · 645 Tobey llorando · 650 Tobey y Andrew
     655 Moon Knight · 720 Doom con Wanda · 725 Banner en el laboratorio · 760 portada Maestro · 770 Maestro vs Doom
     790 Wolverine · 948 salón del trono · 964 Doom, Valeria y Mefisto (cómic) · 972 cuadro mujer y niño · 980 Steve
     1036 Doom y Doombots (cómic) · 1040 ejército de Doombots · 1060 Doom en el trono (cómic) · 1076 salón de Doom
     1195 Consejo de Kangs · 1210 máscara de Doom · 1228 Kang (Majors) · 1293 Noah Jupe · 1384 Franklin (cómic)
  NO usar: 529-536 (CTA), 625-640 (Patrick Stewart), 731-739 y 1316-1325 (viggle.ai), 1276 (meme), streamers, 1428+.
  VUELA = spot-steve-vuela: 10.6 Doom · 35.5 Steve y Peggy · 38.0 la tumba · 38.6 tumba + rayo
  M31 = spot-marvel-31: 1.26 Steve y Thor · 2.6 Steve · 4.72 Doom levanta Centinelas · 13.56 Thor · 24.9 Steve con Mjolnir · 27.7 vuela
  TRO = spot-trono: 1.2 salón · 25.0 Doom en el trono · CEN = spot-centinelas: 8.2 batalla · DYW 43 Deadpool y Wolverine
"""
VUELA = "spot-steve-vuela.mp4"
M31 = "spot-marvel-31.mp4"
CEN = "spot-centinelas.mp4"
TRO = "spot-trono.mp4"
DYW = "dyw-trailer.mp4"
TGV = "spot-tgv.mp4"
REF = "ref-ttc.mp4"
FR = "fr/"

ESTADO = {"C": ("CONFIRMADO", "heroe"), "T": ("TEORÍA", "multi"), "L": ("LECTURA", "rojo"),
          "F": ("FILTRACIÓN", "rojo"), "X": ("DESMENTIDO", "rojo"), "K": ("CÓMIC", "doom")}
_n = [0]
FULL = (0, 0, 1920, 1080)
PANEL = (110, 60, 1700, 956)
LEFT = (0, 0, 960, 1080)
RIGHT = (960, 0, 960, 1080)
CROP = {VUELA: (1.7, 0.40), CEN: (1.7, 0.40), TRO: (1.7, 0.40), M31: (1.0, 0.5), DYW: (1.05, 0.5), TGV: (1.0, 0.5),
        REF: (1.27, 0.0)}


def _crop(src, zoom=None):
    z, o = CROP.get(src, (1.0, 0.5))
    return (zoom or z), o


def tag(s, k, at, out=None, x=250, y=110):
    _n[0] += 1
    txt, col = ESTADO[k]
    s.sello(f"tag{_n[0]}", txt, x, y, at, color=col, rot=-5, size=44, out=out)
    return s


LIM = {}


def _lims():
    VU, M, C, T, D, G = VUELA, M31, CEN, TRO, DYW, TGV
    for k, v in {(D, 43.0): 3.0, (T, 24.55): 1.35, (T, 1.2): 1.3, (M, 4.72): 0.85, (M, 1.26): 0.62,
                 (M, 13.56): 0.8, (M, 24.9): 0.9, (M, 27.7): 0.85, (C, 8.0): 1.75, (C, 8.2): 1.5,
                 (VU, 35.5): 0.9}.items():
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


def tv(s, name, src, tin, at, dur, box=FULL, frm="B", pos="50% 50%", out=True, zoom=None, lim=None):
    """trozo de spot sin audio; si la escena dura más que la toma limpia, sigue un fotograma congelado con zoom lento."""
    l, t, w, h = box
    lim = LIM.get((src, tin), 1.0) if lim is None else lim
    if dur > lim + 0.05:
        fzt = tin + lim - 0.12
        s.img(name + "z", frame(src, fzt), l, t, w, h, None if at <= s.start + 0.05 else at, frm=frm, pos=pos)
        s.kenburns(name + "z", at + lim - 0.1, at + dur, scale=1.1)
        dur = lim
    s.video(name, src, tin, at, dur, l, t, w, h, frm=frm, slam=False, pos=pos, out=out, bg="transparent")
    z, o = _crop(src, zoom)
    if z != 1.0:
        s.raw(f'<style>#{s.id(name)}-v{{transform:scale({z});transform-origin:50% {o*100:.0f}%}}</style>')
    return s


def fz(s, name, src, t, box=FULL, at=None, kb=None, frm="B", pos="50% 50%", scale=1.12, x=0, y=0, rot=0, label=None):
    """fotograma fijo de una fuente con ken burns."""
    l, tp, w, h = box
    s.img(name, frame(src, t), l, tp, w, h, at, frm=frm, pos=pos, label=label, rot=rot)
    if kb:
        s.kenburns(name, (at or s.start) + 0.1, kb, scale=scale, x=x, y=y)
    return s


def still(s, name, f, box, at, kb=None, frm="R", label=None, pos="50% 50%", scale=1.12, x=0, y=0, rot=0):
    l, t, w, h = box
    s.img(name, f, l, t, w, h, at, frm=frm, pos=pos, label=label, rot=rot)
    if kb:
        s.kenburns(name, (at or s.start) + 0.2, kb, scale=scale, x=x, y=y)
    return s


def titulo(s, n, txt, at, color="amarillo"):
    """cinta con el nombre de la teoría al arrancar la sección."""
    s.cinta(f"ti{n}", txt, color="rojo", top=860, rot=-4, at=at)
    return s


MCOL = {0: "#6B7280", 1: "#E8212B", 2: "#E8212B", 3: "#FFD400", 4: "#1FA85A", 5: "#1FA85A"}


def medidor(s, name, n, at, x=1180, y=700, w=660, h=250):
    """MEDIDOR DE PISTAS n/5: placa de cómic con 5 casillas que se llenan."""
    col = MCOL[n]
    cajas = "".join(
        f'<div style="width:96px;height:96px;border:8px solid #0B0B14;background:{col if i < n else "#FFF3D6"};'
        f'box-shadow:6px 6px 0 #0B0B14;transform:rotate({(-3, 2, -2, 3, -1)[i]}deg)"></div>' for i in range(5))
    inner = (f'<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px">'
             f'<div style="font:400 58px/1 Anton;color:#0B0B14;letter-spacing:1px">MEDIDOR DE PISTAS · {n}/5</div>'
             f'<div style="display:flex;gap:18px">{cajas}</div></div>')
    s.panel(name, inner, x, y, w, h, "amarillo", -3, at, "R")
    s.sfx("stamp", at + 0.15, -6)
    return s


_lims()


def _parche_pronunciacion():
    """S.w/S.peek aceptan la forma original de los nombres: si no la encuentra, prueba la forma TTS
    (base/pronunciacion.json + video.json → pronunciacion), que es la que quedó en las palabras alineadas."""
    import json
    import re
    from pathlib import Path
    import lib_h
    if getattr(lib_h.Sec, "_tts_ok", False):
        return
    vdir = Path(__file__).resolve().parents[2]
    root = vdir.parents[1]
    reglas = dict(json.loads((root / "base/pronunciacion.json").read_text())["reglas"])
    reglas.update(dict(json.loads((vdir / "video.json").read_text()).get("pronunciacion", [])))
    orden = sorted(reglas.items(), key=lambda kv: -len(kv[0]))

    def tts(t):
        for a, b in orden:
            t = re.sub(rf"\b{re.escape(a)}\b", b, t)
        return t

    orig = lib_h.Sec._find

    def _find(s, phrase, start_idx):
        r = orig(s, phrase, start_idx)
        return r if r is not None else orig(s, tts(phrase), start_idx)

    lib_h.Sec._find = _find
    lib_h.Sec._tts_ok = True


_parche_pronunciacion()
