from esc_short_01._k import tag, tv, fz, clipsc, GMA, BIG


def build(S):
    # segundo 0: el clip oficial corriendo (X-Men en grupo, aclarado) + pregunta enorme
    s = S.scene(S.t0, bg="tinta", enter="cut")
    fz(s, "g0", GMA, 10.8, at=None, pos="45% 50%")
    tv(s, "gv", GMA, 8.4, S.t0, 2.4, pos="45% 50%")
    s.text("q", "¿SE VE", "ttl", "amarillo", 540, 1500, S.t0 + 0.02, size=170, rot=-5, misreg=True)
    s.text("q2", "FEO?", "ttl", "papel", 540, 1720, S.t0 + 0.02, size=240, rot=-5, misreg=True)
    s.sfx("braam", S.t0 + 0.02, -6)
    s.kenburns("g0", S.t0 + 2.4, S.peek("diez millones") + 0.1, scale=1.12)
    t = S.w("diez millones")
    s = S.scene(t - 0.05, bg="rojo", enter="whip")
    fz(s, "g1", GMA, 12.6, at=s.start + 0.02, kb=S.peek("medio internet"), pos="40% 50%", scale=1.15)
    s.text("10m", "10 MILLONES", "ttl", "amarillo", 540, 1500, s.start + 0.05, size=140, rot=-5, misreg=True, zoom=True)
    t = S.w("en un día")
    s.sello("1d", "EN 1 DÍA", 540, 1700, t, color="heroe", rot=-6, size=110)
    s = S.scene(S.w("medio internet"), bg="tinta", enter="cut")
    fz(s, "g2", GMA, 16.0, at=s.start + 0.02, kb=S.clip(0)["start"], pos="50% 50%", scale=1.15)
    t = S.w("se ve feo")
    s.text("pj", "¡FEO!", "ono", "rojo", 540, 1620, t, rot=-8)
    s.shake("g2", t, amp=14)
    s, c = clipsc(S, 0)
    s.text("cap", "«UNA HERMANDAD UNIFICADA»", "kw", "amarillo", 540, 1620, c["start"] + 0.8, size=72, rot=-3)
