from esc_short_03._k import tag, fz, still, REF, TRO


def build(S):
    s = S.scene(S.t0, bg="doom", enter="whip", color="doom")
    fz(s, "dt", TRO, 25.0, at=S.t0 + 0.02, kb=S.peek("Y los cómics"), pos="50% 50%", scale=1.12)
    tag(s, "T", S.t0 + 0.1)
    t = S.w("trabaja para Doom")
    s.text("tp", "¿TRABAJA PARA DOOM?", "kw", "amarillo", 540, 1500, t - 0.3, size=86, rot=-3)
    s = S.scene(S.w("Y los cómics"), bg="papel", enter="pageflip")
    fz(s, "se", REF, 55, at=None, kb=S.peek("un Cubo Cósmico"), pos="50% 30%", scale=1.1)
    tag(s, "K", s.start + 0.1)
    s.text("se1", "SECRET EMPIRE · 2017", "kw", "amarillo", 540, 1560, s.start + 0.2, size=86, rot=-3)
    s = S.scene(S.w("un Cubo Cósmico"), bg="multi", enter="cut", color="multi")
    fz(s, "kb", REF, 70, at=s.start + 0.02, kb=S.peek("y Steve se vuelve"), pos="75% 50%", scale=1.12)
    t = S.w("reescribe su pasado")
    s.text("rp", "REESCRIBE SU PASADO", "kw", "amarillo", 540, 1500, t, size=90, rot=-3)
    s = S.scene(S.w("y Steve se vuelve"), bg="rojo", enter="cut")
    still(s, "hh", "hail-hydra-panel.jpg", (0, 0, 1080, 1920), s.start + 0.02, kb=S.t1, pos="35% 50%", scale=1.12)
    t = S.w("agente de Hydra")
    s.text("ah", "¡AGENTE DE HYDRA!", "kw", "amarillo", 540, 420, t, size=100, rot=-4)
    s.sfx("braam", t, -4)
