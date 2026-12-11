"""CAP. 7 · 2024-2025 · El emperador: Hechicero Supremo (Blood Hunt) y One World Under Doom."""
from esc_largo._k import tag, still, cap_anio, FULL


def build(S):
    cap_anio(S, "2024 · 2025", "El emperador", bg="doom", n=7)

    s = S.scene(S.w("En Blood Hunt"), bg="multi", enter="pageflip", color="multi")
    tag(s, "K", s.start + 0.1)
    still(s, "hs", "comic-doom-hechicero-supremo", FULL, s.start + 0.02, kb=S.peek("No lo devuelve"), scale=1.12, pos="40% 40%")
    s.cap("bh", "BLOOD HUNT · 2024", s.start + 0.2, left=1300, top=60, width=560)
    t = S.w("Hechicero Supremo")
    s.text("hsu", "HECHICERO SUPREMO", "ttl", "amarillo", 960, 900, t, size=120, rot=-4, misreg=True)
    t = S.w("invasión de vampiros")
    s.text("vp", "¡VAMPIROS!", "ono", "rojo", 1500, 380, t, rot=-6)
    t = S.w("la promesa de devolverlo")
    s.globo("pd", "«TE LO DEVUELVO DESPUÉS»", 120, 140, 760, 200, t - 0.2, size=52)

    s = S.scene(S.w("No lo devuelve"), bg="doom", enter="ink", color="doom")
    still(s, "ow", "comic-one-world-under-doom", (120, 30, 660, 1020), s.start + 0.05, frm="L", pos="50% 25%", label="ONE WORLD UNDER DOOM · 2025", kb=S.peek("Los héroes tienen"))
    s.sello("nd", "NO LO DEVUELVE", 1340, 160, s.start + 0.1, color="rojo", rot=-7, size=84)
    t = S.w("Latveria Unida")
    s.text("lu", "LATVERIA UNIDA", "ttl", "amarillo", 1340, 400, t, size=120, rot=-4, misreg=True, zoom=True)
    t = S.w("Prohíbe la guerra")
    s.text("g1", "✕ GUERRA", "kw", "papel", 1340, 620, t, size=80, rot=-3)
    t = S.w("Da salud gratis")
    s.text("g2", "SALUD GRATIS", "kw", "heroe", 1340, 760, t, size=80, rot=-3)
    t = S.w("Educación gratis")
    s.text("g3", "EDUCACIÓN GRATIS", "kw", "heroe", 1340, 900, t, size=80, rot=-3)

    s = S.scene(S.w("Los héroes tienen"), bg="tinta", enter="cut")
    still(s, "tr", "doom-catedral", FULL, s.start + 0.02, kb=S.t1, scale=1.18)
    t = S.w("que gobierna mejor que ellos")
    s.text("gm", "GOBIERNA MEJOR QUE ELLOS", "ttl", "amarillo", 960, 200, t, size=100, rot=-3, misreg=True)
    t = S.w("a veces tiene razón")
    s.text("tr2", "A VECES… TIENE RAZÓN", "ttl", "papel", 960, 920, t, size=110, rot=-4, misreg=True, zoom=True)
    s.sfx("braam", t, -5)
