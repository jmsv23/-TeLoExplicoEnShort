from esc_short_01._k import tv


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="cut")
    tv(s, "lt", 70.2, S.t0 + 0.02, S.peek("nadie le avisó") - S.t0 + 0.1, pos="50% 45%")
    t = S.w("Un impostor")
    s.text("im", "UN IMPOSTOR", "ttl", "rojo", 540, 480, t, size=120, rot=-4, misreg=True)
    t = S.w("la corona en Latveria")
    s.text("lv", "EN SU TRONO", "kw", "papel", 540, 1500, t, size=90, rot=-3)
    s = S.scene(S.w("nadie le avisó"), bg="doom", enter="ink", color="doom")
    tv(s, "fr", 64.2, s.start + 0.02, S.t1 - s.start + 0.3, pos="50% 45%")
    t = S.w("quedarse muerto")
    s.text("qm", "«QUÉDATE MUERTO»", "kw", "amarillo", 540, 480, t - 0.4, size=90, rot=-3)
    s.text("nn", "¡NI LOCO!", "ono", "rojo", 540, 1500, t + 0.2, rot=-7)
    s.sfx("slam", t + 0.2, -4)
