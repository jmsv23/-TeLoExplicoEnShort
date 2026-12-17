"""DETALLE 1 · «Él es dolor. Él es extinción» (abre el bucle del plan)."""
from esc_largo._k import tag, tv, clipsc, still, SPOT


def build(S):
    s = S.scene(S.w("Detalle uno"), bg="heroe", enter="halftone")
    still(s, "mv", "magneto-ventana", (110, 70, 1700, 940), s.start + 0.02, kb=S.clip(0)["start"], pos="70% 40%", scale=1.15)
    t = S.w("la frase")
    s.text("lf", "LA FRASE", "ttl", "amarillo", 600, 880, t, size=150, rot=-4)
    t = S.w("Magneto habla")
    s.globo("gh", "…", 1240, 160, 300, 160, t, size=80)

    s, c = clipsc(S, 0, cap="«ÉL ES DOLOR. ÉL ES EXTINCIÓN»", cap_at=0.4)

    s = S.scene(S.w("Él es dolor"), bg="doom", enter="ink", color="doom")
    tag(s, "C", s.start + 0.1)
    s.text("do", "DOLOR", "ttl", "papel", 560, 360, S.w("dolor"), size=200, rot=-5, misreg=True)
    s.text("ex", "EXTINCIÓN", "ttl", "rojo", 1260, 560, S.w("extinción"), size=200, rot=-4, misreg=True)
    s.sfx("stamp", S.peek("Doom responde"), -6)
    t = S.w("Yo soy Doom")
    still(s, "dp", "doom-de-pie", (560, 640, 800, 400), t - 0.2, frm="B", pos="50% 35%", label="«YO SOY DOOM»")

    s = S.scene(S.w("La frase está confirmada"), bg="papel", enter="pageflip")
    t = S.w("a quién se la dice")
    s.text("aq", "¿A QUIÉN SE LO DICE?", "kw", "rojo", 960, 160, t, size=96, rot=-3)
    t = S.w("Equis Men")
    s.img("xm", "a-xavier.jpg", 220, 300, 520, 620, t - 0.1, frm="L", label="¿X-MEN?", rot=-3)
    t = S.w("Vengadores")
    s.img("av", "a-cap.jpg", 1180, 300, 520, 620, t - 0.1, frm="R", label="¿VENGADORES?", rot=3)
    t = S.w("Parece un plan")
    s.sello("pl", "¡HAY UN PLAN!", 960, 620, t, color="rojo", rot=-8, size=96)
    s.sfx("braam", t, -6)
