from esc_short_01._k import still


def build(S):
    s = S.scene(S.t0, bg="doom-osc", enter="cut", color="doom")
    still(s, "bj", "doomsday-brujas-latveria", (0, 0, 1080, 1920), S.t0 + 0.02, kb=S.peek("Porque"), pos="50% 50%", scale=1.15, frm="B")
    t = S.w("Aliada")
    s.text("al", "¿ALIADA…", "ttl", "amarillo", 540, 520, t, size=120, rot=-4)
    t = S.w("prisionera")
    s.text("pr", "…O PRISIONERA?", "ttl", "rojo", 540, 720, t, size=110, rot=-4)
    t = S.w("Te leo")
    s.text("tl", "¡COMENTA!", "ono", "papel", 540, 1500, t, rot=-6)
    t = S.w("Porque")
    s = S.scene(t, bg="doom", enter="whip", color="doom")
    still(s, "wr", "re/visionquest-wanda-revive", (0, 0, 1080, 1920), t + 0.02, kb=S.t1, pos="50% 45%", scale=1.2, frm="B")
    t = S.w("no la rescató")
    s.text("nr", "DOOM NO LA RESCATÓ", "kw", "papel", 540, 620, t, size=96, rot=-3)
