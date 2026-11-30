from esc_short_01._k import tag, still, tv
import lib as L

BOX = (0, 560, 1080, 800)


def build(S):
    s = S.scene(S.t0, bg="doom", enter="ink", color="doom")
    tv(s, "tn", 7.0, S.t0 + 0.02, S.peek("Es magia") - S.t0, box=BOX, pos="40% 50%")
    t = S.w("tentáculos verdes")
    s.text("tv", "¡TENTÁCULOS!", "ono", "amarillo", 540, 1500, t, rot=-6)
    t = S.w("la vuelven a pegar")
    s.text("ck", "¡CLANK!", "ono", "rojo", 540, 420, t, rot=6)
    s = S.scene(S.w("Es magia"), bg="multi", enter="halftone", color="multi")
    s.text("em", "¡ES MAGIA!", "ttl", "amarillo", 540, 460, s.start + 0.02, size=180, rot=-5, misreg=True, zoom=True)
    s.sfx("braam", s.start, -5)
    still(s, "pv", "puno-verde", (40, 660, 1000, 560), s.start + 0.3, kb=S.peek("Y la magia"), frm="B", pos="40% 50%", scale=1.15)
    t = S.w("Los directores")
    tag(s, "C", t)
    s.cinta("ew", "LOS RUSSO · ENTERTAINMENT WEEKLY", color="rojo", top=1260, rot=-4, at=t, left=-40)
    t = S.w("muy oscura y antigua")
    s.globo("ci", "«UNA MAGIA MUY OSCURA Y ANTIGUA»", 60, 1380, 960, 280, t - 0.3, size=66, rot=-2)
    s = S.scene(S.w("Y la magia"), bg="rojo", enter="whip")
    s.obj("mg", L.magnet(300), 280, 900, s.start + 0.05, how="pop", rot=-10)
    still(s, "mv", "mascara-verde", (560, 700, 480, 420), s.start + 0.2, frm="R", pos="40% 50%")
    s.text("vs", "VS", "ttl", "amarillo", 540, 900, s.start + 0.3, size=160, rot=-6)
    t = S.w("no obedece")
    s.text("mm", "MAGIA > MAGNETISMO", "ttl", "papel", 540, 1360, t, size=78, rot=-3, misreg=True)
    s.shake("mg", t + 0.2, amp=16)
