"""CAP. 6 · 2016 · Iron Man: Doom se redime y se pone la armadura de Tony (cierra el bucle 2)."""
from esc_largo._k import tag, still, cap_anio, FULL


def build(S):
    cap_anio(S, "2016", "Iron Man", bg="rojo", n=6)

    s = S.scene(S.w("la cara sana"), bg="papel", enter="halftone")
    tag(s, "K", s.start + 0.1)
    s.text("cs", "CARA SANA", "ttl", "heroe", 520, 300, s.start + 0.05, size=150, rot=-5, misreg=True)
    t = S.w("Sin cicatriz")
    s.sello("sc", "SIN CICATRIZ", 520, 560, t, color="heroe", rot=-7, size=90)
    t = S.w("redimirse")
    s.text("rd", "¿REDIMIRSE?", "ono", "rojo", 1400, 760, t, rot=-6)
    still(s, "dc", "doom-comic-clasico", (1200, 80, 480, 640), s.start + 0.2, frm="R", rot=4, pos="50% 25%")

    s = S.scene(S.w("Y en dos mil dieciséis"), bg="rojo", enter="pageflip")
    tag(s, "K", s.start + 0.1)
    still(s, "iim", "comic-infamous-iron-man", (120, 30, 660, 1020), s.start + 0.05, frm="L", pos="50% 25%", label="INFAMOUS IRON MAN #1 · 2016", kb=S.peek("Así que cuando"), scale=1.1)
    t = S.w("lo que nadie esperaba")
    s.text("ne", "LO QUE NADIE ESPERABA", "kw", "amarillo", 1340, 200, t, size=74, rot=-3)
    t = S.w("la armadura de Tony Stark")
    s.text("ts", "¡LA ARMADURA DE TONY!", "ono", "papel", 1340, 460, t, rot=-6)
    t = S.w("se convierte en Iron Man")
    s.text("im", "DOOM ES IRON MAN", "ttl", "amarillo", 1340, 760, t, size=120, rot=-5, misreg=True, zoom=True)
    s.flash(t)
    s.sfx("slam", t, -3)

    s = S.scene(S.w("Así que cuando Marvel"), bg="tinta", enter="ink")
    still(s, "rc", "rdj-mascara-comiccon", FULL, s.start + 0.02, kb=S.t1, scale=1.1, pos="45% 35%")
    t = S.w("no era un capricho")
    s.text("nc", "NO ERA UN CAPRICHO", "ttl", "amarillo", 960, 160, t, size=110, rot=-3, misreg=True)
    t = S.w("ya se habían cruzado")
    s.text("yc", "TONY ↔ DOOM", "kw", "papel", 960, 920, t, size=110, rot=-3)
    tag(s, "L", t)
