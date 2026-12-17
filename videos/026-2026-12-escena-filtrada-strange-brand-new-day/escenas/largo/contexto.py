"""¿DE DÓNDE SALIÓ?: reestreno extendido, Francia 2-dic, celular, sin confirmar, EE. UU. 4-dic; dónde quedó Strange (clip MoM)."""
from esc_largo._k import tag, still, full, clipsc
import lib as L


def build(S):
    s = S.scene(S.t0, bg="heroe", enter="halftone")
    still(s, "bi", "bnd-imdb", (110, 70, 1700, 940), S.t0 + 0.02, kb=S.peek("En Francia"), scale=1.1, pos="50% 35%")
    t = S.w("versión extendida")
    s.text("ve", "VERSIÓN EXTENDIDA", "ttl", "amarillo", 960, 900, t, size=120, rot=-4, misreg=True)
    t = S.w("minutos nuevos")
    s.sello("mn", "+ MINUTOS NUEVOS", 1480, 230, t, color="rojo", rot=-8, size=70)
    tag(s, "C", t)

    s = S.scene(S.w("En Francia"), bg="papel", enter="pageflip")
    t = S.w("dos de diciembre")
    s.text("fr", "FRANCIA", "ttl", "tinta", 960, 260, s.start + 0.05, size=200, rot=-4)
    s.text("2d", "2 DE DICIEMBRE", "kw", "rojo", 960, 470, t, size=110, rot=-3, misreg=True)
    t = S.w("la grabó con el celular")
    s.globo("ce", "GRABADA CON CELULAR", 360, 620, 1200, 220, t - 0.2, size=64, rot=-2)
    s.text("ch", "¡CLICK!", "ono", "amarillo", 1600, 900, t + 0.3, rot=-6)

    s = S.scene(S.w("Así que esto"), bg="rojo", enter="whip")
    t = S.w("es una filtración")
    s.text("fi", "FILTRACIÓN", "ttl", "amarillo", 960, 300, t, size=230, rot=-5, misreg=True, zoom=True)
    s.sfx("stamp", t, -4)
    t = S.w("no la han confirmado")
    s.sello("nc", "SIN CONFIRMAR", 960, 560, t, color="tinta", rot=-6, size=110)
    t = S.w("traducciones del francés")
    s.text("tf", "TRADUCIDO DEL FRANCÉS", "kw", "papel", 960, 760, t, size=70, rot=-3)
    t = S.w("cuatro de diciembre")
    s.cinta("us", "EE. UU. · 4 DE DICIEMBRE", color="tinta", top=900, rot=-4, at=t)

    s = S.scene(S.w("Y para entender"), bg="multi", enter="halftone", color="multi")
    still(s, "so", "strange-mom-oficial", (110, 70, 1700, 940), s.start + 0.02, kb=S.clip(0)["start"], scale=1.12, pos="35% 30%")
    t = S.w("dónde dejamos")
    s.text("dd", "¿DÓNDE LO DEJAMOS?", "kw", "amarillo", 960, 920, t, size=96, rot=-3)

    s, c = clipsc(S, 0, cap="MULTIVERSO DE LA LOCURA (2022)", cap_at=0.4)
    tag(s, "C", c["start"] + 0.3)

    s = S.scene(c["end"], bg="multi", enter="cut", color="multi")
    full(s, "de", "dimension-espejo", s.start + 0.02, S.t1, scale=1.14, label="RECREACIÓN")
    t = S.w("Dimensión Oscura")
    s.cinta("dos", "DIMENSIÓN OSCURA", color="multi", top=150, rot=-4, at=t)
    t = S.w("una incursión")
    s.obj("gl", L.globe(260), 520, 600, t, how="pop")
    s.obj("gl2", L.globe(260), 1400, 600, t + 0.2, how="pop")
    s.text("bm", "¡CRASH!", "ono", "rojo", 960, 600, t + 0.6, rot=-6)
    t = S.w("no lo habíamos vuelto a ver")
    for n in ("gl", "gl2", "bm"):
        s.out(n, t - 0.2)
    s.text("nv", "DESAPARECIDO", "ttl", "amarillo", 960, 920, t, size=140, rot=-4, misreg=True)
