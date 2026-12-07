"""DEBATE: ¿aceptas el trato o ayudas a Miles?"""
from esc_largo._k import toma, foto


def build(S):
    s = S.scene(S.t0, bg="multi", enter="cut")
    t = S.w("Así que te pregunto")
    toma(s, "nuca", "otro-nuca", S.peek("Perdiste a tu papá"))
    s.text("tu", "¿Y TÚ?", "ttl", "amarillo", 960, 900, t, size=180, rot=-4)

    t = S.w("Perdiste a tu papá")
    s = S.scene(t, bg="tinta", enter="whip")
    toma(s, "abrazo", "otro-abrazo", S.peek("Y alguien te ofrece"))
    s.text("perdiste", "PERDISTE A TU PAPÁ", "kw", "papel", 960, 900, t, size=110, rot=-3)

    t = S.w("Y alguien te ofrece")
    s = S.scene(t, bg="multi", enter="cut")
    toma(s, "trato", "azotea-trato", S.peek("los poderes que debían"))

    t = S.w("los poderes que debían")
    s = S.scene(t, bg="rojo", enter="whip")
    toma(s, "arana", "arana-d", S.peek("Aceptas el trato"))
    s.text("poderes", "TUS PODERES", "ttl", "amarillo", 960, 900, t, size=175, rot=-4)

    t = S.w("Aceptas el trato")
    s = S.scene(t, bg="papel", enter="cut")
    foto(s, "miguel", "miguel-cara", (70, 130, 870, 800), t - 0.05, frm="L", rot=-2)
    foto(s, "miles", "miles-perfil", (980, 130, 870, 800), t, frm="R", rot=2, pos="92% 50%")
    s.text("l1", "¿ACEPTAS?", "ttl", "amarillo", 505, 880, t + 0.1, size=130, rot=-4)
    s.text("l2", "¿LO AYUDAS?", "ttl", "papel", 1415, 880, t + 0.9, size=130, rot=3)

    t = S.w("Escribe")
    s = S.scene(t, bg="rojo", enter="cut")
    toma(s, "ataque", "ataque", S.t1, zoom=1.08)
    s.text("comenta", "COMENTA", "kw", "papel", 960, 200, t, size=120, rot=-3)
    acepta = S.w("«acepto»")
    s.text("acepto", "«ACEPTO»", "ttl", "amarillo", 960, 480, acepta, size=175, rot=-4)
    ayuda = S.w("«lo ayudo»")
    s.text("ayudo", "«LO AYUDO»", "ttl", "papel", 960, 720, ayuda, size=170, rot=-4)
