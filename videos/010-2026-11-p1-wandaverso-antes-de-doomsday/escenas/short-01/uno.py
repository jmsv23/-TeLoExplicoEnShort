from esc_short_01._k import tag, still


def build(S):
    s = S.scene(S.t0, bg="rojo", enter="whip", color="rojo")
    still(s, "a", "re/olsen-bruja-corona", (0, 0, 1080, 1920), S.t0 + 0.02, kb=S.peek("Y en los cómics"), pos="50% 40%", frm="B")
    s.text("sp", "SU PODER", "ttl", "amarillo", 540, 1500, S.t0 + 0.05, size=170, rot=-4, misreg=True)
    t = S.w("Y en los cómics")
    s = S.scene(t, bg="papel", enter="pageflip")
    still(s, "cc", "comic-childrens-crusade", (90, 260, 900, 1400), t + 0.02, kb=S.peek("a punto"), frm="B", rot=-2, scale=1.22, y=-60)
    tag(s, "K", t + 0.1)
    t = S.w("Latveria")
    s.cinta("lt", "LATVERIA", "rojo", 1500, -5, t)
    t = S.w("sin memoria")
    s.text("sm", "SIN MEMORIA", "kw", "papel", 540, 1720, t, size=80, rot=-3)
    t = S.w("a punto")
    s = S.scene(t, bg="doom", enter="whip", color="doom")
    still(s, "bo", "comic-doom-wanda-boda", (0, 420, 1080, 1080), t + 0.02, kb=S.peek("para quedarse"), frm="B", scale=1.25)
    s.text("ca", "¿CASARSE CON DOOM?", "ttl", "amarillo", 540, 600, t + 0.1, size=76, rot=-4)
    t = S.w("para quedarse")
    s.text("mg", "…POR SU MAGIA", "ono", "rojo", 540, 1650, t, rot=-6)
