from esc_short_01._k import still, FULLV


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="cut")
    still(s, "ej", "v-escudos-juntos", FULLV, s.start + 0.02, kb=S.peek("Y una luz"), pos="50% 40%", scale=1.12)
    t = S.w("confía en el Sanctum")
    s.text("im", "¿IMPENETRABLE?", "kw", "papel", 540, 560, t - 0.3, size=90, rot=-3)
    t = S.w("Ningún lugar es seguro")
    s.text("nl", "«NINGÚN LUGAR ES SEGURO»", "ttl", "amarillo", 540, 1500, t, size=96, rot=-4, misreg=True)

    s = S.scene(S.w("Y una luz"), bg="doom", enter="cut", color="doom")
    still(s, "ex", "v-explosion-verde", FULLV, s.start + 0.02, kb=S.peek("Por eso"), scale=1.25)
    s.text("bo", "¡KRA-BOOM!", "ono", "papel", 540, 900, s.start + 0.1, size=200, rot=-6)
    s.flash(s.start + 0.05)
    s.shake("ex", s.start + 0.1, amp=20, dur=0.6)

    s = S.scene(S.w("Por eso"), bg="multi", enter="cut", color="multi")
    still(s, "em", "v-espejo-magia", FULLV, s.start + 0.02, kb=S.t1 + 0.9, pos="50% 40%", scale=1.12)
    t = S.w("huyendo")
    s.text("hu", "¿HUYENDO?", "ttl", "amarillo", 540, 1450, t - 0.2, size=190, rot=-5, misreg=True)
