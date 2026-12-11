"""CAP. 4 · 1989 · El hijo: Triumph and Torment, Doom y Strange bajan al infierno por su madre."""
from esc_largo._k import tag, still, cap_anio, FULL


def build(S):
    c = cap_anio(S, "1989", "El hijo", bg="multi", n=4)
    t = S.w("nunca dejó de buscarla")
    c.text("nb", "NUNCA DEJÓ DE BUSCARLA", "kw", "papel", 960, 930, t, size=80, rot=-3)

    s = S.scene(S.w("En el cómic Triumph"), bg="papel", enter="pageflip")
    tag(s, "K", s.start + 0.1)
    still(s, "tt", "comic-triumph-torment", (120, 40, 760, 1010), s.start + 0.05, frm="L", pos="50% 40%", label="TRIUMPH AND TORMENT · 1989", kb=S.peek("Hasta que hace"))
    t = S.w("Roger Stern")
    s.cap("au", "ROGER STERN · MIKE MIGNOLA", t, left=980, top=100, width=860)
    t = S.w("cada noche de San Juan")
    s.text("sj", "CADA NOCHE DE SAN JUAN", "kw", "doom", 1400, 380, t, size=64, rot=-3)
    t = S.w("Y cada año fracasa")
    s.sello("fr", "FRACASA", 1400, 640, t, color="rojo", rot=-8, size=110)
    s.sfx("stamp", t, -3)

    s = S.scene(S.w("Hasta que hace algo"), bg="heroe", enter="whip", color="heroe")
    t = S.w("pide ayuda")
    s.text("pa", "¿DOOM PIDE AYUDA?", "ttl", "amarillo", 960, 200, t, size=130, rot=-4, misreg=True)
    t = S.w("A Doctor Strange")
    s.img("st", "strange-recorte.png", 640, 320, 640, 730, t - 0.1, frm="B", label="DOCTOR STRANGE")
    s.sfx("ding", t, -5)

    s = S.scene(S.w("Los dos bajan"), bg="rojo", enter="ink")
    still(s, "mf", "comic-mefisto", FULL, s.start + 0.02, kb=S.t1, scale=1.25, pos="50% 40%")
    s.text("rm", "EL REINO DE MEFISTO", "kw", "amarillo", 960, 160, s.start + 0.2, size=90, rot=-3)
    t = S.w("El hombre más orgulloso")
    s.text("ho", "EL MÁS ORGULLOSO DE MARVEL…", "kw", "papel", 960, 760, t, size=70, rot=-3)
    t = S.w("salvar a su mamá")
    s.text("sm", "…POR SU MAMÁ", "ttl", "amarillo", 960, 940, t, size=130, rot=-5, misreg=True, zoom=True)
    s.sfx("braam", t, -6)
