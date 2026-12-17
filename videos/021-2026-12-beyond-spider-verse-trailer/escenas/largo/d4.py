"""DETALLE 4: los dos Miles y lo que aprendieron de sus padres."""
from esc_largo._k import toma, foto, clipsc, tag


def build(S):
    s = S.scene(S.t0, bg="multi", enter="cut")
    t = S.w("Detalle cuatro")
    toma(s, "dos", "dos-miles", S.peek("Por fin los dos Miles"))
    s.text("miles", "LOS DOS MILES", "ttl", "amarillo", 960, 900, t, size=170, rot=-4)

    t = S.w("Por fin los dos Miles")
    s = S.scene(t, bg="tinta", enter="whip")
    toma(s, "frente", "ax-frente", S.peek("Y de qué discuten"))

    t = S.w("Y de qué discuten")
    s = S.scene(t, bg="rojo", enter="cut")
    toma(s, "discuten", "otro-habla-2", S.peek("De cómo se pronuncia"))
    s.text("pregunta", "¿DE QUÉ DISCUTEN?", "kw", "amarillo", 960, 900, t, size=110, rot=-3)

    t = S.w("De cómo se pronuncia")
    s = S.scene(t, bg="multi", enter="cut")
    toma(s, "pronuncia", "miles-habla", S.clip(0)["start"])

    s, c = clipsc(S, 0)

    t = S.w("Es un chiste")
    s = S.scene(t, bg="tinta", enter="cut")
    toma(s, "chiste", "otro-habla", S.peek("Tienen la misma cara"))

    t = S.w("Tienen la misma cara")
    s = S.scene(t, bg="rojo", enter="cut")
    foto(s, "atado", "miles-atado", (70, 130, 870, 800), t - 0.05, frm="L")
    foto(s, "otro", "otro-cara", (980, 130, 870, 800), t, frm="R", rot=2)
    s.text("misma", "MISMA CARA", "ttl", "amarillo", 960, 900, t, size=175, rot=-4)

    t = S.w("y crecieron en dos")
    s = S.scene(t, bg="multi", enter="cut")
    toma(s, "ojo", "ojo", S.peek("Fíjate también"))
    s.text("casas", "DOS CASAS DISTINTAS", "kw", "papel", 960, 900, t, size=108, rot=-3)

    t = S.w("Fíjate también")
    s = S.scene(t, bg="tinta", enter="whip")
    toma(s, "glitch", "miles-confiado", S.peek("el cuerpo de Miles parpadea"))

    t = S.w("el cuerpo de Miles parpadea")
    s = S.scene(t, bg="rojo", enter="cut")
    toma(s, "parpadeo", "glitch", S.peek("No pertenece a ese universo"), zoom=1.35)
    s.text("glitch-txt", "¡GLITCH!", "ono", "amarillo", 960, 900, t, size=155, rot=-5)
    tag(s, "C", t + 0.2)

    t = S.w("No pertenece a ese universo")
    s = S.scene(t, bg="multi", enter="cut")
    toma(s, "termico", "termico", S.peek("No se puede quedar"))
    s.text("pertenece", "NO PERTENECE AHÍ", "kw", "papel", 960, 900, t, size=110, rot=-3)

    t = S.w("No se puede quedar")
    s = S.scene(t, bg="rojo", enter="whip")
    toma(s, "atado", "miles-atado", S.peek("Miles se suelta"))
    s.text("quedar", "NO SE PUEDE QUEDAR", "kw", "amarillo", 960, 150, t, size=108, rot=-3)

    t = S.w("Miles se suelta")
    s = S.scene(t, bg="rojo", enter="cut")
    toma(s, "cadena", "cadena", t + 0.9)

    s = S.scene(t + 0.9, bg="rojo", enter="whip")
    toma(s, "descarga", "descarga-2", S.peek("y le pide ayuda"))
    s.text("zzap", "¡ZZAP!", "ono", "amarillo", 960, 900, t + 0.9, size=155, rot=-5)

    t = S.w("y le pide ayuda")
    s = S.scene(t, bg="multi", enter="cut")
    toma(s, "ayuda", "descarga", S.peek("la frase más dura"))

    t = S.w("la frase más dura")
    s = S.scene(t, bg="tinta", enter="cut")
    toma(s, "frase", "otro-carro", S.clip(1)["start"])
    s.text("dura", "LA FRASE MÁS DURA", "kw", "papel", 960, 900, t, size=110, rot=-3)

    s, c = clipsc(S, 1, luz=1.35)

    t = S.w("Justo en esa parte")
    s = S.scene(t, bg="tinta", enter="cut")
    toma(s, "aaron", "aaron-tumba", S.peek("frente a una tumba"))
    s.text("tio", "EL TÍO AARON", "kw", "amarillo", 960, 900, t, size=110, rot=-3)

    t = S.w("frente a una tumba")
    s = S.scene(t, bg="multi", enter="whip")
    toma(s, "jeff", "tumba", S.peek("Los dos Miles aprendieron"))
    nombre = S.w("Jefferson Morales")
    s.text("jefferson", "JEFFERSON MORALES", "kw", "papel", 960, 900, nombre, size=110, rot=-3)
    tag(s, "C", t + 0.2)

    t = S.w("Los dos Miles aprendieron")
    s = S.scene(t, bg="papel", enter="cut")
    toma(s, "familia", "foto-familia", S.peek("Uno aprendió"))

    t = S.w("Uno aprendió")
    s = S.scene(t, bg="tinta", enter="cut")
    toma(s, "ojos", "miles-ojos", S.peek("El otro que los héroes"))
    s.text("salvan", "LOS HÉROES SALVAN", "ttl", "amarillo", 1080, 880, t, size=145, rot=-4)

    t = S.w("El otro que los héroes")
    s = S.scene(t, bg="rojo", enter="whip")
    toma(s, "otro-piensa", "otro-piensa", S.t1)
    s.text("mueren", "LOS HÉROES MUEREN", "ttl", "papel", 1080, 880, t, size=145, rot=-4)
