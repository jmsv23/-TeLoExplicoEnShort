from esc_short_01._k import tag, still


def build(S):
    s = S.scene(S.t0, bg="heroe", enter="halftone")
    tag(s, "C", S.t0 + 0.05)
    still(s, "mj", "mascara-jalon", (0, 560, 1080, 800), S.t0 + 0.02, kb=S.t1, scale=1.25, pos="45% 50%")
    t = S.w("sí se mueve")
    s.text("sm", "¡SE MUEVE!", "ono", "amarillo", 540, 1520, t, rot=-6)
    t = S.w("Su poder funciona")
    s.text("pf", "SU PODER SÍ FUNCIONA", "kw", "papel", 540, 440, t, size=80, rot=-3)
