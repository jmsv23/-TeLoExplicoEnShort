from esc_short_01._k import foto, cap


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="cut", color="rojo")
    cap(s, "rt3", "cap-rt-48", 90, 700, 900, S.t0 + 0.02, rot=-3, frm="L")
    foto(s, "fan", "premier-rdj.jpg", (190, 1080, 700, 620), S.t0 + 0.3, kb=S.t1, pos="40% 22%", frm="R", rot=2)
    s.text("vs", "VS", "ono", "amarillo", 540, 1050, S.t0 + 0.4, size=160, rot=-8, hold=5, sfx=False)
    t = S.w("le crees a la crítica")
    s.text("q1", "¿LE CREES", "ttl", "papel", 540, 450, t, size=120, rot=-4)
    s.text("q2", "A LA CRÍTICA?", "ttl", "amarillo", 540, 580, t + 0.3, size=120, rot=-4, misreg=True)
    t = S.w("la vas a defender")
    s.text("q3", "¿O LA DEFIENDES?", "kw", "papel", 540, 1790, t, size=88, rot=-3)
    s.sfx("braam", t, -6)
