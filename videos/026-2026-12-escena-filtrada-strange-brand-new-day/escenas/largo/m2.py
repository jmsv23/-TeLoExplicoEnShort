"""MOMENTO 2/6 · El espejo: Strange atrapado en la Dimensión Espejo rompe el cristal."""
from esc_largo._k import tag, full, REC
import lib as L


def build(S):
    s = S.scene(S.t0, bg="multi", enter="halftone", color="multi")
    full(s, "em", "espejo-magia", S.t0 + 0.02, S.peek("Es Strange"), scale=1.16, label=REC)
    tag(s, "F", S.t0 + 0.3)
    t = S.w("viene de un espejo")
    s.text("ue", "¡UN ESPEJO!", "ttl", "amarillo", 960, 920, t, size=150, rot=-4, misreg=True)
    t = S.w("magia oscura")
    s.cinta("mo", "MAGIA OSCURA", color="multi", top=150, rot=-4, at=t)
    t = S.w("golpeando el cristal")
    s.text("bm", "¡BAM!", "ono", "papel", 1500, 500, t, rot=-6)
    s.shake("em", t, amp=14)

    s = S.scene(S.w("Es Strange"), bg="multi", enter="whip", color="multi")
    full(s, "de", "dimension-espejo", s.start + 0.02, S.peek("Golpea una"), scale=1.14, label=REC)
    t = S.w("Dimensión Espejo")
    s.text("dme", "DIMENSIÓN ESPEJO", "ttl", "amarillo", 960, 900, t, size=130, rot=-4, misreg=True)
    t = S.w("realidad paralela")
    s.globo("rp", "UNA REALIDAD PARALELA", 1100, 150, 680, 180, t, size=56)

    s = S.scene(S.w("Golpea una"), bg="rojo", enter="cut")
    full(s, "rs", "strange-rompe-espejo", s.start + 0.02, S.peek("Y no sale"), scale=1.2, label=REC)
    s.text("b1", "¡BAM!", "ono", "amarillo", 360, 300, s.start + 0.1, rot=-8)
    t = S.w("dos veces")
    s.text("b2", "¡BAM!", "ono", "papel", 1560, 300, t, rot=6)
    t = S.w("rompe el espejo")
    s.text("cr", "¡KRASSH!", "ono", "amarillo", 960, 880, t, size=220, rot=-6)
    s.flash(t)
    s.shake("rs", t, amp=18)
    s.speed("sp", t, mode="radial", dur=0.6)

    s = S.scene(S.w("Y no sale"), bg="tinta", enter="ink")
    full(s, "sa", "strange-agitado", s.start + 0.02, S.t1, scale=1.14, label=REC)
    t = S.w("hechicero supremo")
    s.text("hs", "¿EL HECHICERO SUPREMO?", "kw", "papel", 960, 180, t, size=80, rot=-3)
    t = S.w("despeinado")
    s.sello("da", "AGITADO", 1500, 820, t, color="rojo", rot=-8, size=90)
    t = S.w("lleva días huyendo")
    s.text("hu", "HUYENDO", "ttl", "amarillo", 520, 860, t, size=170, rot=-5, misreg=True, zoom=True)
