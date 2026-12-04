from esc_short_01._k import tag, tv, fz, VUELA, M31, TRO, CEN

# Cierre en bucle: «¿para qué llama Steve al rayo?» → regresa al rayo del cuadro 0.


def build(S):
    s = S.scene(S.t0, bg="multi", enter="halftone", color="multi")
    fz(s, "tr", TRO, 24.8, at=S.t0 + 0.02, kb=S.peek("Entonces"), scale=1.15, pos="50% 50%")
    tag(s, "T", S.t0 + 0.1)
    t = S.w("traer de vuelta")
    s.text("rv", "¿REVIVIR A SU FAMILIA?", "kw", "papel", 540, 420, t, size=80, rot=-3)
    t = S.w("para impedirlo")
    s.sello("im", "STEVE LO IMPIDE", 540, 1500, t, color="rojo", rot=-6, size=90)
    s = S.scene(S.w("Entonces"), bg="tinta", enter="cut")
    fz(s, "mf", CEN, 0.6, at=None, pos="62% 50%")
    tv(s, "mj", CEN, 0.55, s.start, min(0.95, S.t1 - s.start + 0.3), pos="62% 50%")
    t = S.w("llama Steve al rayo")
    s.text("pq", "¿PARA QUÉ?", "ttl", "amarillo", 540, 600, t - 0.3, size=170, rot=-5, misreg=True)
