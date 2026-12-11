from esc_short_02._k import tag, fz, still, REF, TRO


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="whip")
    still(s, "fg", "feige-rdj.jpg", (0, 0, 1080, 1920), S.t0 + 0.02, kb=S.peek("No es una variante"), pos="78% 30%")
    s.cap("kf", "KEVIN FEIGE", S.t0 + 0.1, left=60, top=420, width=520)
    t = S.w("Es Victor von Doom")
    s.text("vd", "«ES VICTOR VON DOOM»", "kw", "amarillo", 540, 1500, t - 0.2, size=86, rot=-3)
    tag(s, "C", t + 0.2)
    s = S.scene(S.w("No es una variante"), bg="doom", enter="cut", color="doom")
    fz(s, "dt", TRO, 25.0, at=s.start + 0.02, kb=S.t1, pos="50% 50%", scale=1.15)
    t = S.w("variante de Tony")
    s.sello("nv", "NO ES TONY", 540, 600, t, color="rojo", rot=-6, size=120)
    s.sfx("slam", t, -6)
    t = S.w("Robert Downey Junior")
    s.text("rdj", "AUNQUE SEA RDJ", "kw", "amarillo", 540, 1500, t, size=90, rot=-3)
