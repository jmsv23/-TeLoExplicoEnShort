"""HOOK · Doom no la rescató, la despertó + promesa de 5 partes."""
from esc_largo._k import tag, still, clipsc


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="cut")
    still(s, "wr", "re/visionquest-wanda-revive", (0, 0, 1920, 1080), S.t0 + 0.02, kb=S.clip(0)["start"], frm="B", scale=1.15, pos="50% 40%")
    t = S.w("no la rescató")
    s.text("nr", "NO LA RESCATÓ…", "kw", "papel", 960, 150, t, size=100, rot=-3)
    t = S.w("La despertó")
    s.text("ld", "¡LA DESPERTÓ!", "ono", "rojo", 960, 900, t, rot=-6, hold=1.0)
    s.sfx("braam", t, -6)

    clipsc(S, 0, bg="doom-osc", cap="ESCENA POSCRÉDITOS · VISIONQUEST", cap_at=0.4)

    s = S.scene(S.w("Tu poder será mío"), bg="doom", enter="ink", color="doom")
    still(s, "dc", "re/tr-doom-cerca", (110, 70, 1700, 940), s.start + 0.02, kb=S.peek("Y para entender"), scale=1.12)
    s.globo("gl", "«TU PODER SERÁ MÍO»", 120, 90, 820, 190, s.start + 0.1, size=60, rot=-3)
    t = S.w("enterrada bajo una montaña")
    still(s, "wu", "mom-wundagore-monte", (1180, 600, 640, 380), t, frm="R", label="MONTE WUNDAGORE")
    t = S.w("No es un rescate")
    s.text("rc", "NO ES RESCATE", "kw", "papel", 700, 860, t, size=86, rot=-3)
    t = S.w("reclutamiento")
    s.sello("rl", "RECLUTAMIENTO", 960, 540, t, color="rojo", rot=-8, size=110)

    s = S.scene(S.w("Y para entender"), bg="papel", enter="pageflip")
    still(s, "bg0", "re/tr-doom-cerca", (560, 300, 800, 480), s.start + 0.05, frm="B")
    t = S.w("pieza que le falta")
    s.text("pz", "LA PIEZA QUE LE FALTA", "kw", "rojo", 960, 110, t, size=80, rot=-2)
    s.out("bg0", S.peek("tres series") - 0.1)
    t = S.w("tres series")
    still(s, "p1", "wandavision-poster", (90, 230, 400, 600), t, frm="L", label="1")
    still(s, "p2", "agatha-poster", (530, 230, 400, 600), t + 0.35, frm="B", label="2")
    still(s, "p3", "visionquest-poster", (970, 230, 400, 600), t + 0.7, frm="B", label="3")
    t = S.w("una película")
    still(s, "p4", "mom-poster", (1410, 230, 400, 600), t, frm="R", label="+1")
    t = S.w("cinco partes")
    s.text("5p", "5 PARTES", "ttl", "amarillo", 960, 940, t, size=150, rot=-4, misreg=True)

    s = S.scene(S.w("Y al final"), bg="multi", enter="halftone", color="multi")
    still(s, "rs", "russo-hermanos", (110, 70, 1000, 620), s.start + 0.02, kb=S.peek("en los cómics"), frm="L", pos="50% 30%", label="LOS HERMANOS RUSSO")
    t = S.w("acaban de admitir")
    s.text("ad", "¿QUÉ ADMITIERON?", "kw", "amarillo", 1450, 220, t, size=72, rot=-3)
    t = S.w("en los cómics")
    still(s, "hm", "comic-house-of-m-1", (1260, 330, 480, 700), t, frm="R", rot=4)
    t = S.w("muy mal")
    s.text("mm", "…MUY MAL", "ono", "rojo", 650, 880, t, rot=-6)
