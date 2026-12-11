"""HOOK: Kirby dibuja a la Muerte → RDJ (clip Comic-Con) → Doom ya fue Iron Man → ¿qué hay debajo de la máscara?"""
from esc_largo._k import tag, still, clipsc, FULL


def build(S):
    s = S.scene(S.t0, bg="papel", enter="cut")
    still(s, "kc", "doom-comic-clasico", (560, 60, 800, 1000), S.t0 + 0.02, kb=S.peek("Le puso armadura"), frm="B", pos="50% 30%", scale=1.15)
    s.text("62", "1962", "ttl", "rojo", 300, 300, S.t0 + 0.1, size=200, rot=-6, misreg=True)
    t = S.w("Jack Kirby")
    s.cap("jk", "JACK KIRBY", t, left=1400, top=120, width=440)
    t = S.w("a la Muerte")
    s.text("mu", "¡LA MUERTE!", "ono", "tinta", 1560, 860, t, rot=-7)
    s.sfx("braam", t, -6)

    s = S.scene(S.w("Le puso armadura"), bg="doom", enter="ink", color="doom")
    still(s, "dm", "doom-mascara", FULL, s.start + 0.02, kb=S.peek("Sesenta y cuatro"), scale=1.2, pos="50% 40%")
    s.text("ar", "ARMADURA", "kw", "papel", 400, 200, s.start + 0.1, size=90, rot=-4)
    t = S.w("capucha verde")
    s.text("cv", "CAPUCHA VERDE", "kw", "amarillo", 1500, 200, t, size=90, rot=-3)
    t = S.w("máscara de hierro")
    s.text("mh", "MÁSCARA DE HIERRO", "ttl", "papel", 960, 900, t, size=120, rot=-4, misreg=True)
    t = S.w("cualquier rastro de piedad")
    s.sello("sp", "SIN PIEDAD", 1500, 620, t, color="rojo", rot=-9, size=90)
    s.shake("dm", t, amp=10)

    s = S.scene(S.w("Sesenta y cuatro años"), bg="tinta", enter="whip")
    still(s, "rc", "rdj-mascara-comiccon", FULL, s.start + 0.02, kb=S.clip(0)["start"], pos="45% 35%", scale=1.15)
    s.text("64", "64 AÑOS DESPUÉS", "kw", "amarillo", 960, 150, s.start + 0.1, size=100, rot=-3)
    t = S.w("el hombre que fue Iron Man")
    s.text("im", "¿EL HOMBRE QUE FUE IRON MAN?", "ttl", "papel", 960, 920, t, size=100, rot=-3, misreg=True)

    s, c = clipsc(S, 0, cap="COMIC-CON · JULIO 2024", cap_at=0.5)
    tag(s, "C", c["start"] + 0.3)
    s.text("nm", "«NEW MASK, SAME TASK»", "kw", "amarillo", 960, 960, c["end"] - 2.6, size=80, rot=-3)

    s = S.scene(S.w("Y lo más curioso"), bg="rojo", enter="cut")
    still(s, "iim", "comic-infamous-iron-man", (620, 40, 680, 1000), s.start + 0.05, kb=S.peek("Esta es la historia"), frm="B", pos="50% 20%", scale=1.1)
    t = S.w("no es la primera vez")
    s.text("np", "NO ES LA PRIMERA VEZ", "kw", "amarillo", 330, 300, t, size=72, rot=-4)
    t = S.w("la misma persona")
    s.text("dim", "DOOM = IRON MAN", "ttl", "papel", 1620, 800, t, size=110, rot=-6, misreg=True)
    s.sfx("slam", t, -4)

    s = S.scene(S.w("Esta es la historia"), bg="doom", enter="halftone", color="doom")
    still(s, "pst", "doom-poster", (120, 60, 640, 960), s.start + 0.05, frm="L", pos="50% 30%", kb=S.peek("Un villano que Marvel"))
    s.text("vvd", "VÍCTOR VON DOOM", "ttl", "amarillo", 1320, 300, S.w("Víctor von Doom"), size=120, rot=-4, misreg=True)
    t = S.w("seis décadas")
    for k, (iid, x) in enumerate([("comic-ff5-portada", 820), ("comic-secret-wars-1", 1090), ("comic-infamous-iron-man", 1360), ("comic-one-world-under-doom", 1630)]):
        still(s, f"cv{k}", iid, (x, 520, 250, 380), t + 0.2 * k, frm="B", rot=(-4 + 3 * k), pos="50% 20%")
    s.text("6d", "+60 AÑOS REESCRIBIÉNDOLO", "kw", "papel", 1300, 980, t + 0.3, size=64, rot=-3)
    t = S.w("una vida nueva")
    s.pulse("vvd", t)

    s = S.scene(S.w("Y todas terminan"), bg="tinta", enter="ink")
    still(s, "ov", "doom-ojos-verdes", FULL, s.start + 0.02, kb=S.t1, scale=1.25, pos="50% 50%")
    t = S.w("qué hay debajo")
    s.text("qd", "¿QUÉ HAY DEBAJO DE LA MÁSCARA?", "ttl", "amarillo", 960, 920, t, size=100, rot=-3, misreg=True, zoom=True)
    s.sfx("braam", t, -5)
