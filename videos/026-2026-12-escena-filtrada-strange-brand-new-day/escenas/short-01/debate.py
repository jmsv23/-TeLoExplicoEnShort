from esc_short_01._k import still, FULLV


def build(S):
    s = S.scene(S.t0, bg="rojo", enter="whip")
    still(s, "sl", "v-strange-lista", FULLV, s.start + 0.02, kb=S.t1, pos="50% 35%", scale=1.12)
    t = S.w("le creerías")
    s.text("lc", "¿LE CREERÍAS?", "ttl", "amarillo", 540, 1400, t, size=150, rot=-5, misreg=True, zoom=True)
    t = S.w("dos veces")
    s.sello("x2", "¡ROMPIÓ EL MULTIVERSO DOS VECES!", 540, 1620, t - 0.4, color="tinta", rot=-4, size=54)
