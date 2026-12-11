from esc_short_01._k import tag, still, tv, BOX


def build(S):
    s = S.scene(S.t0, bg="doom", enter="ink", color="doom")
    tv(s, "fj", 60.5, S.t0 + 0.02, S.t1 - S.t0 + 0.4, pos="50% 45%")
    s.text("dd", "DOCTOR DOOM", "ttl", "amarillo", 540, 480, S.t0 + 0.05, size=130, rot=-4, misreg=True, zoom=True)
    t = S.w("Por fin jugable")
    tag(s, "C", t)
    s.text("pj", "¡POR FIN JUGABLE!", "ono", "papel", 540, 1480, t, size=110, rot=-5)
    t = S.w("ocho de enero")
    s.sello("8e", "8 DE ENERO", 540, 1700, t, color="rojo", rot=-6, size=100)
