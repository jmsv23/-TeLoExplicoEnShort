"""1 / 6 · ¿Es la nueva Infinity War? Solo Hablemos de Cine dice que sí."""
from esc_largo._k import M31, avatar, marcador, memeclip, spot, ytclip


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="ink")
    spot(s, "sp", M31, 0.5, S.t0 + 0.05, S.peek("respuesta más entusiasta") - S.t0, slam=False)
    t = S.w("Es la nueva")
    s.text("q", "¿LA NUEVA INFINITY WAR?", "ttl", "amarillo", 960, 900, t, size=130, rot=-4, misreg=True)

    s = S.scene(S.w("respuesta más entusiasta"), bg="heroe", enter="whip")
    avatar(s, "hd", "hdc", 960, 470, s.start + 0.1, size=380, rot=-4, label="HABLEMOS DE CINE")
    ytclip(S, 0, "hdc", "A")

    s = S.scene(S.w("Palabras fuertísimas"), bg="papel", enter="cut")
    t = S.w("el único")
    s.sello("un", "EL ÚNICO", 760, 420, t, color="rojo", rot=-8, size=140)
    marcador(s, "mk", 1, 0, 0, t + 0.3)

    s = S.scene(S.w("el canal más grande"), bg="tinta", enter="whip")
    avatar(s, "tc", "tc", 600, 520, s.start + 0.1, size=400, rot=5, label="THE TOP COMICS")
    s.text("sub", "4.8 M DE SUSCRIPTORES", "kw", "amarillo", 1360, 520, s.start + 0.5, size=80, rot=-3)
    ytclip(S, 1, "tc", "M")

    s = S.scene(S.w("Que no es un insulto"), bg="multi", enter="halftone")
    s.text("au", "AGE OF ULTRON", "ttl", "papel", 960, 380, s.start + 0.05, size=170, rot=-4, misreg=True)
    t = S.w("el cumplido")
    s.globo("cu", "¿ES UN CUMPLIDO?", 560, 640, 800, 200, t, size=66, rot=-3)
    memeclip(S, 2, "«MISIÓN FALLIDA. LA PRÓXIMA SERÁ.»", box=(460, 160, 1000, 562), rot=3)

    s = S.scene(S.w("la disfrutó muchísimo"), bg="papel", enter="pageflip")
    t = s.start + 0.1
    avatar(s, "p", "peli", 380, 420, t, size=280, rot=-5, label="«NO ES LA MEJOR»")
    t = S.w("arriba de la primera")
    avatar(s, "c", "cem", 960, 420, t, size=280, rot=4, label="«ABAJO DE ENDGAME»")
    t = S.w("con pesar")
    avatar(s, "k", "kandor", 1540, 420, t, size=280, rot=-3, label="«NO LLEGA»")
    marcador(s, "mk", 2, 3, 0, t + 0.4)

    s = S.scene(S.w("en resumen"), bg="tinta", enter="cut")
    t = S.w("buena, sí")
    s.text("b", "BUENA: SÍ", "ttl", "amarillo", 960, 380, t, size=170, rot=-4)
    t = S.w("no")
    s.text("i", "INFINITY WAR: NO", "ttl", "rojo", 960, 640, t, size=150, rot=3, misreg=True)
