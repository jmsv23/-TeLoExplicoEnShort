from esc_short_01._k import tag, fz, clipsc, GMA, BIG


def build(S):
    s = S.scene(S.t0, bg="papel", enter="pageflip")
    tag(s, "C", S.t0 + 0.1)
    s.text("co", "COMENTARIOS OFICIALES", "kw", "tinta", 540, 470, S.t0 + 0.1, size=74, rot=-3)
    s.globo("c1", "«GAMBIT HAS BEEN WAITING A LONG TIME FOR THIS»", 70, 640, 940, 330, S.peek("lo más votado"), size=58, rot=-2)
    s.text("lk", "36 MIL LIKES", "ttl", "rojo", 540, 1090, S.peek("lo más votado") + 0.4, size=120, rot=-4, misreg=True)
    t = S.w("no es el CGI")
    s.sello("nc", "NO ES EL CGI", 540, 1330, t, color="heroe", rot=-7, size=100)
    t = S.w("es Gambito")
    s = S.scene(t - 0.05, bg="rojo", enter="whip")
    fz(s, "gb", GMA, 34.0, (0, 300, 1080, 660), at=s.start + 0.02, kb=S.clip(0)["start"], frm="L", pos="50% 40%")
    s.text("lg", "¡LIGANDO!", "ono", "amarillo", 540, 960, S.w("ligando"), rot=-7)
    t = S.w("Yelena")
    fz(s, "yl", GMA, 36.4, (0, 980, 1080, 660), at=t - 0.15, kb=S.clip(0)["start"], frm="R", pos="50% 40%")
    s, c = clipsc(S, 0)
    s.text("cap", "«YA NO QUEDA BOURBON»", "kw", "amarillo", 540, 1620, c["start"] + 3.6, size=80, rot=-3)
