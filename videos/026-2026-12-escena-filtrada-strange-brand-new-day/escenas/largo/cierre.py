"""CIERRE: remate «llega huyendo» + «¿quién queda?». Sin promesa de otro video (la pantalla final pide suscribirse)."""
from esc_largo._k import still, full, REC


def build(S):
    s = S.scene(S.t0, bg="multi", enter="halftone", color="multi")
    full(s, "sa", "strange-agitado", S.t0 + 0.02, S.peek("Y si Doom"), scale=1.14, label=REC)
    t = S.w("a salvar el día")
    s.text("sd", "NO VIENE A SALVARNOS…", "kw", "papel", 960, 180, t - 0.4, size=86, rot=-3)
    t = S.w("Llega huyendo")
    s.text("lh", "…LLEGA HUYENDO", "ttl", "amarillo", 960, 880, t, size=170, rot=-5, misreg=True, zoom=True)
    s.sfx("braam", t, -6)

    s = S.scene(S.w("Y si Doom"), bg="doom", enter="ink", color="doom")
    still(s, "dd", "doom-centinelas", (110, 70, 1700, 940), s.start + 0.02, kb=S.t1, scale=1.12, label="TRÁILER OFICIAL")
    t = S.w("Hulk")
    s.text("c1", "HULK", "kw", "papel", 380, 200, t, size=80, rot=-4)
    t = S.w("Capitana Marvel")
    s.text("c2", "CAPITANA MARVEL", "kw", "papel", 960, 200, t, size=70, rot=3)
    t = S.w("y a Strange")
    s.text("c3", "STRANGE", "kw", "papel", 1540, 200, t, size=80, rot=-3)
    t = S.w("quién queda")
    s.text("qq", "¿QUIÉN QUEDA?", "ttl", "amarillo", 960, 880, t, size=190, rot=-5, misreg=True, zoom=True)
    s.sfx("braam", t, -5)
