from esc_short_04._k import tag, fz, still, REF


def build(S):
    s = S.scene(S.t0, bg="multi", enter="whip", color="multi")
    fz(s, "dm", REF, 1210, at=S.t0 + 0.02, kb=S.peek("En los cómics"), pos="50% 50%", scale=1.15)
    tag(s, "T", S.t0 + 0.1)
    t = S.w("tiene base")
    s.text("tb", "Y TIENE BASE", "kw", "amarillo", 540, 1500, t, size=96, rot=-3)
    s = S.scene(S.w("En los cómics"), bg="papel", enter="pageflip")
    still(s, "db", "doombots-comic.jpg", (0, 0, 1080, 1920), s.start + 0.02, kb=S.peek("El Doom real"), pos="50% 50%", scale=1.1)
    tag(s, "K", s.start + 0.1)
    t = S.w("un Doombot")
    s.text("dbt", "DOOMBOT", "ttl", "amarillo", 540, 1450, t, size=180, rot=-5, misreg=True)
    s.sfx("bam", t, -6)
    t = S.w("idéntico a él")
    s.sello("se", "SEÑUELO IDÉNTICO", 540, 1680, t, color="rojo", rot=-6, size=76)
    s = S.scene(S.w("El Doom real"), bg="doom", enter="cut", color="doom")
    fz(s, "dr", REF, 1060, at=s.start + 0.02, kb=S.t1, pos="50% 50%", scale=1.12)
    t = S.w("seguía con su plan")
    s.text("sp", "SEGUÍA CON SU PLAN", "kw", "amarillo", 540, 1500, t, size=90, rot=-3)
