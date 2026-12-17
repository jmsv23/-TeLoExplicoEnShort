from esc_short_01._k import tag, tv, fz, still, FT, BIG


def build(S):
    # segundo 0: Doom vivo (tráiler final) + pregunta enorme
    s = S.scene(S.t0, bg="doom", enter="cut", color="doom")
    t_mm = S.peek("media hora menos")
    fz(s, "d0", FT, 84.9, at=None, pos="50% 40%")
    tv(s, "dv", FT, 84.0, S.t0, 1.0, pos="50% 40%")
    s.zoom(S.t0 + 0.05, 1.1)
    s.text("q", "¿SOLO", "ttl", "amarillo", 540, 1480, S.t0 + 0.02, size=150, rot=-5, misreg=True)
    s.text("q2", "2:31?", "ttl", "papel", 540, 1700, S.t0 + 0.02, size=260, rot=-5, misreg=True)
    s.sfx("braam", S.t0 + 0.02, -6)
    s.kenburns("d0", S.t0 + 1.0, t_mm, scale=1.15)
    t = S.w("dos horas")
    s.text("dh", "2 H 31 MIN", "kw", "amarillo", 540, 520, t, size=96, rot=-3)
    # «media hora menos que Endgame»
    s = S.scene(S.w("media hora menos"), bg="rojo", enter="whip")
    still(s, "eg", "endgame-trailer", (40, 640, 1000, 562), s.start + 0.02, kb=S.t1, frm="B", scale=1.08)
    s.text("m30", "-30 MIN", "ttl", "amarillo", 540, 500, s.start + 0.05, size=220, rot=-6, misreg=True, zoom=True)
    t = S.w("Endgame")
    s.sello("eg2", "QUE ENDGAME", 540, 1420, t, color="heroe", rot=-6, size=80)
