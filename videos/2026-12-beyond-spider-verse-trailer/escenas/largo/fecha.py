"""Fecha de estreno, retraso y formato IMAX."""
from esc_largo._k import toma, tag


def build(S):
    s = S.scene(S.t0, bg="rojo", enter="cut")
    toma(s, "titulo", "titulo", S.peek("El dieciocho de junio"))
    s.text("cuando", "¿CUÁNDO SALE?", "kw", "amarillo", 960, 170, s.start + 0.1, size=120, rot=-3)

    s = S.scene(S.w("El dieciocho de junio"), bg="multi", enter="whip")
    toma(s, "equipo", "equipo-miles", S.peek("Iba a salir"))
    s.text("junio", "18 DE JUNIO", "ttl", "amarillo", 960, 780, s.start + 0.1, size=170, rot=-4, misreg=True)
    s.text("ano", "2027", "ttl", "papel", 960, 930, S.w("veintisiete"), size=170, rot=-4, misreg=True)
    tag(s, "C", s.start + 0.25)

    s = S.scene(S.w("Iba a salir"), bg="ceniza", enter="cut")
    toma(s, "familia", "familia-escalera", S.peek("pero entre las huelgas"))
    s.text("marzo", "MARZO DE 2024", "ttl", "papel", 960, 900, s.start + 0.1, size=160, rot=-4, misreg=True)

    s = S.scene(S.w("pero entre las huelgas"), bg="rojo", enter="cut", color="rojo")
    toma(s, "term", "termico", S.peek("y el tiempo que pidió"))
    s.text("huelgas", "LAS HUELGAS", "kw", "amarillo", 960, 900, s.start + 0.1, size=120, rot=-3)

    s = S.scene(S.w("y el tiempo que pidió"), bg="tinta", enter="whip")
    toma(s, "edificio", "tinta-edificio", S.peek("se atrasó más"))

    s = S.scene(S.w("se atrasó más"), bg="multi", enter="cut")
    toma(s, "columpio", "columpio", S.peek("Y según el estudio"))
    s.text("atraso", "+3 AÑOS DE ATRASO", "ttl", "amarillo", 960, 900, s.start + 0.1, size=150, rot=-4, misreg=True)

    s = S.scene(S.w("Y según el estudio"), bg="tinta", enter="cut")
    toma(s, "imax", "txt-imax", S.peek("la primera película animada"))

    s = S.scene(S.w("la primera película animada"), bg="rojo", enter="cut")
    toma(s, "fisk", "fisk", S.peek("Es el final"))
    s.text("primera", "PRIMERA ANIMADA PARA IMAX", "kw", "amarillo", 960, 900, s.start + 0.1, size=90, rot=-3)
    tag(s, "C", s.start + 0.25)

    s = S.scene(S.w("Es el final"), bg="tinta", enter="whip")
    toma(s, "fin", "txt-fin", S.t1)
