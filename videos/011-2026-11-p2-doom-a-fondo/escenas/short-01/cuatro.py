"""Debate + final en bucle: vuelve a RDJ buscando a Doom."""
from esc_short_01._k import tv


def build(S):
    s = S.scene(S.t0, bg="rojo", enter="cut")
    tv(s, "mk", 67.2, S.t0 + 0.02, S.peek("Y ahora ya sabes") - S.t0 + 0.1, pos="50% 45%")
    s.text("jo", "¿JUGARLO…", "ttl", "amarillo", 540, 480, S.t0 + 0.05, size=120, rot=-4, misreg=True)
    t = S.w("o a odiar")
    s.text("od", "…U ODIARLO?", "ttl", "papel", 540, 1500, t, size=120, rot=-4, misreg=True)
    t = S.w("Viene por su trono")
    s.text("vt", "VIENE POR SU TRONO", "kw", "amarillo", 540, 1700, t, size=80, rot=-3)
    s = S.scene(S.w("Y ahora ya sabes"), bg="tinta", enter="cut")
    tv(s, "rdj2", 5.0, s.start + 0.02, S.t1 - s.start + 0.9, pos="47% 50%")
    t = S.w("a quién buscaba")
    s.text("qb", "¿A QUIÉN BUSCABA?", "ttl", "amarillo", 540, 480, t, size=110, rot=-4, misreg=True, zoom=True)
