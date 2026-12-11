from esc_short_01._k import tv, fz, FT, BIG


def build(S):
    s = S.scene(S.t0, bg="rojo", enter="whip")
    fz(s, "tm", FT, 98.5, at=S.t0 + 0.02, kb=S.peek("Doom tiene"), pos="50% 50%", scale=1.15)
    s.text("pp", "¿TE PARECE POCO?", "ttl", "amarillo", 540, 1640, S.t0 + 0.05, size=120, rot=-5, misreg=True)
    s = S.scene(S.w("Doom tiene"), bg="doom", enter="ink", color="doom")
    fz(s, "dm", FT, 138.3, at=None, pos="50% 45%")
    tv(s, "dv", FT, 138.0, s.start, min(1.2, S.t1 - s.start), pos="50% 45%")
    t = S.w("dos horas")
    s.text("231", "2:31", "ttl", "papel", 540, 1700, t, size=260, rot=-5, misreg=True, zoom=True)
    s.sfx("braam", t, -6)
