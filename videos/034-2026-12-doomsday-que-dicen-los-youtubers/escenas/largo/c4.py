"""4 / 6 · Pantalla verde y edición · «un friki jugando con todos sus muñecos»."""
from esc_largo._k import M31, avatar, mudo, spot, still, ytclip


def build(S):
    s = S.scene(S.t0, bg="ciencia", enter="ink", color="ciencia")
    spot(s, "ry", M31, 14.5, S.t0 + 0.05, 3.2, box=(130, 60, 1660, 934), slam=False, tag="SPOT OFICIAL")
    t = S.w("cómo se ve")
    s.text("cv", "¿CÓMO SE VE?", "ttl", "amarillo", 960, 900, t, size=150, rot=-4, misreg=True)
    ytclip(S, 0, "cem", "M")

    s = S.scene(S.w("Textura de inteligencia"), bg="rojo", enter="cut")
    mudo(s, "fine", "this-is-fine", s.start + 0.05, 3.8, (330, 110, 1260, 709), rot=-2, frm="B")
    t = S.w("de este presupuesto")
    s.text("pr", "¿EN UNA PELI DE ESTE PRESUPUESTO?", "kw", "amarillo", 960, 940, t, size=76, rot=-2)

    s = S.scene(S.w("también se quejó"), bg="doom", enter="whip")
    avatar(s, "c", "combo", 330, 330, s.start + 0.1, size=240, rot=-5)
    t = S.w("pantalla verde")
    s.text("pv", "PANTALLA VERDE", "ttl", "papel", 1150, 330, t, size=140, rot=-4, misreg=True)
    t = S.w("coinciden en otra cosa")
    avatar(s, "f", "fdf", 330, 720, t, size=220, rot=4)
    avatar(s, "k", "kandor", 600, 760, t + 0.25, size=220, rot=-3, sfx=False)
    t = S.w("va con prisa")
    s.text("ed", "EDICIÓN CON PRISA", "ttl", "rojo", 1260, 720, t, size=120, rot=3)
    t = S.w("se esfuman")
    s.text("es", "…PUF.", "ono", "amarillo", 1500, 960, t, size=120, rot=-6)

    s = S.scene(S.w("tiene la mejor definición"), bg="papel", enter="pageflip")
    avatar(s, "kb", "kandor", 960, 480, s.start + 0.1, size=380, rot=-4, label="LA BOTELLA DE KANDOR")
    ytclip(S, 1, "kandor")

    s = S.scene(S.w("Un friki jugando"), bg="tinta", enter="cut")
    still(s, "dr", "doom-fuego-verde.jpg", (980, 80, 860, 920), s.start + 0.05, kb=S.t1, frm="R", pos="50% 30%")
    s.text("fr", "UN FRIKI", "ttl", "amarillo", 500, 300, s.start + 0.1, size=170, rot=-5)
    s.text("mu", "JUGANDO CON SUS MUÑECOS", "kw", "papel", 500, 520, s.start + 0.5, size=72, rot=-2)
    t = S.w("a veces eso basta")
    s.text("ba", "A VECES BASTA", "kw", "heroe", 500, 740, t, size=80, rot=-3)
    t = S.w("y a veces no")
    s.text("no", "A VECES NO", "kw", "rojo", 500, 880, t, size=80, rot=3)
