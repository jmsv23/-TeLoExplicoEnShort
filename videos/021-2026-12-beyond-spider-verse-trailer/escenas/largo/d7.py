"""DETALLE 7: el trato de Miguel y el precio para los dos Miles."""
from esc_largo._k import toma, clipsc, tag


def build(S):
    s = S.scene(S.t0, bg="rojo", enter="cut")
    toma(s, "azc", "azotea-ciudad", S.peek("Volvamos a la azotea"))
    s.text("trato", "EL TRATO", "ttl", "amarillo", 960, 900, s.start + 0.1, size=170, rot=-4, misreg=True)

    s = S.scene(S.w("Volvamos a la azotea"), bg="tinta", enter="whip")
    toma(s, "azt", "azotea-trato", S.peek("lado a lado"))

    s = S.scene(S.w("lado a lado"), bg="multi", enter="cut")
    toma(s, "nuc", "otro-nuca", S.peek("Vamos frase por frase"))

    s = S.scene(S.w("Vamos frase por frase"), bg="rojo", enter="cut", color="rojo")
    toma(s, "mca", "miguel-cara", S.peek("Se suponía que eras"))
    s.text("frase", "FRASE POR FRASE", "kw", "amarillo", 960, 900, s.start + 0.1, size=110, rot=-3)

    s = S.scene(S.w("Se suponía que eras"), bg="tinta", enter="cut")
    toma(s, "era", "azotea-trato", S.peek("Es verdad"), zoom=1.2)
    s.text("uno", "ERAS UNO DE NOSOTROS", "kw", "papel", 960, 900, s.start + 0.1, size=110, rot=-3)
    tag(s, "C", s.start + 0.25)

    s = S.scene(S.w("Es verdad"), bg="multi", enter="whip")
    toma(s, "ara", "arana-a", S.peek("Él pudo ser"))
    s.text("suya", "LA ARAÑA ERA SUYA", "kw", "amarillo", 960, 900, s.start + 0.1, size=110, rot=-3)

    s = S.scene(S.w("Él pudo ser"), bg="rojo", enter="cut")
    toma(s, "ser", "arana-d", S.peek("Te puedo dar"))
    s.text("sp", "PUDO SER SPIDER-MAN", "ttl", "amarillo", 1080, 880, s.start + 0.1, size=135, rot=-4, misreg=True)

    s = S.scene(S.w("Te puedo dar"), bg="tinta", enter="cut", color="tinta")
    toma(s, "dar", "miguel-cara", S.peek("Y mientras lo dice"), zoom=1.2)
    s.text("quit", "LO QUE ÉL TE QUITÓ", "kw", "papel", 960, 900, s.start + 0.1, size=110, rot=-3)
    tag(s, "C", s.start + 0.25)

    s = S.scene(S.w("Y mientras lo dice"), bg="multi", enter="cut")
    toma(s, "ara2", "arana-b", S.peek("una araña con el número"))

    s = S.scene(S.w("una araña con el número"), bg="rojo", enter="whip")
    toma(s, "ara3", "arana-a", S.peek("y luego a un Spider-Man"))
    s.text("42", "42", "ttl", "amarillo", 420, 560, S.w("cuarenta y dos"), size=220, rot=-4, misreg=True)

    s = S.scene(S.w("y luego a un Spider-Man"), bg="multi", enter="cut")
    toma(s, "ara4", "arana-d", S.peek("Miguel no dice la palabra"))

    s = S.scene(S.w("Miguel no dice la palabra"), bg="ceniza", enter="cut")
    toma(s, "opi", "otro-piensa", S.peek("Pero es la lectura"))
    s.text("poder", "¿PODERES?", "ttl", "papel", 960, 180, s.start + 0.1, size=160, rot=-4, misreg=True)
    tag(s, "L", s.start + 0.25)

    s = S.scene(S.w("Pero es la lectura"), bg="rojo", enter="cut")
    toma(s, "lect", "arana-d", S.peek("Si me ayudas a encontrarlo"), zoom=1.2)
    s.text("clara", "LA LECTURA MÁS CLARA", "kw", "amarillo", 960, 900, s.start + 0.1, size=105, rot=-3)

    s = S.scene(S.w("y medios como Deadline"), bg="multi", enter="cut")
    toma(s, "lee", "otro-piensa", S.peek("Si me ayudas a encontrarlo"))

    s = S.scene(S.w("Si me ayudas a encontrarlo"), bg="tinta", enter="whip")
    toma(s, "nuc2", "otro-nuca", S.peek("Ahí está el precio"))
    s.text("ayuda", "AYÚDAME A ENCONTRARLO", "kw", "papel", 960, 900, s.start + 0.1, size=105, rot=-3)
    tag(s, "C", s.start + 0.25)

    s = S.scene(S.w("Ahí está el precio"), bg="rojo", enter="cut")
    toma(s, "atado", "miles-atado", S.peek("Y fíjate en la trampa"))
    s.text("precio", "EL PRECIO", "ttl", "amarillo", 960, 900, s.start + 0.1, size=170, rot=-4, misreg=True)

    s = S.scene(S.w("Y fíjate en la trampa"), bg="tinta", enter="cut")
    toma(s, "port", "miguel-portales", S.peek("si Miguel atrapa a Miles"))
    s.text("trampa", "LA TRAMPA", "kw", "papel", 960, 900, s.start + 0.1, size=120, rot=-3)

    s = S.scene(S.w("si Miguel atrapa a Miles"), bg="multi", enter="whip")
    toma(s, "tunel", "miles-tunel", S.peek("Jeff muere"))

    s = S.scene(S.w("Jeff muere"), bg="tinta", enter="cut")
    toma(s, "jeff", "tinta-jeff", S.peek("Le está pidiendo"))
    s.text("muere", "JEFF MUERE", "ttl", "papel", 960, 900, s.start + 0.1, size=170, rot=-4, misreg=True)

    s = S.scene(S.w("Le está pidiendo"), bg="rojo", enter="cut", color="rojo")
    toma(s, "abz", "otro-abrazo", S.peek("que deje a otro hijo"))
    s.text("hijo", "UN HIJO SIN PAPÁ", "kw", "amarillo", 960, 900, s.start + 0.1, size=115, rot=-3)

    s = S.scene(S.w("que deje a otro hijo"), bg="multi", enter="cut")
    toma(s, "atard", "abrazo-atardecer", S.peek("Acepta"))

    s = S.scene(S.w("Acepta"), bg="ceniza", enter="whip")
    toma(s, "opi2", "otro-piensa", S.peek("El tráiler no lo dice"))
    s.text("acepta", "¿ACEPTA?", "ttl", "amarillo", 960, 180, s.start + 0.1, size=170, rot=-4, misreg=True)

    s = S.scene(S.w("El tráiler no lo dice"), bg="tinta", enter="cut")
    toma(s, "par", "otro-parado", S.peek("Hay una persecución"))
    s.text("nose", "NO SE SABE", "kw", "papel", 960, 900, s.start + 0.1, size=120, rot=-3)

    s = S.scene(S.w("Hay una persecución"), bg="multi", enter="whip")
    toma(s, "corre", "merodeador-corre", S.peek("moto contra telaraña"))

    s = S.scene(S.w("moto contra telaraña"), bg="rojo", enter="cut")
    toma(s, "moto", "moto", S.peek("y el Merodeador ataca"))
    s.text("vs", "MOTO VS TELARAÑA", "kw", "amarillo", 960, 900, s.start + 0.1, size=110, rot=-3)

    s = S.scene(S.w("y el Merodeador ataca"), bg="tinta", enter="whip")
    toma(s, "ataque", "ataque", S.peek("Eso apunta a que sí"))
    s.text("slash", "¡SLASH!", "ono", "amarillo", 1440, 820, s.start + 0.1, rot=-6, hold=0.9)

    s = S.scene(S.w("Eso apunta a que sí"), bg="rojo", enter="cut", color="rojo")
    toma(s, "pelea", "pelea", S.peek("Pero después está esto"))
    s.text("apunta", "¿APUNTA A QUE SÍ?", "kw", "papel", 960, 900, s.start + 0.1, size=110, rot=-3)
    tag(s, "L", s.start + 0.25)

    s = S.scene(S.w("Pero después está esto"), bg="multi", enter="cut")
    toma(s, "dos", "dos-miles", S.clip(0)["start"])

    s, c = clipsc(S, 0, luz=1.3)

    s = S.scene(S.w("Es de familia"), bg="rojo", enter="cut", color="rojo")
    toma(s, "foto", "foto-familia", S.peek("No necesita una araña"))
    s.text("familia", "ES DE FAMILIA", "ttl", "amarillo", 960, 900, s.start + 0.1, size=160, rot=-4, misreg=True)

    s = S.scene(S.w("No necesita una araña"), bg="multi", enter="cut")
    toma(s, "aranafin", "arana-a", S.peek("Le basta con ser hijo"))

    s = S.scene(S.w("Le basta con ser hijo"), bg="tinta", enter="whip")
    toma(s, "mama", "otro-mama", S.t1)
    s.text("jeff", "HIJO DE JEFF MORALES", "kw", "papel", 960, 900, s.start + 0.1, size=110, rot=-3)
