"""PREGUNTA DE DEBATE: ¿villano o el único que tuvo razón?"""
from esc_largo._k import still, FULL


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="ink")
    still(s, "tr", "doom-salon-verde", FULL, S.t0 + 0.02, kb=S.peek("Doom es el villano"), scale=1.15)
    t = S.w("Un tirano que conquistó")
    s.text("ti", "UN TIRANO…", "kw", "papel", 400, 200, t, size=100, rot=-4)
    t = S.w("se enfrentó a los héroes")
    s.text("he", "…CONTRA LOS HÉROES…", "kw", "heroe", 1400, 420, t, size=80, rot=-3)
    t = S.w("por su madre y por su pueblo")
    s.text("ms", "…POR SU MADRE Y SU PUEBLO", "ttl", "amarillo", 960, 900, t, size=96, rot=-3, misreg=True)

    s = S.scene(S.w("Doom es el villano"), bg="rojo", enter="cut")
    s.text("vi", "¿VILLANO?", "ttl", "papel", 520, 440, s.start + 0.05, size=200, rot=-6, misreg=True)
    t = S.w("tuvo razón")
    s.text("ra", "¿O TUVO RAZÓN?", "ttl", "amarillo", 1400, 680, t, size=170, rot=-5, misreg=True, zoom=True)
    s.sfx("slam", t, -4)
    t = S.w("Déjamelo en los comentarios")
    s.cap("cm", "DÉJAMELO EN LOS COMENTARIOS", t, left=480, top=900, width=960)
    t = S.w("lo complica todavía más")
    s.shake("ra", t, amp=10)
