"""Dirección visual del primer short: reto de Doctor Doom."""


def _tabla(S, t, entrada, tbucle):
    S.add(
        "calificacion", t, entrada,
        frases={
            "0": "¿Seguro viste las películas?",
            "1": "Fan casual",
            "2": "Casi experto",
            "3": "Fan de verdad",
        },
        img="s1-hook", l1="¿CUÁNTO SABES DE", l2="DOCTOR DOOM?",
        tbucle=tbucle,
    )


def reto(S):
    S.add(
        "reto", 0, "corte",
        l1="¿CUÁNTO SABES DE", l2="DOCTOR DOOM?",
        img="s1-hook", sub="3 preguntas · 5 segundos",
    )


def p1(S):
    w = S.w
    inicio, fin = S.pausa()
    S.add(
        "pregunta", w("Uno"), "latigo",
        n=1, img="s1-p1-q", pos="55% 42%",
        texto="¿QUIÉN SERÁ DOOM?",
        opciones=[
            ("A", "Pedro Pascal", w("Pedro")),
            ("B", "Robert Downey Jr.", w("Robert")),
            ("C", "Chris Hemsworth", w("Chris")),
        ],
        correcta="B", cuenta=inicio,
        img_rev="s1-p1-r", pos_rev="50% 48%",
        sello="CONFIRMADO", dato="Marvel lo anunció en Comic-Con 2024",
    )


def p2(S):
    w = S.w
    inicio, fin = S.pausa()
    S.add(
        "pregunta", w("Dos"), "flash",
        n=2, img="s1-p2-q", pos="50% 46%",
        texto="¿DÓNDE DEBUTÓ DOOM?",
        opciones=[
            ("A", "Fantastic Four #1", w("uno")),
            ("B", "Fantastic Four #5", w("cinco")),
            ("C", "Fantastic Four #48", w("cuarenta")),
        ],
        correcta="B", cuenta=inicio,
        img_rev="s1-p2-r", pos_rev="50% 50%",
        sello="CONFIRMADO", dato="Fantastic Four #5 · 1962",
    )


def p3(S):
    w = S.w
    inicio, fin = S.pausa()
    S.add(
        "pregunta", w("Tres"), "crece",
        n=3, img="s1-p3-q", pos="38% 50%",
        texto="¿QUIÉN FUE DOOM EN 2015?",
        opciones=[
            ("A", "Michael B. Jordan", w("Michael")),
            ("B", "Jamie Bell", w("Jamie")),
            ("C", "Toby Kebbell", w("Toby")),
        ],
        correcta="C", cuenta=inicio,
        img_rev="s1-p3-r", pos_rev="50% 45%",
        sello="CONFIRMADO", sello_pos="arriba-derecha",
        dato="Toby Kebbell · Fantastic Four (2015)",
    )
    # Anticipa la tabla en el silencio final para que tenga 2+ s antes del bucle.
    _tabla(S, w("Cosa.", end=True) + 0.17, "crece", S.t1 + 0.5)


def calificacion(S):
    w = S.w
    _tabla(S, w("¿Cuántas sacaste"), "corte", w("¿Lo intentas"))
