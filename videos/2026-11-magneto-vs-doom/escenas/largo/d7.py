"""DETALLE 7 · Secret Wars 1984, Thor y Steve en Latveria (clip), filtración extendida y críticas."""
from esc_largo._k import tag, clipsc, still, RET, tv


def build(S):
    s = S.scene(S.w("Detalle siete"), bg="papel", enter="pageflip")
    tag(s, "K", s.start + 0.1)
    s.img("sw", "comic-secret-wars-1.jpg", 120, 80, 640, 920, s.start + 0.1, frm="L", rot=-3, label="SECRET WARS #1 · 1984")
    t = S.w("las caras")
    s.text("cc", "YA SE CONOCEN", "kw", "rojo", 1320, 180, t, size=90, rot=-3)
    t = S.w("del lado de los héroes")
    s.text("mh", "MAGNETO → HÉROES", "kw", "heroe", 1320, 420, t, size=80, rot=-2)
    t = S.w("encabezaba a los villanos")
    s.text("dv", "DOOM → VILLANOS", "kw", "doom", 1320, 600, t, size=80, rot=-2)
    s.img("bw", "lf/battleworld.jpg", 1060, 700, 520, 330, t + 0.4, frm="R", rot=3, label="MUNDO DE BATALLA")

    s = S.scene(S.w("Y el mismo spot"), bg="heroe", enter="whip")
    tag(s, "C", s.start + 0.1)
    still(s, "tl", "thor-rayo", (110, 70, 1700, 940), s.start + 0.02, kb=S.clip(0)["start"], scale=1.15)
    t = S.w("Thor y Steve Rogers")
    s.text("ts", "THOR + STEVE", "ttl", "amarillo", 960, 160, t, size=150, rot=-4)
    t = S.w("en Latveria")
    s.text("lv", "EN LATVERIA", "kw", "papel", 960, 920, t, size=90, rot=-3)

    s, c = clipsc(S, 0, bg="doom-osc")

    s = S.scene(S.w("Además"), bg="tinta", enter="ink")
    tag(s, "F", s.start + 0.1)
    still(s, "st", "thor-stormbreaker", (110, 70, 1700, 940), s.start + 0.02, kb=S.peek("Y no a todos"), scale=1.15)
    t = S.w("versión extendida")
    s.text("ve", "VERSIÓN EXTENDIDA", "kw", "amarillo", 960, 160, t, size=90, rot=-3)
    t = S.w("filtración, no material oficial")
    s.sello("nof", "NO ES OFICIAL", 1450, 880, t, color="rojo", rot=-8, size=80)

    s = S.scene(S.w("Y no a todos"), bg="rojo", enter="whip")
    still(s, "mt", "doom-de-pie", (1280, 620, 520, 400), s.start + 0.2, frm="R", rot=3, pos="50% 30%", label="EL SPOT")
    t = S.w("le reclamaron")
    s.globo("g1", "¡NOS SPOILEARON LA PELEA!", 140, 140, 900, 200, t, size=58, rot=-3)
    t = S.w("ya no hace falta")
    s.globo("g2", "YA NO HACE FALTA IR AL CINE", 820, 400, 960, 200, t, size=54, rot=2)
    t = S.w("Yo creo lo contrario")
    still(s, "ev", "ojos-verdes", (360, 640, 1200, 380), t, frm="B")
    t = S.w("qué pasa después")
    s.text("qp", "¿Y DESPUÉS?", "ono", "amarillo", 960, 960, t, rot=-6)
