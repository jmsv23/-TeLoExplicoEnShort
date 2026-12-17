"""MOMENTO 5/6 · «No contra esto». Ni el Sanctum aguanta; reunir a los maestros."""
from esc_largo._k import tag, still, full, REC


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="ink")
    full(s, "ws", "wong-santuario", S.t0 + 0.02, S.peek("Y Strange le responde"), scale=1.12, label=REC)
    tag(s, "F", S.t0 + 0.3)
    t = S.w("regresó antes")
    s.globo("ra", "¿POR QUÉ NO VOLVISTE ANTES?", 140, 140, 900, 180, t - 0.4, size=54)
    t = S.w("más protegido del universo")
    s.text("mp", "EL LUGAR MÁS PROTEGIDO DEL UNIVERSO", "kw", "amarillo", 960, 900, t - 0.5, size=72, rot=-3)

    s = S.scene(S.w("Y Strange le responde"), bg="rojo", enter="whip")
    full(s, "nc", "strange-no-contra", s.start + 0.02, S.peek("Fíjate en eso"), scale=1.16, label=REC)
    t = S.w("No contra esto")
    s.text("nce", "«NO CONTRA ESTO»", "ttl", "amarillo", 960, 880, t, size=150, rot=-5, misreg=True, zoom=True)
    s.sfx("braam", t, -6)
    t = S.w("nada que haya visto")
    s.globo("nv", "«NADA QUE HAYA VISTO ANTES»", 140, 140, 900, 180, t - 0.4, size=54)

    s = S.scene(S.w("Fíjate en eso"), bg="papel", enter="pageflip")
    t = S.w("Dormammu")
    s.text("d1", "DORMAMMU", "kw", "tinta", 420, 300, t, size=80, rot=-4)
    t = S.w("Thanos")
    s.text("d2", "THANOS", "kw", "rojo", 960, 300, t, size=90, rot=3)
    t = S.w("Bruja Escarlata")
    s.text("d3", "LA BRUJA ESCARLATA", "kw", "tinta", 1500, 300, t, size=70, rot=-3)
    t = S.w("un poder así")
    s.text("np", "¿NUNCA HABÍA VISTO ALGO ASÍ?", "ttl", "rojo", 960, 680, t - 0.4, size=100, rot=-4, misreg=True)

    s = S.scene(S.w("Su plan"), bg="multi", enter="halftone", color="multi")
    full(s, "sd", "sotano-dos", s.start + 0.02, S.t1, scale=1.14, x=40, label=REC)
    t = S.w("todos los maestros")
    s.text("tm", "REUNIR A LOS MAESTROS", "kw", "amarillo", 960, 900, t, size=86, rot=-3)
    t = S.w("ya es tarde")
    s.text("yt", "¡YA ES TARDE!", "ttl", "rojo", 960, 220, t, size=160, rot=-5, misreg=True, zoom=True)
