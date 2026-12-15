def reto(S):
    w = S.w
    inicio, fin = S.pausa()
    S.add("reto", 0, "corte", l1="¿CUÁNTO SABES DE", l2="MARVEL?", img="doom-doomsday", sub="3 preguntas · 5 segundos")
    S.add("intro", w("Una pregunta"), "latigo", img="doom-doomsday", titulo="UNA PREGUNTA", sub="5 SEGUNDOS · A / B / C")
    S.add("pregunta", w("¿Qué actor interpreta"), "latigo", n=1, img="doom-doomsday",
          texto="¿QUÉ ACTOR INTERPRETA A DOCTOR DOOM?",
          opciones=[("A", "Pedro Pascal", w("A Pedro Pascal")),
                    ("B", "Robert Downey Jr.", w("B Robert Downey")),
                    ("C", "Chris Hemsworth", w("C Chris Hemsworth"))],
          correcta="B", cuenta=inicio, img_rev="ironman", pos_rev="20% 18%", sello="CONFIRMADO",
          dato="Anuncio Marvel · SDCC, julio 2024")
    califica = w("¿Tu puntaje")
    S.add("calificacion", califica, "crece", frases={"0":"¿Seguro viste las películas?","1":"Fan casual","2":"Casi experto","3":"Fan de verdad"},
          img="doom-doomsday", l2="MARVEL?", tbucle=S.t1 - 2.0)
