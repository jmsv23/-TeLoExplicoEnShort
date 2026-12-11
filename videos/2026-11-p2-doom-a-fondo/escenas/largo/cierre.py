"""CIERRE: cierra el bucle 1 (¿qué hay debajo?) con Kirby: una cicatriz pequeña; Doom se esconde de sí mismo."""
from esc_largo._k import still, FULL


def build(S):
    s = S.scene(S.t0, bg="papel", enter="pageflip")
    still(s, "ko", "comic-doom-kirby-origen", (120, 120, 900, 760), S.t0 + 0.05, frm="L", pos="35% 40%", label="JACK KIRBY", kb=S.peek("Doom no se esconde"))
    t = S.w("una cicatriz pequeña")
    s.text("cp", "UNA CICATRIZ PEQUEÑA", "ttl", "rojo", 1440, 400, t, size=90, rot=-4, misreg=True)

    s = S.scene(S.w("Doom no se esconde"), bg="tinta", enter="ink")
    still(s, "oj", "doom-ojos-verdes", FULL, s.start + 0.02, kb=S.peek("El dieciocho"), scale=1.3)
    s.text("nm", "NO SE ESCONDE DEL MUNDO…", "kw", "papel", 960, 160, s.start + 0.1, size=80, rot=-3)
    t = S.w("Se esconde de sí mismo")
    s.text("sm", "…SE ESCONDE DE SÍ MISMO", "ttl", "amarillo", 960, 920, t, size=110, rot=-4, misreg=True, zoom=True)
    s.sfx("braam", t, -5)

    s = S.scene(S.w("El dieciocho de diciembre"), bg="doom", enter="halftone", color="doom")
    still(s, "ps", "doom-poster", (640, 40, 640, 1000), s.start + 0.05, frm="B", pos="50% 30%", kb=S.t1, scale=1.1)
    s.text("18", "18 · DIC", "ttl", "amarillo", 330, 400, s.start + 0.15, size=150, rot=-5, misreg=True)
    t = S.w("nunca fue su cara")
    s.text("nc", "NUNCA FUE SU CARA", "ttl", "papel", 1500, 700, t, size=90, rot=-4, misreg=True)
