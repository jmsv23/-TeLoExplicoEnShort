from esc_short_01._k import tag, still


def build(S):
    s = S.scene(S.t0, bg="papel", enter="pageflip")
    still(s, "gm", "wv-gemelos", (0, 0, 1080, 1920), S.t0 + 0.02, kb=S.peek("Billy renació"), pos="50% 40%", frm="B")
    tag(s, "C", S.t0 + 0.1)
    t = S.w("desaparecieron")
    s.text("ds", "DESAPARECEN · 2021", "kw", "papel", 540, 1550, t, size=80, rot=-3)
    t = S.w("Billy renació")
    s = S.scene(t, bg="multi", enter="whip", color="multi")
    still(s, "bb", "agatha-billy-teen", (0, 0, 1080, 1920), t + 0.02, kb=S.peek("Tommy volvió"), pos="50% 40%", scale=1.15, frm="B")
    s.text("b", "BILLY · AGATHA (2024)", "kw", "amarillo", 540, 1550, t + 0.1, size=76, rot=-3)
    t = S.w("Tommy volvió")
    s = S.scene(t, bg="heroe", enter="whip", color="heroe")
    still(s, "tm", "vq-tommy", (0, 0, 1080, 1920), t + 0.02, kb=S.t1, pos="40% 40%", scale=1.15, frm="B")
    s.text("t", "TOMMY · VISIONQUEST (2026)", "kw", "amarillo", 540, 1550, t + 0.1, size=70, rot=-3)
