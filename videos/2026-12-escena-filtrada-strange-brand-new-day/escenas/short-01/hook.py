from esc_short_01._k import tag, still, FULLV


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="cut")
    still(s, "rs", "v-strange-rompe-espejo", FULLV, None, kb=S.t1 + 0.4, pos="50% 35%", scale=1.14)
    s.text("q", "¿HUYENDO?", "ttl", "amarillo", 540, 1450, S.t0 + 0.02, size=190, rot=-5, misreg=True)
    s.sfx("braam", S.t0, -4)
    t = S.w("sale de un espejo")
    s.text("cr", "¡KRASSH!", "ono", "papel", 540, 620, t, rot=-6)
    s.shake("rs", t, amp=16)
