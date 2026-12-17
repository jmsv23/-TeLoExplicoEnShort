from esc_short_01._k import foto, cap


def build(S):
    t1 = S.t1
    s = S.scene(S.t0, bg="tinta", enter="cut", color="doom")
    foto(s, "dp", "doom-poster.jpg", at=None, kb=t1, pos="50% 22%", scale=1.2)
    s.zoom(S.t0 + 0.05, 1.08)
    s.text("q1", "SALIERON", "ttl", "papel", 540, 470, S.t0 + 0.02, size=120, rot=-4, sfx=False)
    s.text("q2", "LAS RESEÑAS", "ttl", "amarillo", 540, 610, S.t0 + 0.02, size=140, rot=-4, misreg=True, sfx=False)
    s.sfx("braam", S.t0 + 0.02, -6)
    t = S.w("primeras reseñas")
    cap(s, "rt", "cap-rt-48", 60, 740, 760, t + 0.1, rot=-4, frm="L", bob_until=t1)
    cap(s, "mc", "cap-mc-41", 200, 1000, 840, t + 0.45, rot=3, frm="R", bob_until=t1)
    t = S.w("Avengers: Doomsday")
    cap(s, "iw", "cap-indiewire", 30, 1290, 1020, t, rot=-2, frm="B", bob_until=t1)
    t = S.w("no son buenas")
    s.sello("ns", "¿Y NO SON BUENAS?", 540, 1610, t, color="rojo", rot=-6, size=84)
    s.shake("rt", t + 0.1, amp=16)
    s.shake("mc", t + 0.15, amp=16)
    s.shake("iw", t + 0.2, amp=16)
    s.sfx("slam", t, -4)

    c = S.clip(0)
    s = S.scene(c["start"] - 0.2, bg="tinta", enter="cut")
    from esc_short_01._k import frame
    s.img("mf", frame(c["src"], c["in"] + 0.05), 0, 560, 1080, 810, None, frm="B", pos="50% 50%")
    s.video("mich", c["src"], c["in"], c["start"], c["end"] - c["start"], 0, 560, 1080, 810, frm="B", slam=False, bg="transparent")
    s.text("sub", "¡NO, DIOS, POR FAVOR, NO!", "kw", "amarillo", 540, 1480, c["start"] + 0.5, size=78, rot=-3, sfx=False)
    s.text("noo", "¡NOOO!", "ono", "rojo", 540, 460, c["end"] - 1.1, size=220, rot=-8)
