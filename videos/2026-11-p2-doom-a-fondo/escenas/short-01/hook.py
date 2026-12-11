"""HOOK: RDJ en TGA desde el fotograma 0 (sin animación de entrada) + pregunta enorme; luego el clip con su voz."""
from esc_short_01._k import tag, tv, clipsc, BOX


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="cut")
    tv(s, "rdj", 5.0, S.t0, S.clip(0)["start"] - S.t0 + 0.1, pos="47% 50%")
    s.text("dd", "¿DÓNDE ESTÁ DOOM?", "ttl", "amarillo", 540, 480, S.t0, size=110, rot=-4, misreg=True)
    s.sfx("braam", S.t0, -5)
    t = S.w("Marvel Rivals")
    s.text("mr", "MARVEL RIVALS", "kw", "papel", 540, 1500, t, size=90, rot=-3)
    s.zoom(S.t0 + 0.3, 1.08)

    s, c = clipsc(S, 0)
    tag(s, "C", c["start"] + 0.2)
    s.text("nr", "«NO ESTOY REPRESENTADO»", "kw", "amarillo", 540, 1520, c["start"] + 1.0, size=72, rot=-3)
    s.text("ya", "¡HÁGANLO YA!", "ono", "rojo", 540, 1660, c["start"] + 3.6, size=110, rot=-5)
