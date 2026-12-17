"""CIERRE: falta una pieza → re-estreno de Brand New Day el 4-dic con una escena cortada de Doomsday (CONFIRMADO)."""
from esc_largo._k import tag, tv, fz, TRO


def build(S):
    s = S.scene(S.t0, bg="papel", enter="pageflip")
    t = S.w("falta una pieza")
    s.text("fp", "FALTA UNA PIEZA", "ttl", "rojo", 700, 220, t, size=150, rot=-4, misreg=True)
    t = S.w("cuatro de diciembre")
    s.sello("4d", "VIERNES 4 DE DICIEMBRE", 700, 470, t, color="heroe", rot=-5, size=90)
    t = S.w("Brand New Day")
    s.img("sp", "bnd-poster.jpg", 1360, 90, 480, 710, t, frm="R", rot=3, pos="50% 40%")
    s.kenburns("sp", t + 0.3, S.peek("Qué escena es"), scale=1.08)
    s.text("bn", "BRAND NEW DAY", "kw", "heroe", 700, 680, t + 0.2, size=90, rot=-3)
    t = S.w("escena cortada")
    s.text("ec", "+ UNA ESCENA DE DOOMSDAY", "kw", "doom", 700, 880, t, size=70, rot=-3)
    tag(s, "C", t)

    s = S.scene(S.w("Qué escena es"), bg="doom", enter="ink", color="doom")
    tv(s, "tr", TRO, 24.55, s.start, S.t1 - s.start + 0.3)
    t = S.w("nadie lo sabe")
    s.text("nl", "¿CUÁL?", "ttl", "amarillo", 960, 200, t, size=180, rot=-5, misreg=True)
    t = S.w("la desarmamos aquí")
    s.text("da", "LA DESARMAMOS AQUÍ", "kw", "papel", 960, 900, t, size=90, rot=-3)
    t = S.w("dieciséis días")
    s.sello("16", "FALTAN 16 DÍAS", 1500, 520, t, color="rojo", rot=-8, size=90)
    t = S.w("en su trono")
    s.zoom(t, 1.12)
