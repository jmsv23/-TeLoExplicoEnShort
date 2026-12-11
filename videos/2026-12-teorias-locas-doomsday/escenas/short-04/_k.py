"""Short vertical (1080x1920). Helpers comunes; importa fuentes del largo."""
from esc_largo._k import VUELA, M31, TRO, CEN, REF, ESTADO, _n, frame, _crop

FULLV = (0, 0, 1080, 1920)


def tag(s, k, at, out=None, x=250, y=330):
    _n[0] += 1
    txt, col = ESTADO[k]
    s.sello(f"tag{_n[0]}", txt, x, y, at, color=col, rot=-5, size=46, out=out)
    return s


def tv(s, name, src, tin, at, dur, box=FULLV, pos="50% 50%", zoom=None, frm="B"):
    l, t, w, h = box
    s.video(name, src, tin, at, dur, l, t, w, h, frm=frm, slam=False, pos=pos, bg="transparent")
    z, o = _crop(src, zoom)
    if src == M31:
        z, o = 1.36, 0.5
    if z != 1.0:
        s.raw(f'<style>#{s.id(name)}-v{{transform:scale({z});transform-origin:50% {o*100:.0f}%}}</style>')
    return s


def fz(s, name, src, t, box=FULLV, at=None, kb=None, pos="50% 50%", scale=1.12, x=0, y=0, frm="B", filt=None):
    l, tp, w, h = box
    s.img(name, frame(src, t), l, tp, w, h, at, frm=frm, pos=pos)
    if filt:
        s.raw(f'<style>#{s.id(name)} img{{filter:{filt}}}</style>')
    if src == M31:
        s.raw(f'<style>#{s.id(name)} img{{transform:scale(1.36)}}</style>')
    if kb:
        s.kenburns(name, (at or s.start) + 0.05, kb, scale=scale, x=x, y=y)
    return s


def still(s, name, f, box, at, kb=None, pos="50% 50%", scale=1.12, frm="B", rot=0):
    l, t, w, h = box
    s.img(name, f, l, t, w, h, at, frm=frm, pos=pos, rot=rot)
    if kb:
        s.kenburns(name, (at or s.start) + 0.05, kb, scale=scale)
    return s
