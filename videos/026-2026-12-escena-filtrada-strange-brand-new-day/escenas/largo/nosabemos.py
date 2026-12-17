"""LO QUE NO SABEMOS: si los capturan, si Hulk y Marvel siguen vivos, si sale en Latinoamérica. Doomsday 18-dic."""
from esc_largo._k import tag, still, full, REC


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="ink")
    t = S.w("no sabemos")
    s.text("ns", "LO QUE NO SABEMOS", "ttl", "amarillo", 960, 200, t - 0.2, size=150, rot=-4, misreg=True)
    t = S.w("de verdad fueron capturados")
    still(s, "ej", "escudos-juntos", (260, 340, 1400, 600), t - 0.8, kb=S.peek("Si Hulk"), frm="B", label=REC)
    s.text("q1", "¿CAPTURADOS?", "ono", "amarillo", 1500, 900, t, rot=-6)

    s = S.scene(S.w("Si Hulk"), bg="rojo", enter="whip")
    s.img("h1", "hulk-ruffalo.jpg", 160, 200, 740, 480, s.start + 0.05, frm="L", rot=-3, label="HULK")
    s.img("h2", "capitana-marvel-the-marvels.jpg", 1020, 200, 740, 480, s.start + 0.2, frm="R", rot=3, label="CAPITANA MARVEL", pos="50% 30%")
    t = S.w("siguen vivos")
    s.text("sv", "¿SIGUEN VIVOS?", "ttl", "amarillo", 960, 830, t, size=130, rot=-4)
    t = S.w("quitó su poder")
    s.text("qp", "¿SIN PODER?", "kw", "papel", 960, 980, t, size=80, rot=-3)

    s = S.scene(S.w("Y si la escena"), bg="heroe", enter="halftone")
    t = S.w("Latinoamérica")
    s.text("lat", "¿EN LATINOAMÉRICA?", "ttl", "amarillo", 960, 500, t - 0.4, size=150, rot=-4, misreg=True, zoom=True)

    s = S.scene(S.w("Lo que sí sabemos"), bg="doom", enter="ink", color="doom")
    still(s, "dd", "doom-salon-verde", (110, 70, 1700, 940), s.start + 0.02, kb=S.t1, scale=1.12, label="AVENGERS: DOOMSDAY")
    tag(s, "C", s.start + 0.2)
    t = S.w("dieciocho de diciembre")
    s.text("18", "18 DE DICIEMBRE", "ttl", "amarillo", 960, 880, t, size=150, rot=-4, misreg=True)
    t = S.w("reparto oficial")
    s.sello("ro", "FUERA DEL REPARTO OFICIAL", 960, 220, t - 0.4, color="rojo", rot=-4, size=64)
    t = S.w("como prisioneros")
    s.text("pr", "¿PRISIONEROS?", "ono", "papel", 1500, 560, t, rot=-6)
