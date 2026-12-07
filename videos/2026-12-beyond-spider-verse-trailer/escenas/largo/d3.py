"""DETALLE 3: el mural de Jeff cuestiona la regla de Miguel."""
from esc_largo._k import toma, foto, tag


def build(S):
    s = S.scene(S.t0, bg="multi", enter="cut")
    t = S.w("Detalle tres")
    toma(s, "mural", "mural-vuelo", S.peek("El Merodeador cruza"))
    s.text("pista", "LA PISTA", "ttl", "amarillo", 960, 900, t, size=170, rot=-4)

    t = S.w("El Merodeador cruza")
    s = S.scene(t, bg="multi", enter="whip")
    toma(s, "vuelo", "mural-vuelo", S.peek("y detrás de él"), zoom=1.2)

    t = S.w("y detrás de él")
    s = S.scene(t, bg="tinta", enter="cut")
    toma(s, "zoom", "mural-zoom", S.peek("Ponle pausa"))
    s.text("mural", "UN MURAL", "kw", "amarillo", 960, 900, t, size=110, rot=-3)

    t = S.w("Ponle pausa")
    s = S.scene(t, bg="rojo", enter="cut")
    toma(s, "pausa", "ax-mural", S.peek("Esposo héroe padre"), zoom=1.15)
    s.sello("pausa-txt", "PAUSA", 1510, 880, t + 0.1, color="rojo", rot=-7, size=76)
    tag(s, "C", t + 0.2)

    t = S.w("Esposo héroe padre")
    s = S.scene(t, bg="tinta", enter="whip")
    toma(s, "mural", "mural-zoom", S.peek("O sea que en ese mundo"), zoom=1.2)
    s.text("familia", "ESPOSO · HÉROE · PADRE", "kw", "papel", 960, 900, t, size=105, rot=-3)

    t = S.w("O sea que en ese mundo")
    s = S.scene(t, bg="multi", enter="cut")
    toma(s, "jeff", "jeff-capitan", S.peek("Y también murió"))
    s.text("capitan", "TAMBIÉN CAPITÁN", "kw", "amarillo", 960, 900, t, size=110, rot=-3)

    t = S.w("Y también murió")
    s = S.scene(t, bg="tinta", enter="cut")
    toma(s, "tumba", "tumba", S.peek("Ahora piénsalo"))
    s.text("murio", "TAMBIÉN MURIÓ", "ttl", "papel", 960, 900, t, size=160, rot=-4)
    tag(s, "C", t + 0.2)

    t = S.w("Ahora piénsalo")
    s = S.scene(t, bg="tinta", enter="whip")
    toma(s, "nuca", "otro-nuca", S.peek("no hay Spider-Man"))
    s.text("piensa", "PIÉNSALO", "kw", "amarillo", 960, 900, t, size=115, rot=-4)

    t = S.w("no hay Spider-Man")
    s = S.scene(t, bg="multi", enter="cut")
    toma(s, "ciudad", "azotea-ciudad", S.peek("No había ningún evento"))
    s.text("sin-spider", "SIN SPIDER-MAN", "ttl", "papel", 960, 900, t, size=160, rot=-4)

    t = S.w("No había ningún evento")
    s = S.scene(t, bg="tinta", enter="cut")
    toma(s, "miguel", "miguel-cara", S.peek("Y el capitán murió"))
    s.text("sin-evento", "SIN EVENTO CANÓNICO", "kw", "amarillo", 960, 900, t, size=105, rot=-3)

    t = S.w("Y el capitán murió")
    s = S.scene(t, bg="rojo", enter="whip")
    toma(s, "murio", "tumba", S.peek("Esta es mi lectura"), zoom=1.25)
    s.text("de-todos", "MURIÓ DE TODOS MODOS", "ttl", "amarillo", 1090, 880, t, size=130, rot=-4)
    s.sfx("braam", t, -6)

    t = S.w("Esta es mi lectura")
    s = S.scene(t, bg="multi", enter="cut")
    toma(s, "lectura", "mural-2", S.peek("Pero si Jeff muere"))
    s.text("no-conf", "NO ESTÁ CONFIRMADO", "kw", "papel", 960, 900, t, size=108, rot=-3)
    tag(s, "L", t + 0.2)

    t = S.w("Pero si Jeff muere")
    s = S.scene(t, bg="papel", enter="cut")
    foto(s, "con-spider", "jeff-puente", (70, 130, 870, 800), t - 0.05, frm="L", t=0.2, rot=-2)
    foto(s, "sin-spider", "ax-mural", (980, 130, 870, 800), t, frm="R", rot=2, pos="50% 50%")
    s.text("lc", "CON SPIDER-MAN", "kw", "papel", 520, 850, t + 0.1, size=95, rot=-3)
    s.text("ls", "SIN SPIDER-MAN", "kw", "amarillo", 1415, 850, t + 0.5, size=95, rot=2)

    t = S.w("tal vez esa muerte")
    s = S.scene(t, bg="tinta", enter="cut")
    toma(s, "tinta", "tinta-jeff", S.peek("Tal vez solo es"))
    s.text("sostiene", "¿NO SOSTIENE NADA?", "kw", "amarillo", 960, 900, t, size=108, rot=-3)

    t = S.w("Tal vez solo es")
    s = S.scene(t, bg="tinta", enter="cut")
    toma(s, "aaron", "aaron-tumba", S.peek("Y hay otro caso"))
    s.text("tragedia", "SOLO UNA TRAGEDIA", "ttl", "papel", 960, 900, t, size=160, rot=-4)

    t = S.w("Y hay otro caso")
    s = S.scene(t, bg="multi", enter="whip")
    toma(s, "papa", "ap-papa", S.peek("En la película anterior renunció"))
    s.text("gwen", "EL PAPÁ DE GWEN", "kw", "amarillo", 960, 900, t, size=112, rot=-3)

    t = S.w("En la película anterior renunció")
    s = S.scene(t, bg="tinta", enter="cut")
    toma(s, "renuncia", "ap-papa", S.peek("Y ahí sigue"), zoom=1.2)
    s.text("renuncio", "RENUNCIÓ", "ttl", "amarillo", 960, 900, t, size=175, rot=-4)
    tag(s, "C", t + 0.2)

    t = S.w("Y ahí sigue")
    s = S.scene(t, bg="rojo", enter="cut")
    toma(s, "abrazo", "ap-abrazo", S.t1)
    s.text("vivo", "SIGUE VIVO", "ttl", "rojo", 960, 900, t, size=175, rot=-4)
