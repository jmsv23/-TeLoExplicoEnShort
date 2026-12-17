from esc_short_01._k import tag, tv, fz, VUELA, M31


def build(S):
    s = S.scene(S.t0, bg="heroe", enter="whip", color="heroe")
    fz(s, "sc", M31, 2.6, at=None, pos="42% 50%", kb=S.peek("Territorio de Doom"), scale=1.1)
    tv(s, "sp", M31, 1.26, S.t0, min(0.6, S.peek("Territorio de Doom") - S.t0 + 0.1), pos="40% 50%")
    tag(s, "C", S.t0 + 0.1)
    s.text("na", "NUEVO ANUNCIO", "kw", "amarillo", 540, 1500, S.t0 + 0.2, size=90, rot=-3)
    s = S.scene(S.w("Territorio de Doom"), bg="doom", enter="cut", color="doom")
    fz(s, "pt", VUELA, 38.0, at=s.start + 0.02, kb=S.peek("Y junto a Steve"), scale=1.12, pos="50% 50%")
    t = S.w("rodeado de antorchas")
    s.text("an", "LATVERIA", "kw", "amarillo", 540, 420, t - 0.4, size=110, rot=-3)
    s = S.scene(S.w("Y junto a Steve"), bg="tinta", enter="cut")
    fz(s, "tm", VUELA, 38.0, at=s.start + 0.02, kb=S.t1, scale=1.35, pos="58% 55%")
    t = S.w("una inscripción")
    s.text("ins", "«BELOVED SON»", "kw", "papel", 540, 1380, t, size=96, rot=-3)
    s.text("ins2", "MALACHI VON DOOM", "ttl", "doom", 540, 1540, t + 0.4, size=110, rot=-4, misreg=True)
    t = S.w("Malachi von Doom")
    s.text("hm", "HIJO AMADO", "ttl", "papel", 540, 420, t - 0.5, size=150, rot=-4, misreg=True)
    s.sfx("ding", t, -6)
