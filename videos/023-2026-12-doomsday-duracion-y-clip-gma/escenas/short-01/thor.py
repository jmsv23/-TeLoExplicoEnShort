from esc_short_01._k import tag, tv, fz, clipsc, TS, TT, BIG


def build(S):
    s = S.scene(S.t0, bg="heroe", enter="whip", color="heroe")
    fz(s, "tf", TS, 5.5, at=None, pos="50% 40%")
    tv(s, "tv", TS, 4.0, S.t0, 1.5, pos="50% 40%")
    s.kenburns("tf", S.t0 + 1.5, S.peek("Hemsworth dice"), scale=1.15)
    t = S.w("el discurso de Thor")
    s.text("dt", "EL DISCURSO DE THOR", "kw", "amarillo", 540, 1620, t, size=86, rot=-3)
    s = S.scene(S.w("Hemsworth dice"), bg="rojo", enter="cut")
    fz(s, "hw", TT, 44.0, at=s.start + 0.02, kb=S.clip(0)["start"], pos="45% 40%", scale=1.2)
    tag(s, "C", s.start + 0.05)
    t = S.w("un día antes")
    s.text("ud", "¡UN DÍA ANTES!", "ttl", "amarillo", 540, 1600, t, size=150, rot=-5, misreg=True, zoom=True)
    s.sfx("braam", t, -6)
    s, c = clipsc(S, 0, bg="tinta", enter="ink")
    s.text("cap", "«PARA PELEAR UNA VEZ MÁS»", "kw", "amarillo", 540, 1620, c["start"] + 0.6, size=76, rot=-3)
