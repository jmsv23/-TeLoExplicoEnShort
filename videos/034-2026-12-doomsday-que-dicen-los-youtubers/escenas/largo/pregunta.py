"""PREGUNTA DE DEBATE · ¿le crees a la crítica o a los youtubers?"""
from esc_largo._k import avatar, ytclip, IMG

RT = (f'<img src="{IMG}cap-rt-48.png" style="position:absolute;inset:0;width:100%;height:100%;object-fit:contain;background:#fff" />')


def build(S):
    s = S.scene(S.t0, bg="papel", enter="halftone")
    s.text("q1", "¿LE CREES A", "kw", "tinta", 960, 130, S.t0 + 0.05, size=90, rot=-2)
    t = S.w("la crítica")
    s.panel("rt", RT, 120, 300, 720, 210, "#ffffff", -4, t, "L")
    s.text("o", "¿O…", "ono", "rojo", 960, 430, t + 0.4, size=150, rot=-6)
    t = S.w("a los youtubers")
    for k, key in enumerate(["peli", "tc", "fdf", "kandor"]):
        avatar(s, f"a{k}", key, 1180 + (k % 2) * 250, 330 + (k // 2) * 250, t + k * 0.15, size=200, rot=(5 if k % 2 else -5), sfx=(k == 0))
    t = S.w("su teoría")
    s.cinta("tc", "LA TEORÍA DE HABLEMOS DE CINE", color="amarillo", top=860, rot=-3, at=t)
    ytclip(S, 0, "hdc")

    s = S.scene(S.w("Basado o no basado"), bg="tinta", enter="cut")
    s.text("b", "¿BASADO O NO BASADO?", "ttl", "amarillo", 960, 420, s.start + 0.05, size=150, rot=-4, misreg=True)
    t = S.w("Te leo")
    s.cap("cm", "TE LEO EN LOS COMENTARIOS 👇", t, left=560, top=700, width=800)
