from esc_short_02._k import tag, fz, still, REF, M31


def build(S):
    s = S.scene(S.t0, bg="papel", enter="pageflip")
    still(s, "ii", "infamous-iron-man-portada.jpg", (90, 380, 900, 1300), None, kb=S.peek("Y en Demon"), pos="50% 20%", rot=-2)
    tag(s, "K", S.t0 + 0.1)
    t = S.w("Doom sí fue Iron Man")
    s.text("sf", "¡DOOM FUE IRON MAN!", "kw", "rojo", 540, 1780, t - 0.2, size=90, rot=-3)
    s.sfx("bam", t, -6)
    s = S.scene(S.w("Y en Demon"), bg="rojo", enter="cut")
    still(s, "da", "demon-armor-portada.jpg", (90, 380, 900, 1300), s.start + 0.02, kb=S.peek("Tú le crees"), pos="50% 30%", rot=2)
    t = S.w("intercambian mentes")
    s.text("im", "¡CAMBIAN DE MENTE!", "kw", "amarillo", 540, 1790, t, size=90, rot=-3)
    s = S.scene(S.w("Tú le crees"), bg="tinta", enter="cut")
    fz(s, "mk", REF, 1210, at=s.start + 0.02, kb=S.t1, pos="50% 50%", scale=1.18)
    t = S.w("a Feige")
    s.text("lc", "¿LE CREES A FEIGE?", "ttl", "amarillo", 540, 520, t - 0.3, size=110, rot=-4, misreg=True)
    t = S.w("esa cara")
    s.text("ec2", "YA SE PUSO ESA CARA", "kw", "papel", 540, 1500, t - 0.4, size=86, rot=-3)
    t = S.w("Doctor Doom es Tony Stark")
    s.text("q", "¿ES TONY STARK?", "ttl", "amarillo", 540, 1700, t, size=120, rot=-5, misreg=True)
