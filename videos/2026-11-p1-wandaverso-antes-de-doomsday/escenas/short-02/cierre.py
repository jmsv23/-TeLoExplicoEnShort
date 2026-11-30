from esc_short_01._k import still


def build(S):
    s = S.scene(S.t0, bg="doom", enter="whip", color="doom")
    still(s, "dc", "doom-rdj-mascara", (0, 0, 1080, 1920), S.t0 + 0.02, kb=S.peek("Porque"), pos="50% 45%", scale=1.12, frm="B")
    t = S.w("con ellos")
    s.text("ce", "¿CON SUS HIJOS…", "ttl", "amarillo", 540, 520, t, size=84, rot=-4)
    t = S.w("o con Doom")
    s.text("cd", "…O CON DOOM?", "ttl", "rojo", 540, 700, t, size=96, rot=-4)
    t = S.w("Porque")
    s = S.scene(t, bg="heroe", enter="whip", color="heroe")
    still(s, "ab", "vq-abrazo", (0, 0, 1080, 1920), t + 0.02, kb=S.t1, pos="45% 50%", scale=1.2, frm="B")
    t = S.w("siguen vivos")
    s.text("sv", "SIGUEN VIVOS", "ttl", "amarillo", 540, 1500, t, size=130, rot=-4, misreg=True)
