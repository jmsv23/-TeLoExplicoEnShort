from esc_short_01._k import tag, tv


def build(S):
    s = S.scene(S.t0, bg="multi", enter="halftone", color="multi")
    tv(s, "es", 53.2, S.t0 + 0.02, S.t1 - S.t0 + 0.3, pos="50% 45%")
    tag(s, "C", S.t0 + 0.1)
    s.text("2a", "2 AÑOS", "ttl", "amarillo", 540, 480, S.t0 + 0.05, size=170, rot=-5, misreg=True)
    t = S.w("el villano del juego")
    s.text("vj", "DE VILLANO…", "kw", "papel", 540, 1460, t, size=90, rot=-3)
    t = S.w("sin que nadie pudiera usarlo")
    s.text("nu", "…SIN SER JUGABLE", "kw", "rojo", 540, 1640, t, size=80, rot=-3)
