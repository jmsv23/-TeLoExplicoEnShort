"""TEORÍA 5 · El Doom que derrotan es un Doombot (cómic + TEORÍA). Medidor 2."""
from esc_largo._k import tag, tv, fz, still, titulo, medidor, REF, CEN, TRO


def build(S):
    s = S.scene(S.t0, bg="rojo", enter="whip")
    tv(s, "bt", CEN, 8.0, S.t0 + 0.02, S.peek("y descubren") - S.t0 + 0.1, box=(110, 60, 1700, 956))
    titulo(s, 5, "EL DOOM QUE DERROTAN ES FALSO", S.t0 + 0.2)
    t = S.w("derrotan a Doom")
    s.text("ga", "¡GANAMOS!", "ono", "amarillo", 1450, 220, t, rot=-6)
    s = S.scene(S.w("y descubren"), bg="tinta", enter="cut")
    fz(s, "rb", REF, 1040, at=None, kb=S.peek("En los cómics"), scale=1.15)
    t = S.w("era un robot")
    s.text("rb1", "¿ERA UN ROBOT?", "ttl", "amarillo", 960, 930, t, size=150, rot=-5, misreg=True)
    s.sfx("braam", t, -6)

    s = S.scene(S.w("En los cómics"), bg="papel", enter="pageflip")
    still(s, "db", "doombots-comic.jpg", (110, 60, 1700, 956), None, kb=S.peek("El Doom real"), frm="B")
    tag(s, "K", s.start + 0.2)
    t = S.w("un Doombot")
    s.text("dbt", "DOOMBOT", "ttl", "amarillo", 1450, 860, t, size=170, rot=-5, misreg=True)
    t = S.w("idéntico a él")
    s.sello("se", "SEÑUELO IDÉNTICO", 520, 860, t, color="rojo", rot=-6, size=70)
    s = S.scene(S.w("El Doom real"), bg="doom", enter="cut", color="doom")
    fz(s, "dr", REF, 1060, at=None, kb=S.peek("Y algunos fans"), scale=1.12)
    t = S.w("seguía con su plan")
    s.text("sp", "SIGUE CON SU PLAN", "kw", "amarillo", 960, 930, t, size=90, rot=-3)

    s = S.scene(S.w("Y algunos fans"), bg="multi", enter="cut", color="multi")
    fz(s, "t1", REF, 370, (40, 140, 900, 620), at=s.start + 0.05, frm="L", rot=-3)
    fz(s, "t2", REF, 1210, (980, 140, 900, 620), at=s.start + 0.4, frm="R", rot=3)
    tag(s, "T", s.start + 0.2)
    t = S.w("Son varios Doom")
    s.text("vd", "¿VARIOS DOOM?", "ttl", "amarillo", 960, 920, t, size=150, rot=-4, misreg=True)
    s.sfx("bam", t, -6)

    s = S.scene(S.w("Es muy de Doom"), bg="papel", enter="pageflip")
    still(s, "db2", "doombots-comic.jpg", (60, 160, 1000, 640), None, frm="L", rot=-3)
    t = S.w("nada oficial")
    s.text("no", "NADA OFICIAL", "kw", "rojo", 1500, 260, t, size=90, rot=-3)
    t = S.w("Medidor de pistas")
    medidor(s, "m5", 2, t)
