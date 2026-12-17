from esc_short_04._k import tag, tv, fz, REF, CEN


def build(S):
    s = S.scene(S.t0, bg="multi", enter="cut", color="multi")
    fz(s, "d1", REF, 370, (40, 300, 1000, 640), None, frm="L", pos="50% 40%")
    fz(s, "d2", REF, 1210, (40, 980, 1000, 640), at=S.t0 + 0.4, frm="R", pos="50% 40%")
    t = S.w("trajes distintos")
    t = S.w("son varios Doom")
    s.text("vd", "¿VARIOS DOOM?", "ttl", "amarillo", 540, 1760, t, size=130, rot=-4, misreg=True)
    s.sfx("bam", t, -6)
    s = S.scene(S.w("Tú lo ves capaz"), bg="tinta", enter="cut")
    fz(s, "dr", REF, 1036, at=s.start + 0.02, kb=S.peek("los Vengadores derrotan"), pos="50% 50%", scale=1.12)
    t = S.w("capaz")
    s.text("vc", "¿LO VES CAPAZ?", "ttl", "amarillo", 540, 500, t, size=120, rot=-4, misreg=True)
    t = S.w("demasiado fácil")
    s.text("df", "SI PIERDE MUY FÁCIL…", "kw", "papel", 540, 1500, t - 0.3, size=86, rot=-3)
    s = S.scene(S.w("los Vengadores derrotan"), bg="rojo", enter="cut")
    fz(s, "f9", CEN, 9.6, at=None, pos="55% 50%")
    tv(s, "bt", CEN, 8.2, s.start, 1.4, pos="55% 50%")
    t = S.w("era un robot")
    s.text("er", "¿ERA FALSO?", "ttl", "amarillo", 540, 600, t - 0.3, size=150, rot=-5, misreg=True)
