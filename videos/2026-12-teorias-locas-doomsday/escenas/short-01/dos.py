from esc_short_01._k import tag, fz, VUELA, TRO, REF


def build(S):
    s = S.scene(S.t0, bg="doom", enter="cut", color="doom")
    fz(s, "dd", TRO, 25.0, at=S.t0 + 0.02, kb=S.peek("Tú qué opinas"), pos="50% 50%", scale=1.15)
    t = S.w("no es el villano")
    s.text("nv", "¿NO ES EL VILLANO?", "kw", "papel", 540, 500, t, size=96, rot=-3)
    t = S.w("busca al culpable")
    s.text("bc", "UN PADRE QUE BUSCA AL CULPABLE", "kw", "amarillo", 540, 1480, t - 0.5, size=72, rot=-3)
    tag(s, "T", t)
    s = S.scene(S.w("Tú qué opinas"), bg="papel", enter="pageflip")
    fz(s, "cu", REF, 972, (60, 500, 960, 760), at=s.start + 0.02, frm="B", kb=S.peek("Y por eso"), scale=1.08)
    t = S.w("Doom tiene razón")
    s.text("tr", "¿DOOM TIENE RAZÓN?", "ttl", "rojo", 540, 1450, t - 0.4, size=110, rot=-4, misreg=True)
    s.sfx("ding", t, -6)
    s = S.scene(S.w("Y por eso"), bg="tinta", enter="cut")
    fz(s, "tb", VUELA, 38.6, at=s.start + 0.02, kb=S.t1, pos="50% 50%", scale=1.2)
    t = S.w("frente a esa tumba")
    s.text("ft", "FRENTE A ESA TUMBA", "kw", "amarillo", 540, 560, t - 0.3, size=96, rot=-4)
