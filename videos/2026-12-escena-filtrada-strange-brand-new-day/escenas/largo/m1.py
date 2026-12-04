"""MOMENTO 1/6 · Un ruido en el sótano: Wong baja con los escudos encendidos."""
from esc_largo._k import tag, full, REC


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="ink")
    full(s, "sd", "sotano-dos", S.t0 + 0.02, S.peek("Wong escucha"), scale=1.1, pos="30% 50%", label=REC)
    tag(s, "F", S.t0 + 0.3)
    t = S.w("casi a oscuras")
    s.text("os", "EL SÓTANO DEL SANCTUM", "kw", "amarillo", 960, 930, t - 0.6, size=84, rot=-3)

    s = S.scene(S.w("Wong escucha"), bg="tinta", enter="cut")
    full(s, "wp", "wong-santuario", s.start + 0.02, S.peek("y por si acaso"), scale=1.14, label=REC)
    t = S.w("un ruido")
    s.text("ru", "¡CRRK!", "ono", "papel", 1500, 260, t, rot=-6)
    s.globo("hey", "¿HOLA?", 220, 160, 420, 160, t + 0.5, size=64)

    s = S.scene(S.w("y por si acaso"), bg="rojo", enter="whip")
    full(s, "we", "wong-escudos", s.start + 0.02, S.peek("No hay nadie"), scale=1.16, label=REC)
    t = S.w("escudos de magia")
    s.text("zz", "¡ZZAP!", "ono", "amarillo", 1550, 860, t, rot=-6)
    s.speed("sp", t, mode="radial", dur=0.5)
    t = S.w("círculos naranjas")
    s.zoom(t, 1.08)

    s = S.scene(S.w("No hay nadie"), bg="tinta", enter="cut")
    full(s, "sd2", "sotano-dos", s.start + 0.02, S.t1, scale=1.18, x=-60, pos="70% 50%", label=REC)
    t = S.w("Solo cajas")
    s.text("pa", "LIBROS · CAJAS · PANTALLAS", "kw", "papel", 960, 930, t, size=70, rot=-2)
    t = S.w("el ruido sigue")
    s.text("rs", "…Y EL RUIDO SIGUE", "ttl", "amarillo", 960, 220, t, size=120, rot=-4, misreg=True)
    s.shake("sd2", t, amp=10)
