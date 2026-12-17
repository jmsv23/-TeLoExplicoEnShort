from esc_short_01._k import tag, still


def build(S):
    s = S.scene(S.t0, bg="rojo", enter="ink", color="rojo")
    still(s, "hm", "comic-house-of-m-1", (90, 300, 900, 1380), S.t0 + 0.02, kb=S.peek("Los Russo"), frm="B", rot=2)
    t = S.w("reescribió la realidad")
    s.text("rr", "REESCRIBIÓ LA REALIDAD", "kw", "papel", 540, 560, t, size=80, rot=-3)
    t = S.w("House of M")
    s.text("dm", "DINASTÍA DE M", "ttl", "amarillo", 540, 1560, t, size=110, rot=-4, misreg=True)
    t = S.w("Los Russo")
    s = S.scene(t, bg="multi", enter="whip", color="multi")
    still(s, "rs", "russo-hermanos", (0, 0, 1080, 1920), t + 0.02, kb=S.t1, pos="50% 35%", scale=1.12, frm="B")
    tag(s, "C", t + 0.1)
    t = S.w("acaban de admitir")
    s.text("ad", "LO ADMITIERON", "ttl", "amarillo", 540, 1350, t, size=120, rot=-4)
    t = S.w("toma algo")
    s.sello("ds", "ESTÁ EN DOOMSDAY", 540, 1620, t, color="rojo", rot=-6, size=90)
