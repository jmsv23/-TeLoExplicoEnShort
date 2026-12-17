"""HOOK: una teoría ya desmentida y otra con pista en una tumba. Presenta el medidor."""
from esc_largo._k import tv, fz, still, REF, VUELA, M31, CEN, TRO, FULL


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="cut")
    fz(s, "a0", REF, 1210, at=None, kb=S.peek("Y otra tiene"), scale=1.15)
    s.text("q1", "¿YA LA DESMINTIÓ MARVEL?", "kw", "amarillo", 960, 930, S.t0 + 0.05, size=96, rot=-3)
    s.sfx("braam", S.t0 + 0.02, -6)
    t = S.w("desmintió Marvel")
    s.sello("dm", "DESMENTIDA", 1500, 220, t + 0.2, color="rojo", rot=-8, size=90)

    s = S.scene(S.w("Y otra tiene"), bg="tinta", enter="cut")
    fz(s, "tb", VUELA, 38.6, at=None, kb=S.peek("Faltan días"), scale=1.18)
    t = S.w("en una tumba")
    s.text("ut", "UNA TUMBA", "ttl", "papel", 960, 180, t, size=150, rot=-4, misreg=True)
    t = S.w("comercial de televisión")
    s.text("tv", "EN UN COMERCIAL DE TV", "kw", "amarillo", 960, 930, t, size=86, rot=-3)
    s.sfx("ding", t, -6)

    s = S.scene(S.w("Faltan días"), bg="rojo", enter="whip")
    tv(s, "bt", CEN, 8.2, s.start + 0.02, S.peek("un Capitán América") - s.start + 0.1, box=(110, 60, 1700, 956))
    s.text("fd", "FALTAN DÍAS", "ttl", "amarillo", 960, 930, s.start + 0.1, size=130, rot=-4)

    s = S.scene(S.w("un Capitán América"), bg="papel", enter="pageflip")
    trio = [(REF, 90, 70, "CAP MALVADO"), (REF, 440, 670, "¿DOOM ES TONY?"), (REF, 1040, 1270, "¿ROBOTS?")]
    for k, (src, tt, x, lab) in enumerate(trio):
        fz(s, f"p{k}", src, tt, (x, 200, 580, 420), at=S.peek(("malvado", "Tony Stark", "a un robot")[k]) - 0.3,
           frm="B", rot=(-3, 2, -2)[k], label=lab)
    s.text("lc", "¡LOS FANS ENLOQUECIERON!", "kw", "rojo", 960, 850, s.start + 0.2, size=80, rot=-3)

    s = S.scene(S.w("Hoy repasamos"), bg="doom", enter="cut", color="doom")
    fz(s, "dm2", TRO, 25.0, at=None, kb=S.peek("Y a cada una"), scale=1.12)
    t = S.w("diez teorías")
    s.text("10", "10 TEORÍAS", "ttl", "amarillo", 960, 200, t, size=190, rot=-5, misreg=True)
    s.text("ml", "MÁS LOCAS", "kw", "papel", 960, 920, t + 0.5, size=110, rot=-3)
    s.sfx("slam", t, -6)

    s = S.scene(S.w("Y a cada una"), bg="papel", enter="cut")
    from esc_largo._k import medidor
    medidor(s, "md", 3, s.start + 0.1, x=630, y=300, w=660, h=250)
    t = S.w("qué la sostiene")
    s.text("so", "¿QUÉ LA SOSTIENE?", "kw", "heroe", 960, 700, t, size=90, rot=-3)
    t = S.w("qué la tumba")
    s.text("tu", "¿QUÉ LA TUMBA?", "kw", "rojo", 960, 860, t, size=90, rot=3)
    s.sfx("bam", t, -6)
