"""3 / 6 · Demasiada gente en la fiesta: Fuera de Foco y Top Comics contra COMBO."""
from esc_largo._k import M31, avatar, marcador, mudo, spot, ytclip


def build(S):
    s = S.scene(S.t0, bg="multi", enter="ink", color="multi")
    spot(s, "4f", M31, 10.5, S.t0 + 0.05, 3.0, box=(560, 120, 1280, 720), slam=True, tag="SPOT OFICIAL")
    for k, (w, txt, col) in enumerate([("a los Avényers", "AVENGERS", "papel"), ("Cuatro Fantásticos", "+ 4 FANTÁSTICOS", "amarillo"),
                                        ("Equis Men", "+ X-MEN", "papel"), ("Tánderbolts", "+ THUNDERBOLTS", "amarillo")]):
        t = S.w(w)
        s.text(f"t{k}", txt, "kw", col, 330, 220 + k * 190, t, size=84, rot=-3)
    t = S.w("sin silla")
    mudo(s, "tr", "travolta-confundido", t - 0.3, 3.4, (900, 560, 900, 400), rot=-3, frm="B")
    s.text("si", "¿Y MI SILLA?", "ono", "rojo", 1350, 1000, t + 0.4, size=110, rot=-5)

    s = S.scene(S.w("la más dura"), bg="rojo", enter="cut")
    avatar(s, "f", "fdf", 960, 470, s.start + 0.05, size=380, rot=4, label="FUERA DE FOCO · 2.5 / 5")
    ytclip(S, 0, "fdf", "C")
    ytclip(S, 1, "tc")

    s = S.scene(S.w("Durísimo"), bg="papel", enter="whip")
    s.text("du", "¡DURÍSIMO!", "ono", "rojo", 960, 300, s.start + 0.05, size=200, rot=-6)
    t = S.w("la vio en la premier")
    avatar(s, "c", "combo", 960, 680, t, size=320, rot=-4, label="ESTOES COMBO · DESDE LA PREMIER")
    ytclip(S, 2, "combo", "M")

    s = S.scene(S.w("Entonces, ¿todos"), bg="papel", enter="pageflip")
    avatar(s, "f2", "fdf", 480, 360, s.start + 0.1, size=260, rot=-4, label="«UNA FRASE POR PERSONAJE»")
    t = S.w("momento o es una frase")
    s.text("vs", "VS", "ono", "rojo", 960, 400, s.start + 0.6, size=180, rot=-8)
    avatar(s, "c2", "combo", 1440, 360, s.start + 0.4, size=260, rot=5, label="«MOMENTOS DE GLORIA»")
    t = S.w("Depende de")
    s.text("de", "DEPENDE A QUIÉN LE PREGUNTES", "kw", "tinta", 960, 760, t, size=78, rot=-2)
    t = S.w("ya es una señal")
    marcador(s, "mk", 2, 4, 1, t - 0.3)
