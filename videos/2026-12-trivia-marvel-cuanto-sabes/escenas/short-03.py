"""Dirección visual de la trivia de X-Men."""


def reto(S):
    S.add(
        "reto", 0, "corte",
        l1="¿CUÁNTO SABES DE", l2="LOS X-MEN?",
        img="s3-hook", sub="3 preguntas · 5 segundos",
    )


def p1(S):
    w = S.w
    inicio, fin = S.pausa()
    S.add(
        "pregunta", w("Uno"), "latigo",
        n=1, img="s3-p1-q", pos="50% 45%",
        texto="¿EN QUÉ AÑO SE ESTRENÓ?",
        opciones=[
            ("A", "1998", w("Noventa y ocho")),
            ("B", "2000", w("dos mil", after=w("o"))),
            ("C", "2003", w("dos mil tres")),
        ],
        correcta="B", cuenta=inicio,
        img_rev="s3-p1-r", pos_rev="50% 32%",
        sello="CONFIRMADO", dato="Estreno: 14 de julio de 2000",
    )


def p2(S):
    w = S.w
    inicio, fin = S.pausa()
    S.add(
        "pregunta", w("Dos"), "flash",
        n=2, img="s3-p2-q", pos="50% 50%",
        texto="¿QUÉ VILLANO DEBUTÓ EN X-MEN #1?",
        opciones=[
            ("A", "Magneto", w("Magneto")),
            ("B", "Apocalipsis", w("Apocalipsis")),
            ("C", "Mister Sinister", w("Míster Sinister")),
        ],
        correcta="A", cuenta=inicio,
        img_rev="s3-p2-r", pos_rev="50% 8%",
        sello="CONFIRMADO", dato="Magneto debutó en X-Men #1 (1963)",
    )


def p3(S):
    w = S.w
    inicio, fin = S.pausa()
    S.add(
        "pregunta", w("Tres"), "crece",
        n=3, img="s3-p3-q", pos="50% 42%",
        texto="¿DÓNDE DEBUTÓ TORMENTA?",
        opciones=[
            ("A", "X-Men #1", w("Equis Men uno")),
            ("B", "Giant-Size X-Men #1", w("Yáiant Sáis")),
            ("C", "X-Men #94", w("Equis Men noventa")),
        ],
        correcta="B", cuenta=inicio,
        img_rev="s3-p3-r", pos_rev="50% 40%",
        sello="CONFIRMADO", dato="Storm debutó en Giant-Size #1 (1975)",
    )


def calificacion(S):
    w = S.w
    S.add(
        "calificacion", w("¿Cuántas sacaste"), "crece",
        frases={
            "0": "¿Seguro viste las películas?",
            "1": "Fan casual",
            "2": "Casi experto",
            "3": "Fan de verdad",
        },
        img="s3-hook", l1="¿CUÁNTO SABES DE", l2="LOS X-MEN?",
        tbucle=w("intentas"),
    )
