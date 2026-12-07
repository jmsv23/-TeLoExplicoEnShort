def prueba(S):
    w = S.w
    S.add("columnas", w("Thor"), "corte",
          items=[("thor-recorte", "THOR", "THOR", w("Thor")), ("magneto-recorte", "MAGNETO", "MAG", w("Magneto")),
                 ("reed-recorte", "MISTER FANTÁSTICO", "FANTÁSTICO", w("Mister")), ("cap-recorte", "CAPITÁN AMÉRICA", "AMÉRICA", w("Capitán"))],
          q="¿?", tq=w("más poderoso"))
    S.add("ficha", w("En los cómics"), "desliza", img="thor-recorte", nombre="THOR", u="THOR", alias="DIOS DEL TRUENO",
          tier="A", ttier=w("tier A"), etq=("07", "THOR"), barras=[("FUERZA", 10, w("Fuerza")), ("DURABILIDAD", 9, w("diez")),
          ("ENERGÍA", 8, w("Y aun así"))], sello="EN LOS CÓMICS", tsello=w("dioses"))
    S.add("tablero", w("en este ranking"), "fundido", ya=[("cap-recorte", "B")],
          items=[("thor-recorte", "A", w("tier A")), ("reed-recorte", "S", w("este ranking"))], sello="LECTURA", tsello=w("se queda"))
    S.add("pregunta", w("Y Magneto"), "latigo", img="magneto-recorte", l2="MAGNETO", tl=w("En qué tier"))
