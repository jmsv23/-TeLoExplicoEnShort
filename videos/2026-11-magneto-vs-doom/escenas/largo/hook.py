"""HOOK: Magneto controla el metal, la máscara es de metal… y no se mueve. Clip del jalón + callback + promesa de 7 detalles."""
from esc_largo._k import tag, tv, clipsc, still


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="cut")
    still(s, "mg", "magneto-mano", (0, 0, 1920, 1080), S.t0 + 0.02, kb=S.peek("La máscara"), frm="B", scale=1.12, pos="45% 40%")
    t = S.w("controla todo el metal")
    s.text("ctm", "CONTROLA TODO EL METAL", "kw", "amarillo", 960, 930, t, size=96, rot=-3)
    s.speed("sp0", t, mode="radial", dur=0.5)
    s = S.scene(S.w("La máscara"), bg="doom", enter="whip", color="doom")
    still(s, "mk", "mascara-jalon", (110, 70, 1700, 940), s.start + 0.02, kb=S.peek("Y aun así"), scale=1.18)
    t = S.w("es de metal")
    s.text("edm", "¡ES DE METAL!", "ono", "papel", 1450, 900, t, rot=-6)
    s = S.scene(S.w("Y aun así"), bg="rojo", enter="cut")
    still(s, "ov", "ojos-verdes", (110, 70, 1700, 940), s.start + 0.02, kb=S.clip(0)["start"], scale=1.15)
    t = S.w("no se la pudo quitar")
    s.text("nq", "¿NO PUDO?", "ttl", "amarillo", 960, 900, t, size=170, rot=-5, misreg=True)
    s.sfx("braam", t, -6)

    s, c = clipsc(S, 0, cap="«YO SOY DOOM»", cap_at=0.6)
    tag(s, "C", c["start"] + 0.3)

    s = S.scene(S.w("Hace unos días"), bg="papel", enter="pageflip")
    s.img("ant", "a-magneto.jpg", 140, 140, 520, 680, s.start + 0.05, frm="L", label="DUELO 2", rot=-3)
    t = S.w("te dije")
    s.globo("gl", "¿MAGNETO VS LA ARMADURA DE DOOM?", 760, 140, 1000, 220, t, size=58, rot=-2)
    t = S.w("Ese sí sería")
    s.text("du", "¡ESE SÍ SERÍA UN DUELO!", "kw", "rojo", 1260, 520, t, size=78, rot=-3)
    t = S.w("lo acaba de mostrar")
    still(s, "pr", "mascara-verde", (760, 640, 960, 380), t - 0.1, frm="R", label="¡Y LO MOSTRARON!")
    s.sfx("ding", t, -6)

    s = S.scene(S.w("Es un spot"), bg="tinta", enter="ink")
    tv(s, "sp", 6.2, s.start + 0.02, S.peek("siete detalles") - s.start, slam=False)
    t = S.w("quince segundos")
    s.text("15", "15 SEGUNDOS", "ttl", "amarillo", 960, 940, t, size=140, rot=-4, misreg=True)
    s = S.scene(S.w("siete detalles"), bg="doom", enter="halftone", color="doom")
    s.text("7d", "7 DETALLES", "ttl", "papel", 960, 300, s.start + 0.05, size=220, rot=-4, misreg=True, zoom=True)
    for k,(f,x) in enumerate([("magneto-ventana",60),("mascara-verde",520),("ojos-verdes",980),("thor-rayo",1440)]):
        still(s, f"r{k}", f, (x, 520, 420, 240), s.start + 0.5 + 0.35 * k, frm="B")
    t = S.w("brazo roto")
    for k in range(4):
        s.out(f"r{k}", t - 0.45)
    still(s, "cab", "magneto-cabestrillo", (560, 500, 800, 450), t - 0.4, frm="B", pos="50% 35%", label="¿POR QUÉ ESTÁ ASÍ?")
    s.text("br", "¿EL BRAZO ROTO?", "ono", "rojo", 1500, 940, t + 0.3, rot=-6)
    t = S.w("uno por uno")
    s.pulse("7d", t)
