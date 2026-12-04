"""Short vertical (1080x1920): Steve en la tumba del hijo de Doom."""
from esc_largo._k import VUELA, M31, TRO, CEN, ESTADO, _n, frame, _crop

BOX = (0, 560, 1080, 800)


def tag(s, k, at, out=None):
    _n[0] += 1
    txt, col = ESTADO[k]
    s.sello(f"tag{_n[0]}", txt, 250, 330, at, color=col, rot=-5, size=46, out=out)
    return s


def tv(s, name, src, tin, at, dur, box=(0, 0, 1080, 1920), pos="50% 50%", zoom=None, frm="B"):
    l, t, w, h = box
    s.video(name, src, tin, at, dur, l, t, w, h, frm=frm, slam=False, pos=pos, bg="transparent")
    z, o = _crop(src, zoom)
    if src == M31:
        z, o = 1.36, 0.5
    if z != 1.0:
        s.raw(f'<style>#{s.id(name)}-v{{transform:scale({z});transform-origin:50% {o*100:.0f}%}}</style>')
    return s


def fz(s, name, src, t, box=(0, 0, 1080, 1920), at=None, kb=None, pos="50% 50%", scale=1.12, x=0, y=0, frm="B", filt=None):
    l, tp, w, h = box
    s.img(name, frame(src, t), l, tp, w, h, at, frm=frm, pos=pos)
    if filt:
        s.raw(f'<style>#{s.id(name)} img{{filter:{filt}}}</style>')
    if src == M31:  # el spot de Marvel viene con barras negras: se amplía para llenar el 9:16
        s.raw(f'<style>#{s.id(name)} img{{transform:scale(1.36)}}</style>')
    if kb:
        s.kenburns(name, (at or s.start) + 0.05, kb, scale=scale, x=x, y=y)
    return s
