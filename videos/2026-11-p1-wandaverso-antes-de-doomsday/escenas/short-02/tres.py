from esc_short_01._k import still, clipsc


def build(S):
    s = S.scene(S.t0, bg="ceniza", enter="cut")
    still(s, "wa", "re/olsen-bruja-corona", (0, 0, 1080, 1920), S.t0 + 0.02, kb=S.clip(0)["start"], pos="50% 40%", scale=1.12, frm="B")
    s.text("fa", "¿FALTA ALGUIEN?", "kw", "papel", 540, 560, S.t0 + 0.05, size=90, rot=-3)
    t = S.w("Mamá")
    s.text("ma", "MAMÁ", "ttl", "rojo", 540, 1450, t, size=190, rot=-4, misreg=True)
    t = S.w("la tiene Doom")
    s.sello("ld", "LA TIENE DOOM", 540, 1720, t, color="doom", rot=-6, size=90)
    s.sfx("braam", t, -5)
    clipsc(S, 0, bg="doom-osc")
