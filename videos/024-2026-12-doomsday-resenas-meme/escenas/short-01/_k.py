"""Short vertical (1080x1920): las reseñas de Doomsday, en modo meme.

Fuentes en assets/video (tiempos en s):
  M31 = spot-marvel-31 (oficial, limpio, con barras: scale 1.36)
     0.5 Thor con Mjolnir · 1.5 Steve y Thor · 2.5 Steve · 4.5 Doom levanta Centinelas · 5.5 armadura
     10.5 Cuatro Fantásticos · 13.5 Thor · 14.5 rayo · 25.5 Steve con Mjolnir · 28.5 Bifrost
  TGV = spot-tgv · 6.1-10.9 «I am Doom» (Magneto le jala la máscara, energía verde) · 7.6 Doom
"""
import subprocess

M31 = "spot-marvel-31.mp4"
TGV = "spot-tgv.mp4"
FR = "fr/"
ESTADO = {"C": ("CONFIRMADO", "heroe"), "L": ("LECTURA", "rojo")}
_n = [0]
FULL = (0, 0, 1080, 1920)


def frame(src, t):
    from lib_h import MOTION, IMG
    name = f"f-{src[:-4]}-{t:.2f}.jpg"
    dst = MOTION / IMG / FR / name
    if not dst.exists():
        dst.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{t:.3f}", "-i", str(MOTION / "assets/video" / src),
                        "-frames:v", "1", "-q:v", "3", str(dst), "-y"], check=True)
    return FR + name


def tag(s, k, at, out=None, x=250, y=330):
    _n[0] += 1
    txt, col = ESTADO[k]
    s.sello(f"tag{_n[0]}", txt, x, y, at, color=col, rot=-5, size=46, out=out)
    return s


def fz(s, name, src, t, box=FULL, at=None, kb=None, pos="50% 50%", scale=1.12, x=0, y=0, frm="B", filt=None):
    l, tp, w, h = box
    s.img(name, frame(src, t), l, tp, w, h, at, frm=frm, pos=pos)
    css = []
    if src == M31:
        css.append("transform:scale(1.36)")
    if filt:
        css.append(f"filter:{filt}")
    if css:
        s.raw(f'<style>#{s.id(name)} img{{{";".join(css)}}}</style>')
    if kb:
        s.kenburns(name, (at or s.start) + 0.05, kb, scale=scale, x=x, y=y)
    return s


def foto(s, name, f, box=FULL, at=None, kb=None, pos="50% 30%", scale=1.12, frm="B", filt=None, rot=0):
    l, tp, w, h = box
    s.img(name, f, l, tp, w, h, at, frm=frm, pos=pos, rot=rot)
    if filt:
        s.raw(f'<style>#{s.id(name)} img{{filter:{filt}}}</style>')
    if kb:
        s.kenburns(name, (at or s.start) + 0.05, kb, scale=scale)
    return s


# ---- tarjetas de calificación (recreadas, no capturas)
_INK = "#0B0B14"


def _card(score, score_col, logo, sub, badge):
    return (f'<div style="position:absolute;inset:0;background:#FFF3D6;display:flex;align-items:center;gap:26px;padding:0 34px">'
            f'{badge}'
            f'<div style="display:flex;flex-direction:column;justify-content:center">'
            f'<div style="font:400 150px/0.9 Anton;color:{score_col};-webkit-text-stroke:5px {_INK};paint-order:stroke">{score}</div>'
            f'<div style="font:400 50px/1.05 Anton;color:{_INK};letter-spacing:1px">{logo}</div>'
            f'<div style="font:700 36px/1.1 Comic Neue,cursive;color:{_INK}">{sub}</div></div></div>')


def rt_card(pct="48%", sub="120 reseñas"):
    splat = (f'<svg width="170" height="170" viewBox="0 0 100 100"><path d="M50 6 C60 20 72 8 76 22 C90 22 86 38 95 46 '
             f'C86 56 94 70 80 74 C78 90 62 84 52 95 C42 84 26 92 22 76 C8 72 14 56 5 48 C14 38 8 22 24 22 C28 8 42 18 50 6Z" '
             f'fill="#1FA85A" stroke="{_INK}" stroke-width="4"/></svg>')
    return _card(pct, "#1FA85A", "ROTTEN TOMATOES", sub, splat)


def mc_card(score="41", sub="«mixta o regular»"):
    box = (f'<div style="width:170px;height:170px;background:#FFCC33;border:6px solid {_INK};display:flex;align-items:center;'
           f'justify-content:center;font:400 110px/1 Anton;color:{_INK}">{score}</div>')
    return _card(score, "#FFCC33", "METACRITIC", sub, box)


def quote_card(q, who):
    return (f'<div style="position:absolute;inset:0;background:#FFF3D6;display:flex;flex-direction:column;justify-content:center;padding:0 40px">'
            f'<div style="font:700 54px/1.1 Comic Neue,cursive;color:{_INK}">{q}</div>'
            f'<div style="margin-top:14px;font:400 44px/1 Anton;color:#E8212B">{who}</div></div>')


def card(s, name, inner, l, t, w, h, at, rot=0, frm="R", bob_until=None, out=None):
    s.panel(name, inner, l, t, w, h, "papel", rot, at, frm, out)
    if bob_until:
        s.bob(name, at + 0.45, bob_until, amp=10)
    return s


# ---- capturas reales de las reseñas (assets/img/cap-*.png, Playwright 16-dic-2026)
CAP = {"cap-rt-48": (605, 176), "cap-mc-41": (1233, 348), "cap-indiewire": (1487, 353),
       "cap-bostonglobe": (1487, 353), "cap-tribune": (1100, 445)}


def cap(s, name, key, l, t, w, at, rot=0, frm="R", bob_until=None, out=None):
    """captura real a ancho w, alto según su proporción; sin recorte."""
    from lib_h import IMG
    cw, ch = CAP[key]
    h = round(w * ch / cw)
    inner = f'<img src="{IMG}{key}.png" style="position:absolute;inset:0;width:100%;height:100%;object-fit:contain;background:#fff" />'
    s.panel(name, inner, l, t, w, h, "#ffffff", rot, at, frm, out)
    if bob_until:
        s.bob(name, at + 0.45, bob_until, amp=10)
    return s
