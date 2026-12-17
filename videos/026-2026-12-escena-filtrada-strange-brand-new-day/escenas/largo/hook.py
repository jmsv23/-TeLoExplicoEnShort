"""HOOK: Doom caza a los que pueden detener las incursiones; el siguiente es Strange. Promesa: 6 momentos."""
from esc_largo._k import tag, still, full, REC


def build(S):
    s = S.scene(S.t0, bg="doom", enter="cut", color="doom")
    full(s, "dm", "doom-salon-verde", S.t0 + 0.02, S.peek("Y en la escena"), scale=1.12, label="TRÁILER OFICIAL")
    t = S.w("está cazando")
    s.text("ca", "¡LOS ESTÁ CAZANDO!", "kw", "amarillo", 960, 930, t, size=96, rot=-3)
    s.speed("sp0", t, mode="radial", dur=0.5)
    t = S.w("detener las incursiones")
    s.cinta("inc", "INCURSIONES", color="multi", top=150, rot=-4, at=t)

    s = S.scene(S.w("Y en la escena"), bg="rojo", enter="whip")
    still(s, "bnd", "bnd-spidey", (110, 70, 1700, 940), s.start + 0.02, kb=S.peek("el siguiente es"), scale=1.1, pos="50% 35%")
    tag(s, "F", s.start + 0.2)
    t = S.w("post-créditos filtrada")
    s.text("pc", "ESCENA POST-CRÉDITOS", "ttl", "amarillo", 960, 900, t, size=110, rot=-4, misreg=True)
    t = S.w("del reestreno")
    s.sello("re", "REESTRENO", 1520, 300, t, color="heroe", rot=-8, size=80)

    s = S.scene(S.w("el siguiente es"), bg="multi", enter="halftone", color="multi")
    full(s, "rs", "strange-rompe-espejo", s.start + 0.02, S.peek("Dura apenas"), scale=1.16, label=REC)
    t = S.w("Doctor Strange")
    s.text("ds", "¿EL SIGUIENTE?", "ttl", "amarillo", 960, 920, t, size=150, rot=-5, misreg=True, zoom=True)
    s.sfx("braam", t, -6)

    s = S.scene(S.w("Dura apenas"), bg="tinta", enter="ink")
    full(s, "sd", "sotano-dos", s.start + 0.02, S.peek("Te la voy"), scale=1.12, label=REC)
    t = S.w("minuto y medio")
    s.text("mm", "1:30 MIN", "ttl", "amarillo", 360, 220, t, size=120, rot=-5)
    t = S.w("Sanctum Sanctorum")
    s.cinta("ss", "SANCTUM SANCTORUM", color="tinta", top=800, rot=-4, at=t)
    t = S.w("los nombres")
    s.text("nh", "¿QUÉ NOMBRES?", "kw", "rojo", 1400, 230, t, size=90, rot=-3)

    s = S.scene(S.w("Te la voy"), bg="papel", enter="pageflip")
    t = S.w("seis momentos")
    s.text("6m", "6 MOMENTOS", "ttl", "rojo", 960, 230, t, size=200, rot=-4, misreg=True, zoom=True)
    for k, (f, x) in enumerate([("wong-escudos", 60), ("strange-rompe-espejo", 520), ("strange-lista", 980), ("explosion-verde", 1440)]):
        still(s, f"r{k}", f, (x, 450, 420, 240), t + 0.3 + 0.25 * k, frm="B")
    t = S.w("Hulk")
    for k in range(4):
        s.out(f"r{k}", t - 0.3)
    s.img("hk", "hulk-ruffalo.jpg", 240, 400, 660, 400, t - 0.25, frm="L", rot=-3, label="HULK")
    t = S.w("Capitana Marvel")
    s.img("cm", "capitana-marvel-the-marvels.jpg", 1020, 400, 660, 400, t - 0.2, frm="R", rot=3, label="CAPITANA MARVEL", pos="50% 30%")
    t = S.w("no aparecen")
    s.text("na", "¿DÓNDE ESTÁN?", "ono", "amarillo", 960, 920, t, rot=-6)
