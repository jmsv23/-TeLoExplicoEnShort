"""CIERRE · el marcador 2 / 6 / 1 → Thanos equilibrado → «buena, pero» → Andru → «yo la veo el lunes»."""
from esc_largo._k import avatar, marcador, memeclip, still, ytclip


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="ink")
    s.text("ti", "EL MARCADOR", "ttl", "amarillo", 960, 110, S.t0 + 0.05, size=120, rot=-3)
    marcador(s, "m0", "?", "?", "?", S.t0 + 0.2, box=(360, 220, 1200, 420), rot=-1, big=True, frm="B")
    t = S.w("dos a favor")
    marcador(s, "m1", 2, "?", "?", t, box=(360, 220, 1200, 420), rot=-1, big=True, frm="B")
    avatar(s, "p", "peli", 330, 840, t + 0.4, size=200, rot=-5)
    avatar(s, "h", "hdc", 560, 840, t + 0.7, size=200, rot=4, sfx=False)
    t = S.w("Una en contra")
    marcador(s, "m2", 2, "?", 1, t, box=(360, 220, 1200, 420), rot=-1, big=True, frm="B")
    avatar(s, "f", "fdf", 1590, 840, t + 0.4, size=200, rot=-4)
    t = S.w("Y seis")
    marcador(s, "m3", 2, 6, 1, t + 0.6, box=(360, 220, 1200, 420), rot=-1, big=True, frm="B")
    for k, key in enumerate(["tc", "kandor", "cem", "combo", "andru", "nik"]):
        avatar(s, f"x{k}", key, 760 + (k % 3) * 200, 780 + (k // 3) * 170, t + 0.8 + k * 0.12, size=150, rot=(4 if k % 2 else -4), sfx=(k == 0))
    s.sfx("ding", t + 0.6, -6)
    memeclip(S, 0, "«PERFECTAMENTE EQUILIBRADO, COMO TODO DEBERÍA SER»")

    s = S.scene(S.w("Seis de nueve"), bg="papel", enter="whip")
    t = S.w("buena, pero")
    s.text("bp", "BUENA, PERO.", "ttl", "rojo", 960, 320, t, size=230, rot=-5, misreg=True)
    t = S.w("Ni la obra maestra")
    s.text("om", "NI OBRA MAESTRA", "kw", "heroe", 560, 640, t, size=86, rot=-3)
    t = S.w("ni el flop")
    s.text("fl", "NI FLOP DEL 48 %", "kw", "tinta", 1380, 640, t, size=86, rot=3)
    t = S.w("en una sola frase")
    avatar(s, "an", "andru", 960, 880, t, size=220, rot=-4)
    ytclip(S, 1, "andru", "M", bg="multi")

    s = S.scene(S.w("Yo la veo el lunes"), bg="doom", enter="ink", color="doom")
    still(s, "dp", "doom-poster.jpg", (1080, 40, 700, 1000), s.start + 0.05, kb=S.t1, frm="R", pos="50% 20%")
    s.text("lu", "LUNES 21", "ttl", "amarillo", 560, 360, s.start + 0.1, size=200, rot=-5, misreg=True)
    t = S.w("si salgo como")
    avatar(s, "nk", "nik", 400, 700, t, size=220, rot=-4)
    s.globo("ra", "¿SALDRÉ RARO?", 600, 620, 420, 180, t + 0.4, size=56, rot=-2)
    t = S.w("ya saben por qué")
    s.sello("ys", "YA SABEN POR QUÉ", 560, 930, t, color="rojo", rot=-6, size=70)
