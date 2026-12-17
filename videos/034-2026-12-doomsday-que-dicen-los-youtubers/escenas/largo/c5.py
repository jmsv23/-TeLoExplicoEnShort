"""5 / 6 · La tarea antes de ir al cine: 67 películas y series."""
from esc_largo._k import avatar, marcador, memeclip, ytclip


def build(S):
    s = S.scene(S.t0, bg="papel", enter="ink")
    s.text("ta", "LA TAREA", "ttl", "rojo", 960, 330, S.t0 + 0.05, size=220, rot=-5, misreg=True)
    t = S.w("si no eres de los")
    s.globo("g", "SI NO VES TODO MARVEL…", 560, 600, 800, 200, t, size=62, rot=-2)
    t = S.w("sin anestesia")
    s.cinta("cb", "ESTOES COMBO", color="amarillo", top=880, rot=-3, at=t)
    ytclip(S, 0, "combo")

    s = S.scene(S.w("Sesenta y siete películas"), bg="tinta", enter="cut")
    s.text("67", "67", "ttl", "rojo", 960, 400, s.start + 0.05, size=420, rot=-6, misreg=True)
    s.text("ps", "PELÍCULAS Y SERIES", "kw", "papel", 960, 720, s.start + 0.4, size=100, rot=-2)
    t = S.w("De tarea")
    s.sello("dt", "DE TAREA", 960, 920, t, color="amarillo", rot=-6, size=80)
    memeclip(S, 1, "«AY, NO… AQUÍ VAMOS OTRA VEZ»")

    s = S.scene(S.w("coincide"), bg="multi", enter="whip", color="multi")
    avatar(s, "tc", "tc", 380, 380, s.start + 0.1, size=260, rot=-5, label="«EL MULTIVERSO SE ENREDA»")
    t = S.w("dicen lo mismo")
    avatar(s, "p", "peli", 1100, 380, t, size=240, rot=4)
    avatar(s, "a", "andru", 1480, 380, t + 0.25, size=240, rot=-4, sfx=False)
    t = S.w("fuera de cámara")
    s.text("fc", "TODO PASA FUERA DE CÁMARA", "kw", "amarillo", 1290, 700, t, size=72, rot=-2)
    marcador(s, "mk", 2, 5, 1, t + 0.5, box=(1480, 860, 420, 190))

    s = S.scene(S.w("si vas con tu primo"), bg="papel", enter="pageflip")
    s.globo("pr", "SOLO VI ENDGAME", 200, 200, 700, 200, s.start + 0.3, size=64, rot=-3)
    t = S.w("prepárate para pausar")
    s.text("pa", "⏸ PAUSA…", "ttl", "heroe", 1300, 400, t, size=150, rot=-4)
    t = S.w("es el cine")
    s.text("ci", "…AH, NO. ES EL CINE.", "kw", "rojo", 1100, 700, t, size=90, rot=3)
    t = S.w("Suerte con eso")
    s.sello("su", "SUERTE", 1500, 920, t, color="rojo", rot=-8, size=90)
