"""TEORÍA 8 · Doom mata a todos los Kang. Feige: cambio de villano (CONFIRMADO); secuencia (TEORÍA). Medidor 1."""
from esc_largo._k import tag, tv, fz, still, titulo, medidor, REF, TRO


def build(S):
    s = S.scene(S.t0, bg="multi", enter="whip", color="multi")
    fz(s, "kg", REF, 1228, at=None, kb=S.peek("Kevin Feige"), scale=1.12)
    titulo(s, 8, "DOOM MATA A TODOS LOS KANG", S.t0 + 0.2)
    t = S.w("Qué pasó con Kang")
    s.text("qk", "¿Y KANG?", "ttl", "amarillo", 960, 180, t, size=160, rot=-5, misreg=True)
    s = S.scene(S.w("Kevin Feige"), bg="tinta", enter="cut")
    still(s, "fg", "feige-rdj.jpg", (0, 0, 1920, 1080), None, kb=S.peek("La teoría dice"), frm="B", pos="70% 30%")
    tag(s, "C", s.start + 0.1)
    t = S.w("cambiar a Kang por Doom")
    s.text("kd", "KANG → DOOM", "ttl", "amarillo", 600, 300, t, size=150, rot=-5, misreg=True)
    t = S.w("antes de despedir")
    s.text("ad", "ANTES DE DESPEDIR A MAJORS", "kw", "papel", 600, 860, t, size=70, rot=-3)

    s = S.scene(S.w("La teoría dice"), bg="multi", enter="cut", color="multi")
    still(s, "kc", "consejo-kangs.jpg", (0, 0, 1920, 1080), None, kb=S.peek("Una forma brutal"), frm="B", pos="40% 40%")
    tag(s, "T", s.start + 0.1)
    t = S.w("uno por uno")
    s.text("uu", "UNO POR UNO", "kw", "amarillo", 1450, 160, t, size=96, rot=-3)
    t = S.w("todas las variantes de Kang")
    s.text("tv", "¡TODOS LOS KANG!", "ono", "rojo", 1450, 880, t, rot=-6)
    s.sfx("bam", t, -6)
    s = S.scene(S.w("Una forma brutal"), bg="doom", enter="cut", color="doom")
    fz(s, "dt", TRO, 25.0, at=None, kb=S.peek("El problema"), scale=1.12)
    t = S.w("nuevo jefe")
    s.text("nj", "HAY NUEVO JEFE", "ttl", "amarillo", 960, 930, t - 0.3, size=140, rot=-4, misreg=True)
    s.sfx("braam", t, -6)

    s = S.scene(S.w("El problema"), bg="papel", enter="pageflip")
    fz(s, "kg2", REF, 1228, (60, 160, 1000, 640), at=None, frm="L", rot=-3)
    t = S.w("necesita a su actor")
    s.text("na", "SIN ACTOR, SIN KANG", "kw", "rojo", 1440, 220, t, size=76, rot=-3)
    t = S.w("Medidor de pistas")
    medidor(s, "m8", 1, t)
