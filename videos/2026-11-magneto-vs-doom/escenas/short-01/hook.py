from esc_short_01._k import tag, still, tv, clipsc

BOX = (0, 560, 1080, 800)


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="cut")
    tv(s, "mg", 6.3, S.t0, S.peek("La máscara") - S.t0 + 0.1, box=BOX, pos="45% 50%")
    s.text("ct", "CONTROLA TODO EL METAL", "kw", "amarillo", 540, 420, S.t0 + 0.05, size=84, rot=-3)
    s.speed("sp", S.t0 + 0.05, mode="radial", dur=0.5)
    s.zoom(S.t0 + 0.3, 1.1)
    s = S.scene(S.w("La máscara"), bg="doom", enter="whip", color="doom")
    still(s, "mj", "mascara-verde", BOX, s.start + 0.02, kb=S.peek("Por qué"), pos="40% 50%", scale=1.15)
    t = S.w("es de metal")
    s.text("em", "¡ES DE METAL!", "ono", "papel", 540, 1500, t, rot=-6)
    s = S.scene(S.w("Por qué"), bg="rojo", enter="cut")
    still(s, "ov", "ojos-verdes", BOX, s.start + 0.02, kb=S.clip(0)["start"], scale=1.2, pos="50% 50%")
    s.text("pq", "¿POR QUÉ NO PUDO?", "ttl", "amarillo", 540, 420, s.start + 0.05, size=110, rot=-4, misreg=True)
    s.sfx("braam", s.start, -6)
    s, c = clipsc(S, 0)
    tag(s, "C", c["start"] + 0.2)
    s.text("ysd", "«YO SOY DOOM»", "kw", "amarillo", 540, 1520, c["start"] + 0.8, size=90, rot=-3)
