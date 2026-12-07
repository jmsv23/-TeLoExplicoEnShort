from esc_largo._k import toma, tag


def build(S):
    s = S.scene(S.t0, bg="multi", enter="cut")
    toma(s, "ma", "miles-azotea", S.peek("La araña que picó"))
    s.text("q", "¿DÓNDE QUEDÓ MILES?", "ttl", "amarillo", 960, 900, s.start + 0.1, size=160, rot=-3, misreg=True)

    s = S.scene(S.w("La araña que picó"), bg="tinta", enter="cut")
    toma(s, "ia", "in-arana", S.peek("no era de su mundo"))
    s = S.scene(S.w("no era de su mundo"), bg="multi", enter="whip")
    toma(s, "ip", "in-picadura", S.peek("Venía de la Tierra"))
    s.text("nm", "NO ERA DE SU MUNDO", "kw", "papel", 960, 900, s.start + 0.1, size=110, rot=-3)

    s = S.scene(S.w("Venía de la Tierra"), bg="rojo", enter="cut")
    toma(s, "aa", "arana-a", S.peek("Al final de la película"))
    t = S.w("cuarenta y dos")
    s.text("t42", "TIERRA-42", "ttl", "amarillo", 960, 900, t, size=170, rot=-4, misreg=True)
    tag(s, "C", t + 0.2)

    s = S.scene(S.w("Al final de la película"), bg="multi", enter="cut")
    toma(s, "ax", "ax-arana", S.peek("para salvar a su papá"))
    s = S.scene(S.w("para salvar a su papá"), bg="rojo", enter="whip")
    toma(s, "jp", "jeff-puente", S.peek("Pero la máquina"))
    s.text("sp", "SALVAR A SU PAPÁ", "kw", "amarillo", 960, 900, s.start + 0.1, size=110, rot=-3)

    s = S.scene(S.w("Pero la máquina"), bg="tinta", enter="cut")
    toma(s, "am", "ax-maquina", S.peek("y lo manda justo ahí"))
    s = S.scene(S.w("y lo manda justo ahí"), bg="multi", enter="whip")
    toma(s, "at", "ax-tierra42", S.peek("Al universo equivocado"))
    s = S.scene(S.w("Al universo equivocado"), bg="rojo", enter="cut")
    toma(s, "gc", "gwen-cabeza", S.peek("Un mundo sin Spider-Man"))
    s.text("ue", "UNIVERSO EQUIVOCADO", "ttl", "papel", 960, 900, s.start + 0.1, size=150, rot=-3, misreg=True)

    s = S.scene(S.w("Un mundo sin Spider-Man"), bg="multi", enter="cut")
    toma(s, "ac", "azotea-ciudad", S.peek("donde su papá ya murió"))
    s.text("ss", "SIN SPIDER-MAN", "kw", "amarillo", 960, 900, s.start + 0.1, size=110, rot=-3)
    s = S.scene(S.w("donde su papá ya murió"), bg="tinta", enter="cut")
    toma(s, "mu", "ax-mural", S.peek("Y donde el villano"))
    s = S.scene(S.w("Y donde el villano"), bg="rojo", enter="whip")
    toma(s, "at", "ax-atado", S.peek("es él mismo"))
    t = S.w("es él mismo")
    s = S.scene(t, bg="multi", enter="cut")
    toma(s, "ot", "ax-otro", S.t1)
    s.text("em", "ES ÉL MISMO", "ttl", "amarillo", 960, 900, t + 0.1, size=170, rot=-4, misreg=True)
    s.zoom(t, 1.1)
