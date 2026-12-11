"""TEORÍA 4 · Otro actor bajo la máscara (TEORÍA). Medidor 1."""
from esc_largo._k import tag, tv, fz, still, titulo, medidor, REF, TRO, M31 as M31_SRC


def build(S):
    s = S.scene(S.t0, bg="doom", enter="cut", color="doom")
    fz(s, "mk", REF, 1210, at=None, kb=S.peek("Y que debajo"), scale=1.15)
    titulo(s, 4, "OTRO ACTOR BAJO LA MÁSCARA", S.t0 + 0.2)
    t = S.w("cara pública")
    tag(s, "T", t)
    t = S.w("Una tapadera")
    s.text("tp", "¿UNA TAPADERA?", "ttl", "amarillo", 960, 180, t, size=150, rot=-5, misreg=True)
    s.sfx("bam", t, -6)
    s = S.scene(S.w("Y que debajo"), bg="tinta", enter="cut")
    fz(s, "oj", REF, 305, at=None, kb=S.peek("El argumento"), scale=1.25)
    t = S.w("con otro actor")
    s.text("oa", "¿OTRO ACTOR?", "kw", "amarillo", 960, 930, t, size=110, rot=-3)

    s = S.scene(S.w("El argumento"), bg="ciencia", enter="cut", color="ciencia")
    fz(s, "dm", REF, 370, at=None, kb=S.peek("Y en los cómics"), scale=1.12)
    t = S.w("muchos años")
    s.text("ma", "UN VILLANO PARA AÑOS", "kw", "amarillo", 960, 930, t - 0.3, size=84, rot=-3)
    t = S.w("para siempre")
    s.text("ps", "RDJ NO ES ETERNO", "kw", "papel", 960, 160, t - 0.4, size=84, rot=3)

    s = S.scene(S.w("Y en los cómics"), bg="papel", enter="pageflip")
    fz(s, "df", REF, 515, (110, 60, 1700, 956), at=None, kb=S.peek("Pero todo lo oficial"), scale=1.1, frm="B")
    tag(s, "K", s.start + 0.2)
    t = S.w("está deforme")
    s.text("de", "¡DEFORME!", "ono", "rojo", 1500, 860, t, rot=-6)

    s = S.scene(S.w("Pero todo lo oficial"), bg="doom", enter="cut", color="doom")
    tv(s, "of", M31_SRC, 4.72, s.start, S.peek("Medidor de pistas") - s.start + 0.1)
    t = S.w("Secret Wars")
    s.text("sw", "DOOMSDAY + SECRET WARS", "kw", "amarillo", 960, 930, t - 0.5, size=80, rot=-3)
    t = S.w("Medidor de pistas")
    s = S.scene(t, bg="papel", enter="pageflip")
    fz(s, "oj2", REF, 1210, (60, 160, 1000, 640), at=t + 0.02, frm="L", rot=-3)
    medidor(s, "m4", 1, t + 0.1)
