from esc_short_01._k import still, clipsc


def build(S):
    s = S.scene(S.t0, bg="doom-osc", enter="cut", color="doom")
    still(s, "wr", "re/visionquest-wanda-revive", (0, 0, 1080, 1920), S.t0 + 0.02, kb=S.peek("Vino"), pos="50% 45%", scale=1.2, frm="B")
    s.text("nr", "DOOM NO LA RESCATÓ", "kw", "papel", 540, 620, S.t0 + 0.05, size=96, rot=-3)
    t = S.w("Vino")
    s = S.scene(t, bg="doom", enter="whip", color="doom")
    still(s, "dc", "doom-rdj-mascara", (0, 0, 1080, 1920), t + 0.02, kb=S.clip(0)["start"], pos="50% 45%", scale=1.15, frm="B")
    t = S.w("robarle algo")
    s.text("ra", "VINO A ROBARLE ALGO", "ttl", "rojo", 540, 1500, t, size=96, rot=-4, misreg=True)
    s.sfx("braam", t, -5)
    s, c = clipsc(S, 0, bg="doom-osc")
    s.text("ps", "«TU PODER SERÁ MÍO»", "kw", "amarillo", 540, 1600, c["start"] + 4.6, size=84, rot=-3)
