"""Short vertical (1080x1920) de la escena filtrada. Imágenes v-* = recreaciones verticales de Codex."""
from esc_largo._k import I, ESTADO, _n, REC

FULLV = (0, 0, 1080, 1920)
BOX = (0, 520, 1080, 900)


def tag(s, k, at, out=None):
    _n[0] += 1
    txt, col = ESTADO[k]
    s.sello(f"tag{_n[0]}", txt, 250, 300, at, color=col, rot=-5, size=46, out=out)
    return s


def still(s, name, f, box, at, kb=None, frm="R", label=None, pos="50% 50%", scale=1.12, x=0, y=0, rot=0):
    l, t, w, h = box
    s.img(name, I + f + ".jpg", l, t, w, h, at, frm=frm, pos=pos, label=label, rot=rot)
    if kb:
        s.kenburns(name, (at if at is not None else s.start) + 0.05, kb, scale=scale, x=x, y=y)
    return s
