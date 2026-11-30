from esc_short_01._k import tag, still

BOX = (0, 560, 1080, 800)


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="cut")
    still(s, "pv", "puno-verde", BOX, S.t0 + 0.02, kb=S.peek("En el tráiler"), scale=1.2, pos="40% 50%")
    t = S.w("le salió caro")
    s.text("sc", "LE SALIÓ CARO", "ttl", "rojo", 540, 420, t, size=120, rot=-4, misreg=True)
    s = S.scene(S.w("En el tráiler"), bg="papel", enter="pageflip")
    tag(s, "C", s.start + 0.1)
    still(s, "cb", "magneto-cabestrillo", (0, 480, 1080, 960), s.start + 0.02, kb=S.peek("La teoría"), pos="50% 40%", scale=1.25, y=-40)
    t = S.w("cara golpeada")
    s.text("cg", "GOLPEADO", "kw", "rojo", 540, 1560, t, size=100, rot=-3)
    t = S.w("en cabestrillo")
    s.sello("cab", "¡CABESTRILLO!", 540, 1720, t, color="rojo", rot=-8, size=90)
    s.sfx("braam", t, -5)
    s = S.scene(S.w("La teoría"), bg="multi", enter="halftone", color="multi")
    tag(s, "T", s.start + 0.05)
    still(s, "pv2", "puno-verde", (40, 520, 1000, 560), s.start + 0.05, frm="L")
    still(s, "cb2", "magneto-cabestrillo", (40, 1120, 1000, 560), S.peek("se lo rompió") - 0.3, frm="R", pos="50% 35%")
    t = S.w("se lo rompió")
    s.text("cr", "¡CRACK!", "ono", "rojo", 540, 1080, t, rot=-8)
    s.shake("cb2", t, amp=18)
