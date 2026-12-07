"""HOOK: el trato (LECTURA: ser Spider-Man) → clip con la cita → no es una pelea → la pista en la pared."""
from esc_largo._k import toma, clipsc, tag, foto


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="cut")
    toma(s, "mg", "miguel-cara", S.peek("al otro Miles"))
    s.text("mo", "MIGUEL OFRECE…", "kw", "amarillo", 960, 930, S.t0 + 0.1, size=110, rot=-3)

    s = S.scene(S.w("al otro Miles"), bg="multi", enter="whip", color="multi")
    toma(s, "om", "merodeador-mascara", S.peek("lo único"))
    s.text("ot", "AL OTRO MILES", "ttl", "papel", 620, 900, s.start + 0.15, size=130, rot=-4, misreg=True)

    s = S.scene(S.w("lo único"), bg="tinta", enter="cut")
    toma(s, "ar", "arana-a", S.peek("ser Spider-Man"))
    t = S.w("ser Spider-Man")
    s = S.scene(t, bg="rojo", enter="cut")
    toma(s, "sp", "arana-d", S.peek("El precio"))
    s.text("ss", "SER SPIDER-MAN", "ttl", "amarillo", 960, 900, t + 0.05, size=170, rot=-4, misreg=True)
    tag(s, "L", t + 0.3)
    s.sfx("braam", t, -6)

    s = S.scene(S.w("El precio"), bg="rojo", enter="whip")
    toma(s, "pr", "miles-atado", S.clip(0)["start"])
    s.text("ep", "¿EL PRECIO?", "kw", "papel", 960, 160, s.start + 0.05, size=120, rot=-3)
    t = S.w("Entregar a Miles")
    s.text("em", "ENTREGAR A MILES", "ttl", "amarillo", 960, 910, t, size=150, rot=-4, misreg=True)
    s.zoom(t, 1.1)

    s, c = clipsc(S, 0)
    tag(s, "C", c["start"] + 0.4, x=330, y=150)

    s = S.scene(S.w("Ese es el momento"), bg="multi", enter="cut", color="multi")
    toma(s, "az", "azotea-trato", S.peek("del tráiler"))
    s.text("mi", "EL MOMENTO MÁS IMPORTANTE", "kw", "amarillo", 960, 920, s.start + 0.3, size=90, rot=-3)
    s = S.scene(S.w("del tráiler"), bg="tinta", enter="cut")
    toma(s, "ti", "titulo", S.peek("Y no es una pelea"))
    s = S.scene(S.w("Y no es una pelea"), bg="tinta", enter="whip")
    toma(s, "pe", "ataque", S.peek("Es un trato"))
    s.text("np", "NO ES UNA PELEA", "kw", "papel", 960, 900, s.start + 0.1, size=110, rot=-3)
    t = S.w("Es un trato")
    s = S.scene(t, bg="rojo", enter="cut")
    foto(s, "f1", "miguel-cara", (70, 130, 870, 800), t - 0.35, frm="L", rot=-2)
    foto(s, "f2", "otro-piensa", (980, 130, 870, 800), t - 0.35, frm="R", rot=2, pos="70% 50%")
    s.text("ut", "ES UN TRATO", "ttl", "amarillo", 960, 900, t, size=190, rot=-5, misreg=True)
    s.sfx("slam", t, -5)

    s = S.scene(S.w("Pero el mismo tráiler"), bg="multi", enter="cut")
    toma(s, "mv", "miguel-portales", S.peek("podría estar equivocado"))
    s.text("pi", "UNA PISTA ESCONDIDA", "kw", "amarillo", 960, 920, S.w("una pista"), size=100, rot=-3)
    s = S.scene(S.w("podría estar equivocado"), bg="tinta", enter="cut")
    toma(s, "mc", "miguel-vacio", S.peek("Está pintada"))
    s.text("eq", "¿MIGUEL SE EQUIVOCA?", "ttl", "papel", 960, 900, s.start + 0.1, size=130, rot=-4, misreg=True)
    tag(s, "L", s.start + 0.4)
    s = S.scene(S.w("Está pintada"), bg="multi", enter="cut")
    toma(s, "mu", "mural-vuelo", S.t1, zoom=1.25)
    s.text("ep", "EN UNA PARED", "kw", "amarillo", 480, 930, s.start + 0.2, size=100, rot=-3)
    t = S.w("en un segundo")
    s.sello("us", "PASA EN 1 SEGUNDO", 1380, 920, t - 0.2, color="rojo", rot=-5, size=76)
