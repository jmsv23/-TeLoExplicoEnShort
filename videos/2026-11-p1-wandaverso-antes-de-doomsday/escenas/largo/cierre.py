"""CIERRE · resumen + siguiente parada (p2 «Doom a fondo») + suscripción."""
from esc_largo._k import still


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="ink")
    still(s, "ol", "re/olsen-bruja-corona", (110, 70, 1700, 940), S.t0 + 0.02, kb=S.peek("Pero falta"), scale=1.12)
    t = S.w("tres series")
    s.text("ts", "3 SERIES + 1 PELÍCULA", "kw", "amarillo", 960, 140, t, size=80, rot=-3)
    t = S.w("en manos de Doom")
    s.text("md", "…EN MANOS DE DOOM", "ttl", "rojo", 960, 900, t, size=110, rot=-4, misreg=True)

    s = S.scene(S.w("Pero falta"), bg="doom", enter="whip", color="doom")
    still(s, "dk", "re/doom-comic-clasico", (110, 90, 600, 900), s.start + 0.02, frm="L", rot=-3)
    t = S.w("quién es este Doom")
    s.text("qd", "¿QUIÉN ES DOOM?", "ttl", "amarillo", 1280, 200, t, size=120, rot=-4, misreg=True)
    t = S.w("su magia")
    s.text("sm", "¿SU MAGIA?", "kw", "papel", 1280, 420, t, size=80, rot=-3)
    t = S.w("Tony Stark")
    s.text("ts2", "¿LA CARA DE TONY STARK?", "kw", "rojo", 1280, 600, t, size=66, rot=-3)
    t = S.w("Doom a fondo")
    s.cinta("pr", "PRÓXIMA PARADA: DOOM A FONDO", "rojo", 840, -4, t)
    t = S.w("Suscríbete")
    s.text("sb", "¡SUSCRÍBETE!", "ttl", "amarillo", 1280, 980, t, size=110, rot=-4, zoom=True)
