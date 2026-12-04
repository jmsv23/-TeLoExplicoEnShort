from esc_short_01._k import fz, VUELA, TRO, M31
from esc_largo._k import TGV


def build(S):
    s = S.scene(S.t0, bg="doom", enter="ink", color="doom")
    fz(s, "dm", TGV, 7.6, at=S.t0 + 0.02, kb=S.peek("Steve también"), scale=1.15, pos="30% 50%")
    t = S.w("tuvo un hijo")
    s.text("th", "DOOM TUVO UN HIJO", "kw", "papel", 540, 420, t, size=84, rot=-3)
    t = S.w("está muerto")
    s.text("mu", "MURIÓ", "ttl", "amarillo", 540, 1500, t, size=200, rot=-5, misreg=True)
    s.sfx("braam", t, -6)
    s = S.scene(S.w("Steve también"), bg="heroe", enter="whip", color="heroe")
    fz(s, "hj", M31, 2.6, at=s.start + 0.02, kb=S.t1, scale=1.15, pos="42% 50%")
    t = S.w("tiene un hijo")
    s.text("st", "STEVE TAMBIÉN", "kw", "papel", 540, 420, t - 0.3, size=90, rot=-3)
    t = S.w("está vivo")
    s.text("vi", "VIVO", "ttl", "amarillo", 540, 1500, t, size=200, rot=-5, misreg=True)
