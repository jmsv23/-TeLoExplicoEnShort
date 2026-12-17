from esc_short_01._k import tv, fz, VUELA, CEN


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="cut", color="heroe")
    t_cut = S.t0 + 0.95
    fz(s, "f0", CEN, 0.6, at=None, pos="62% 50%")
    tv(s, "ry", CEN, 0.55, S.t0, 0.95, pos="62% 50%")
    s.zoom(S.t0 + 0.05, 1.1)
    s.text("q", "¿STEVE", "ttl", "amarillo", 540, 560, S.t0 + 0.02, size=170, rot=-5, misreg=True)
    s.text("q2", "LO MATÓ?", "ttl", "amarillo", 540, 760, S.t0 + 0.02, size=170, rot=-5, misreg=True)
    s.sfx("braam", S.t0 + 0.02, -6)
    s = S.scene(t_cut, bg="tinta", enter="cut")
    fz(s, "tb0", VUELA, 38.6, at=None, pos="50% 50%")
    s.text("q3", "¿STEVE LO MATÓ?", "kw", "amarillo", 540, 560, t_cut + 0.02, size=96, rot=-4)
    t = S.w("hijo de Doctor Doom")
    s.sello("hd", "AL HIJO DE DOOM", 540, 1500, t, color="doom", rot=-6, size=90)
    s.kenburns("tb0", t_cut + 0.05, S.t1, scale=1.18)
