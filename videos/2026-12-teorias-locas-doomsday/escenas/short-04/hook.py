from esc_short_04._k import tv, fz, CEN, REF


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="cut", color="rojo")
    fz(s, "f0", CEN, 9.6, at=None, pos="55% 50%")
    tv(s, "bt", CEN, 8.2, S.t0, 1.4, pos="55% 50%")
    s.zoom(S.t0 + 0.05, 1.1)
    s.text("q", "¿ERA", "ttl", "amarillo", 540, 560, S.t0 + 0.02, size=190, rot=-5, misreg=True)
    s.text("q2", "FALSO?", "ttl", "amarillo", 540, 780, S.t0 + 0.02, size=190, rot=-5, misreg=True)
    s.sfx("braam", S.t0 + 0.02, -6)
    t = S.w("y era un robot")
    s = S.scene(t, bg="tinta", enter="cut")
    fz(s, "rb", REF, 1040, at=None, kb=S.t1, pos="50% 50%", scale=1.15)
    s.text("ur", "¡UN ROBOT!", "ono", "amarillo", 540, 1500, t + 0.1, rot=-6)
