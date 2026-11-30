from esc_short_01._k import still, clipsc


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="ink")
    still(s, "vv", "vq-vision", (0, 0, 1080, 1920), S.t0 + 0.02, kb=S.clip(0)["start"], pos="50% 40%", scale=1.15, frm="B")
    t = S.w("se apaga")
    s.text("sa", "VISIÓN SE APAGA", "ttl", "rojo", 540, 1500, t, size=110, rot=-4, misreg=True)
    s, c = clipsc(S, 0)
    s.text("cap", "«YA PERDIMOS A MAMÁ»", "kw", "amarillo", 540, 1600, c["start"] + 0.9, size=78, rot=-3)
    t = S.w("Juntos")
    s = S.scene(t, bg="heroe", enter="whip", color="heroe")
    still(s, "ab", "vq-abrazo", (0, 0, 1080, 1920), t + 0.02, kb=S.t1, pos="45% 50%", scale=1.15, frm="B")
    s.flash(t + 0.1)
    t = S.w("le devuelven la vida")
    s.text("dv", "¡LO REVIVEN!", "ono", "amarillo", 540, 1500, t, rot=-6)
