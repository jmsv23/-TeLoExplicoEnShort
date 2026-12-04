"""ESCENA 2 · Doom contra el mundo: Magneto y la máscara (CONFIRMADO). Clip con sonido «Él es dolor». Remite al video del 27-nov."""
from esc_largo._k import tag, tv, fz, clipsc, TGV, VUELA


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="cut")
    fz(s, "cb", VUELA, 2.5, at=S.t0 + 0.02, kb=S.peek("Frente a él"), scale=1.15)
    s.cap("c1", "CORTE. UN CAMPO DE BATALLA", S.t0 + 0.2, left=60, top=60, width=900)
    t = S.w("máscara de metal")
    s.text("mm", "CAPUCHA VERDE · MÁSCARA DE METAL", "kw", "amarillo", 960, 950, t, size=70, rot=-3)
    s = S.scene(S.w("Frente a él"), bg="doom", enter="whip", color="doom")
    fz(s, "mg", VUELA, 1.6, at=s.start + 0.02, kb=S.clip(0)["start"], scale=1.12, pos="50% 40%")
    t = S.w("todo el metal del mundo")
    s.text("tm", "TODO EL METAL DEL MUNDO", "kw", "papel", 960, 940, t, size=84, rot=-3)

    s, c = clipsc(S, 0, cap="«ÉL ES DOLOR. ÉL ES EXTINCIÓN»", cap_at=0.5)
    tag(s, "C", c["start"] + 0.2)

    s = S.scene(S.w("Magneto levanta"), bg="tinta", enter="cut")
    tv(s, "jl", TGV, 6.2, s.start, S.peek("Y Doom, sin moverse") - s.start + 0.1)
    t = S.w("Un centímetro")
    s.text("1c", "1 CM", "ttl", "amarillo", 300, 860, t, size=130, rot=-5)
    t = S.w("Dos")
    s.text("2c", "2 CM", "ttl", "amarillo", 620, 860, t, size=130, rot=-5)
    t = S.w("ojos verdes")
    s.text("ov", "¡OJOS VERDES!", "ono", "doom", 1450, 200, t, rot=-6)
    s = S.scene(S.w("Y Doom, sin moverse"), bg="doom", enter="ink", color="doom")
    tv(s, "vu", TGV, 8.6, s.start, S.peek("Por qué Magneto") - s.start + 0.1)
    t = S.w("en su lugar")
    s.text("cl", "¡CLANK!", "ono", "rojo", 1500, 860, t, rot=-6)
    s.sfx("slam", t, -6)

    s = S.scene(S.w("Por qué Magneto"), bg="papel", enter="pageflip")
    s.img("vv", "doom-mascara.jpg", 120, 180, 820, 560, s.start + 0.05, frm="L", rot=-3, label="VIDEO DEL 27 DE NOV.")
    t = S.w("cuadro por cuadro")
    s.text("cc", "YA LO DESARMAMOS", "kw", "heroe", 1400, 300, t, size=80, rot=-3)
    t = S.w("la teoría más fuerte")
    tag(s, "T", t)
    t = S.w("la sostiene la magia")
    s.text("sm", "LA SOSTIENE LA MAGIA", "ttl", "doom", 1400, 560, t, size=100, rot=-4, misreg=True)
    t = S.w("el magnetismo no sirve")
    s.sello("ns", "MAGNETISMO: 0", 1400, 860, t, color="rojo", rot=-8, size=90)
