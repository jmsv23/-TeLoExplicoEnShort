"""CONCLUSIÓN: resumen rápido de los 4 hallazgos + lectura final + cuenta regresiva."""
from esc_largo._k import tag, still


def build(S):
    s = S.scene(S.w("Resumamos"), bg="papel", enter="pageflip")
    t = S.w("la magia la regresa")
    still(s, "a", "mascara-verde", (60, 80, 880, 440), t - 0.6, frm="L", label="MAGIA > MAGNETISMO")
    t = S.w("por orgullo")
    still(s, "b", "ojos-verdes", (980, 80, 880, 440), t - 0.6, frm="R", label="LA CARA QUEMADA")
    t = S.w("tal vez Xavier")
    s.img("c", "a-xavier.jpg", 60, 560, 880, 440, t - 0.2, frm="L", pos="50% 25%", label="¿EL PLAN DE XAVIER?")
    t = S.w("el brazo de Magneto")
    still(s, "d", "magneto-cabestrillo", (980, 560, 880, 440), t - 0.4, frm="R", pos="50% 35%", label="EL PRECIO: SU BRAZO")

    s = S.scene(S.w("Mi lectura final"), bg="doom", enter="ink", color="doom")
    tag(s, "L", s.start + 0.1)
    still(s, "dp", "doom-de-pie", (110, 70, 1700, 940), s.start + 0.02, kb=S.peek("Faltan"), scale=1.12, pos="50% 30%")
    t = S.w("dependa de la física")
    s.text("nf", "NINGÚN PODER FÍSICO", "kw", "papel", 960, 160, t, size=96, rot=-3)
    t = S.w("Ni el magnetismo")
    s.text("nm", "NI EL MAGNETISMO", "kw", "amarillo", 520, 880, t, size=70, rot=-3)
    t = S.w("ni el hacha de Thor")
    s.text("nh", "NI EL HACHA DE THOR", "kw", "amarillo", 1400, 880, t, size=70, rot=-3)
    s = S.scene(S.w("Faltan"), bg="doom", enter="cut", color="doom")
    s.img("lg", "doomsday-logo.png", 460, 160, 1000, 420, s.start + 0.05, frm="B")
    t = S.w("dieciocho de diciembre")
    s.text("18", "18 DE DICIEMBRE", "ttl", "amarillo", 960, 720, t, size=150, rot=-4, misreg=True)
    t = S.w("nadie le gana a Doom solo")
    s.text("ns", "NADIE LE GANA SOLO", "kw", "rojo", 960, 920, t, size=90, rot=-3, zoom=True)
