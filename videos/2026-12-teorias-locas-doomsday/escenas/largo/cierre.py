"""CIERRE: remate del tema; la pantalla final pide la suscripción."""
from esc_largo._k import fz, tv, REF, VUELA, M31


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="cut")
    fz(s, "tb", VUELA, 38.6, at=None, kb=S.peek("En pocos días"), scale=1.2)
    t = S.w("escrita en una tumba")
    s.text("et", "ESCRITA EN UNA TUMBA", "kw", "amarillo", 960, 930, t, size=96, rot=-3)
    s = S.scene(S.w("En pocos días"), bg="doom", enter="cut", color="doom")
    fz(s, "dm", REF, 1210, at=None, kb=S.t1, scale=1.2)
    t = S.w("eran locura")
    s.text("lo", "¿LOCURA?", "ttl", "papel", 960, 200, t, size=150, rot=-4, misreg=True)
    t = S.w("el plan de Doom")
    s.text("pd", "…O EL PLAN DE DOOM", "ttl", "amarillo", 960, 900, t, size=130, rot=-4, misreg=True)
    s.sfx("braam", t, -4)
