"""PREGUNTA DE DEBATE a la mitad: ¿cuál de estas cinco se cumple?"""
from esc_largo._k import fz, still, REF


def build(S):
    s = S.scene(S.t0, bg="papel", enter="pageflip")
    s.text("mt", "¡VAMOS A LA MITAD!", "kw", "rojo", 960, 120, S.t0 + 0.1, size=90, rot=-3)
    caras = [(REF, 90, "STEVE MALO"), (REF, 185, "LOKI"), (REF, 440, "DOOM = TONY"), (REF, 400, "OTRO ACTOR"), (REF, 1040, "DOOMBOT")]
    pal = ["Steve malvado", "Loki protector", "la cara de Tony", "otro actor", "Doom de lata"]
    for k, ((src, tt, lab), w) in enumerate(zip(caras, pal)):
        fz(s, f"c{k}", src, tt, (40 + k * 375, 260, 355, 440), at=S.w(w) - 0.1, frm="B", rot=(-3, 2, -2, 3, -1)[k], label=lab)
    t = S.w("Cuál de estas cinco")
    s.text("cq", "¿CUÁL SE CUMPLE?", "ttl", "tinta", 960, 830, t, size=150, rot=-4, misreg=True)
    t = S.w("comentarios")
    s.text("cm", "TE LEO EN COMENTARIOS", "kw", "heroe", 960, 990, t, size=70, rot=-2)
    s.sfx("ding", t, -6)
