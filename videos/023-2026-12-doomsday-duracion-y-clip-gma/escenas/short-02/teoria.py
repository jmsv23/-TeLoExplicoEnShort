import lib as L
from esc_short_01._k import tag, fz, GMA, DYW, BIG


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="ink")
    fz(s, "gb", GMA, 34.6, at=S.t0 + 0.02, kb=S.peek("Teoría de fans"), pos="50% 40%", scale=1.18)
    s.text("bq", "¿YA NO QUEDA BOURBON?", "kw", "amarillo", 540, 1620, S.t0 + 0.05, size=74, rot=-3)
    s = S.scene(S.w("Teoría de fans"), bg="multi", enter="cut", color="multi")
    tag(s, "T", s.start + 0.05)
    fz(s, "wv", DYW, 36.5, at=s.start + 0.02, kb=S.peek("Si es él"), pos="50% 40%", scale=1.15)
    t = S.w("tiene garras")
    s.obj("cl", L.claws(360), 540, 1500, t - 0.2, how="pop", rot=-10)
    s.text("snk", "¡SNIKT!", "ono", "amarillo", 540, 560, t, rot=-6)
    s.sfx("braam", t, -6)
    s = S.scene(S.w("Si es él"), bg="tinta", enter="cut")
    fz(s, "g0", GMA, 10.8, at=s.start + 0.02, kb=S.t1, pos="45% 50%", scale=1.15)
    s.text("wq", "¿WOLVERINE?", "ttl", "amarillo", 540, 1520, s.start + 0.05, size=150, rot=-5, misreg=True)
    t = S.w("más de lo que parece")
    s.sello("mm", "ESTE CLIP DICE MÁS", 540, 1720, t - 0.3, color="rojo", rot=-6, size=88)
