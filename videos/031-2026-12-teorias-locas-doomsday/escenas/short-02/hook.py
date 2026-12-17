from esc_short_02._k import tv, fz, M31, REF


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="cut", color="doom")
    fz(s, "f0", REF, 1210, at=None, kb=S.peek("Marvel ya respondió"), pos="50% 50%", scale=1.15)
    s.zoom(S.t0 + 0.05, 1.1)
    s.text("q", "¿ES TONY", "ttl", "amarillo", 540, 560, S.t0 + 0.02, size=170, rot=-5, misreg=True)
    s.text("q2", "STARK?", "ttl", "amarillo", 540, 760, S.t0 + 0.02, size=170, rot=-5, misreg=True)
    s.sfx("braam", S.t0 + 0.02, -6)
    t = S.w("Marvel ya respondió")
    s = S.scene(t, bg="tinta", enter="cut")
    fz(s, "tn", REF, 440, at=None, kb=S.t1, pos="70% 50%", scale=1.15)
    s.text("mr", "MARVEL YA RESPONDIÓ", "kw", "amarillo", 540, 1500, t + 0.05, size=86, rot=-3)
