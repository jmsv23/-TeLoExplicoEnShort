"""Cierre emocional, sin sellos ni llamada a suscribirse."""
from esc_largo._k import toma


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="cut")
    toma(s, "arana", "arana-a", S.peek("Miles le ofrece una familia"))
    s.text("una", "UNA ARAÑA", "ttl", "papel", 960, 900, s.start + 0.1, size=170, rot=-4, misreg=True)

    s = S.scene(S.w("Miles le ofrece una familia"), bg="rojo", enter="cut", color="rojo")
    toma(s, "foto", "foto-familia", S.peek("Y de lo que escoja"))
    s.text("familia", "UNA FAMILIA", "ttl", "amarillo", 960, 900, s.start + 0.1, size=170, rot=-4, misreg=True)

    s = S.scene(S.w("Y de lo que escoja"), bg="ceniza", enter="cut")
    toma(s, "piensa", "otro-piensa", S.peek("que un papá vuelva"))

    s = S.scene(S.w("que un papá vuelva"), bg="tinta", enter="cut")
    toma(s, "abrazo", "abrazo-atardecer", S.t1)
