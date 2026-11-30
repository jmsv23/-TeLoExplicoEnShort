from esc_short_01._k import still


def build(S):
    s = S.scene(S.t0, bg="heroe", enter="cut", color="heroe")
    still(s, "ab", "vq-abrazo", (0, 0, 1080, 1920), S.t0 + 0.02, kb=S.peek("Los dos"), pos="45% 50%", scale=1.2, frm="B")
    s.text("hv", "LOS HIJOS DE WANDA", "kw", "papel", 540, 600, S.t0 + 0.05, size=96, rot=-3)
    t = S.w("siguen vivos")
    s.text("sv", "¡SIGUEN VIVOS!", "ttl", "amarillo", 540, 1500, t, size=130, rot=-4, misreg=True)
    t = S.w("Los dos")
    s.sello("ld", "LOS DOS", 540, 1720, t, color="rojo", rot=-6, size=100)
