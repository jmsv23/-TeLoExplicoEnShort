"""CIERRE: lleva al video de los 7 duelos."""
from esc_largo._k import still


def build(S):
    s = S.scene(S.t0, bg="heroe", enter="whip")
    t = S.w("quién sí puede")
    s.text("qs", "¿QUIÉN SÍ PUEDE CON ÉL?", "ttl", "amarillo", 960, 160, t, size=120, rot=-4)
    t = S.w("los siete duelos")
    s.img("th", "a-thor.jpg", 160, 320, 420, 560, t - 0.2, frm="L", rot=-4)
    s.img("rd", "a-reed.jpg", 750, 320, 420, 560, t, frm="B", rot=2)
    s.img("mg", "a-magneto.jpg", 1340, 320, 420, 560, t + 0.2, frm="R", rot=4)
    s.text("7d", "7 DUELOS", "ttl", "rojo", 960, 920, t + 0.4, size=150, rot=-4, misreg=True)
    t = S.w("en este video")
    s.text("ev", "▶ ESTE VIDEO", "kw", "papel", 1500, 960, t, size=80, rot=-3, zoom=True)
