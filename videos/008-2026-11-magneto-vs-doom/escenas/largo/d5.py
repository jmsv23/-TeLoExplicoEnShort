"""DETALLE 5 · La teoría de Xavier (cierra el bucle del plan). Nota por Patrick Stewart."""
from esc_largo._k import tag, still


def build(S):
    s = S.scene(S.w("Detalle cinco"), bg="heroe", enter="halftone")
    still(s, "me", "magneto-esfuerzo", (110, 70, 1700, 940), s.start + 0.02, kb=S.peek("La teoría más votada"), pos="50% 40%")
    t = S.w("para qué")
    s.text("pq", "¿PARA QUÉ?", "ttl", "amarillo", 960, 150, t, size=150, rot=-4)
    t = S.w("aplastaría la armadura")
    s.text("ap", "PODRÍA APLASTARLO…", "kw", "papel", 960, 820, t, size=80, rot=-3)
    t = S.w("directo a la cara")
    s.text("dc", "…PERO VA A LA CARA", "kw", "rojo", 960, 950, t, size=80, rot=-3)

    s = S.scene(S.w("La teoría más votada"), bg="multi", enter="halftone", color="multi")
    tag(s, "T", s.start + 0.1)
    s.text("tv", "LA TEORÍA MÁS VOTADA", "kw", "amarillo", 960, 960, s.start + 0.1, size=80, rot=-3, hold=1.6)
    t = S.w("casi tres mil")
    s.panel("rd", '<div style="padding:30px 40px;font:700 52px \'Comic Neue\';color:#0B0B14">r/MCUTheories<br><span style="font:400 120px Anton;color:#E8212B">▲ 2.7K</span></div>', 120, 160, 760, 360, "papel", -3, t - 0.3, "L")
    t = S.w("el profesor")
    s.img("xv", "a-xavier.jpg", 1040, 140, 620, 760, t - 0.2, frm="R", rot=3, label="XAVIER")
    t = S.w("entrar en su mente")
    s.text("em", "¡ENTRAR EN SU MENTE!", "kw", "amarillo", 560, 820, t, size=78, rot=-3)
    s.sfx("ding", t, -6)

    s = S.scene(S.w("Y tiene lógica"), bg="papel", enter="pageflip")
    still(s, "mc", "magneto-casco", (120, 120, 820, 820), s.start + 0.05, frm="L", pos="50% 40%", label="EL CASCO DE MAGNETO")
    t = S.w("no le lea la mente")
    s.globo("nl", "BLOQUEA A XAVIER", 1000, 200, 760, 180, t, size=58)
    t = S.w("la misma función")
    still(s, "md", "mascara-ojos", (1000, 460, 800, 460), t - 0.3, frm="R", label="¿LA MÁSCARA TAMBIÉN?")

    s = S.scene(S.w("El contrapunto"), bg="ceniza", enter="whip")
    tag(s, "T", s.start + 0.1)
    still(s, "pv", "puno-verde", (110, 70, 1700, 940), s.start + 0.02, kb=S.peek("Y aunque sea"), scale=1.15)
    t = S.w("está encantado")
    s.text("en", "CASCO ENCANTADO", "ttl", "doom", 960, 200, t, size=140, rot=-4, misreg=True)
    t = S.w("cómo terminó")
    s.text("fa", "¡FALLÓ!", "ono", "rojo", 1500, 900, t, rot=-6)

    s = S.scene(S.w("Y aunque sea teoría"), bg="tinta", enter="ink")
    s.img("ps", "a-xavier.jpg", 660, 120, 600, 740, s.start + 0.1, frm="B", label="SIR PATRICK STEWART")
    s.kenburns("ps", s.start + 0.3, S.t1, scale=1.06)
    t = S.w("último papel")
    s.text("up", "SU ÚLTIMO PAPEL", "kw", "papel", 960, 920, t, size=80, rot=-2, hold=1.4)
    t = S.w("Esto va por él")
    s.out("up", t - 0.1)
    s.text("vp", "VA POR ÉL", "ttl", "amarillo", 960, 960, t, size=110, rot=-2)
