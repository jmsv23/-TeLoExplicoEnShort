from esc_short_03._k import tv, fz, M31, REF


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="cut", color="heroe")
    fz(s, "f0", M31, 25.6, at=None, pos="45% 50%")
    tv(s, "mj", M31, 24.9, S.t0, 0.85)
    s.zoom(S.t0 + 0.05, 1.1)
    s.text("q", "¿STEVE", "ttl", "amarillo", 540, 560, S.t0 + 0.02, size=170, rot=-5, misreg=True)
    s.text("q2", "MALVADO?", "ttl", "rojo", 540, 760, S.t0 + 0.02, size=170, rot=-5, misreg=True)
    s.sfx("braam", S.t0 + 0.02, -6)
    t = S.w("levantar el Mjolnir")
    s.text("lm", "¿PODRÍA LEVANTAR EL MJOLNIR?", "kw", "papel", 540, 1500, t - 0.3, size=72, rot=-3)
    s.kenburns("f0", S.t0 + 0.9, S.t1, scale=1.15)
