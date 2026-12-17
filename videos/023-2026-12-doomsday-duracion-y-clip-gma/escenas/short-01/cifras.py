from esc_short_01._k import tag, still, fz, FT, BIG


def build(S):
    # BBFC
    s = S.scene(S.t0, bg="heroe", enter="halftone", color="heroe")
    fz(s, "eg", FT, 98.5, at=S.t0 + 0.02, kb=S.peek("Infinity War"), scale=1.12, pos="50% 50%")
    tag(s, "C", S.t0 + 0.1)
    s.cinta("bb", "BBFC · REINO UNIDO · 12A", color="rojo", top=1560, rot=-4, at=S.t0 + 0.2, left=-40)
    s.text("151", "151 MIN", "ttl", "amarillo", 540, 560, S.peek("clasificación"), size=170, rot=-4, misreg=True)
    # Infinity War vs Endgame
    s = S.scene(S.w("Infinity War"), bg="papel", enter="cut")
    still(s, "iw", "infinity-war-trailer", (40, 300, 1000, 600), s.start + 0.02, frm="L", kb=S.peek("ni siquiera"), pos="50% 50%")
    s.text("iwt", "INFINITY WAR 2:29", "kw", "tinta", 540, 960, s.start + 0.1, size=84, rot=-3)
    t = S.w("Endgame")
    still(s, "eg2", "endgame-trailer", (40, 1060, 1000, 600), t - 0.1, frm="R", pos="50% 50%")
    s.text("egt", "ENDGAME 3:01", "kw", "rojo", 540, 1720, t + 0.1, size=96, rot=-3)
    # ni siquiera es la segunda
    s = S.scene(S.w("ni siquiera"), bg="multi", enter="halftone", color="multi")
    tag(s, "L", s.start + 0.05)
    s.text("ns", "¡NI SIQUIERA", "ttl", "amarillo", 540, 700, s.start + 0.05, size=140, rot=-5, misreg=True)
    s.text("ns2", "LA 2.ª MÁS LARGA!", "ttl", "papel", 540, 900, s.start + 0.25, size=120, rot=-5, misreg=True)
    s.sfx("braam", s.start + 0.05, -6)
    fz(s, "dd", FT, 84.9, (90, 1080, 900, 560), at=s.start + 0.3, kb=S.peek("Wakanda Forever"), frm="B", pos="50% 40%")
    s.text("d231", "DOOMSDAY 2:31", "ttl", "doom", 540, 1720, s.start + 0.5, size=110, rot=-5, misreg=True)
    t = S.w("Wakanda Forever")
    s = S.scene(t - 0.05, bg="papel", enter="whip")
    still(s, "wf", "wakanda-forever-trailer", (40, 300, 1000, 600), s.start + 0.02, frm="L", kb=S.t1, pos="50% 40%")
    s.text("wft", "WAKANDA FOREVER 2:41", "kw", "tinta", 540, 960, s.start + 0.1, size=78, rot=-3)
    t = S.w("Eternals")
    still(s, "et", "eternals-trailer", (40, 1060, 1000, 600), t - 0.1, frm="R", pos="50% 50%")
    s.text("ett", "ETERNALS 2:37", "kw", "rojo", 540, 1720, t + 0.1, size=90, rot=-3)
    t = S.w("duran más")
    s.sello("dm", "¡DURAN MÁS!", 540, 990, t, color="rojo", rot=-7, size=100)
