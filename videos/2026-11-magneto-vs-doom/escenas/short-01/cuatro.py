from esc_short_01._k import still, tv

BOX = (0, 560, 1080, 800)


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="cut")
    tv(s, "mn", 6.3, S.t0 + 0.02, S.t1 - S.t0 + 0.9, box=BOX, pos="45% 50%")
    t = S.w("con qué brazo")
    s.text("qb", "¿CON QUÉ BRAZO?", "ttl", "amarillo", 540, 460, t, size=110, rot=-4, misreg=True)
    t = S.w("Míralo otra vez")
    s.text("mo", "↺ MÍRALO OTRA VEZ", "kw", "papel", 540, 1500, t, size=80, rot=-3, zoom=True)
