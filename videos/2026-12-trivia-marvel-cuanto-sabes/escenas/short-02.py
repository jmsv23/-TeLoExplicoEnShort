def reto(S):
    S.add("reto", 0, "corte", l1="¿CUÁNTO RECUERDAS DE", l2="ENDGAME?",
          img="s2-hook", pos="50% 48%", sub="3 preguntas · 5 segundos")


def p1(S):
    w = S.w
    inicio, fin = S.pausa()
    S.add("pregunta", w("Uno"), "latigo", n=1, img="s2-p1-q",
          pos="50% 48%", texto="¿QUIÉN LEVANTA MJOLNIR?",
          opciones=[("A", "Capitán América", w("Capitán América")),
                    ("B", "Hulk", w("Hulk")),
                    ("C", "Black Widow", w("Black Widow"))],
          correcta="A", cuenta=inicio, img_rev="s2-p1-r", pos_rev="51% 42%",
          sello="CONFIRMADO", dato="Steve Rogers levanta Mjolnir")


def p2(S):
    w = S.w
    inicio, fin = S.pausa()
    S.add("pregunta", w("Dos"), "flash", n=2, img="s2-p2-q",
          pos="50% 50%", texto="¿CUÁNTO HIZO EN SU ESTRENO?",
          opciones=[("A", "640 millones", w("Seiscientos cuarenta")),
                    ("B", "1,200 millones", w("mil doscientos")),
                    ("C", "2,900 millones", w("dos mil novecientos"))],
          correcta="B", cuenta=inicio, img_rev="s2-p2-r", pos_rev="50% 40%",
          sello="CONFIRMADO", dato="Apertura mundial: ≈ US$1,200 M")


def p3(S):
    w = S.w
    inicio, fin = S.pausa()
    S.add("pregunta", w("Tres"), "crece", n=3, img="s2-p3-q",
          pos="51% 50%", texto="¿QUIÉN ESTÁ SOLO EN EL FUNERAL?",
          opciones=[("A", "Ned Leeds", w("Ned Leeds")),
                    ("B", "Harley Keener", w("Harley Keener")),
                    ("C", "Flash Thompson", w("Flash Thompson"))],
          correcta="B", cuenta=inicio, img_rev="s2-p3-r", pos_rev="50% 35%",
          sello="CONFIRMADO", dato="El joven es Harley Keener")


def calificacion(S):
    w = S.w
    S.add("calificacion", w("¿Cuántas sacaste"), "crece",
          frases={"0": "¿Seguro viste las películas?", "1": "Fan casual",
                  "2": "Casi experto", "3": "Fan de verdad"},
          img="s2-hook", l1="¿CUÁNTO RECUERDAS DE", l2="ENDGAME?", tbucle=w("¿Lo intentas"))
