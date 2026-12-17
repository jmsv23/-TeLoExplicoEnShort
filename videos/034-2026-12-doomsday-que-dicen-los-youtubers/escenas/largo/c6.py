"""6 / 6 · ¿Hay que llevar pañuelos? Pelicomic contra Nik Strange."""
from esc_largo._k import avatar, marcador, still, ytclip


def build(S):
    s = S.scene(S.t0, bg="heroe", enter="cut")
    still(s, "dm", "doom-salon-verde.jpg", (0, 0, 1920, 1080), None, kb=S.clip(0)["start"], pos="50% 40%", scale=1.1)
    t = S.w("en el corazón")
    s.text("pa", "¿PAÑUELOS?", "ttl", "amarillo", 960, 880, t, size=200, rot=-5, misreg=True)
    ytclip(S, 0, "peli", "A")

    s = S.scene(S.w("también habla"), bg="papel", enter="whip")
    avatar(s, "a", "andru", 420, 420, s.start + 0.1, size=300, rot=-5, label="«LAGRIMITAS»")
    t = S.w("no todos salieron igual")
    s.text("pe", "PERO…", "ono", "rojo", 960, 420, t, size=160, rot=-6)
    t = S.w("ya viene")
    s.text("sw", "YA VIENE SECRET WARS", "kw", "multi", 1400, 260, t, size=72, rot=-3)
    avatar(s, "c", "combo", 1250, 560, t + 0.3, size=220, rot=4)
    avatar(s, "n", "nik", 1560, 560, t + 0.5, size=220, rot=-4, sfx=False)
    t = S.w("pesa menos")
    s.text("pm", "…ENTONCES PESA MENOS", "kw", "tinta", 1400, 860, t, size=66, rot=-2)
    t = S.w("la frase más honesta")
    s.cinta("ho", "LA FRASE MÁS HONESTA", color="amarillo", top=940, rot=-3, at=t)
    ytclip(S, 1, "nik", "M")

    s = S.scene(S.w("Disfrutarla y decepcionarte"), bg="tinta", enter="cut")
    s.text("di", "DISFRUTARLA", "ttl", "heroe", 960, 330, s.start + 0.05, size=170, rot=-4)
    t = S.w("decepcionarte")
    s.text("de", "+ DECEPCIONARTE", "ttl", "rojo", 960, 560, t, size=150, rot=3, misreg=True)
    t = S.w("este fin de semana")
    s.cap("fs", "LO QUE MUCHOS VAN A SENTIR ESTE FIN DE SEMANA", t, left=460, top=820, width=1000)
    marcador(s, "mk", 2, 6, 1, t + 0.4, box=(1440, 150, 420, 190))
