"""MOMENTO 6/6 · Luz verde: «ningún lugar es seguro», explosión y negro."""
from esc_largo._k import tag, full, REC


def build(S):
    s = S.scene(S.t0, bg="doom", enter="ink", color="doom")
    full(s, "lv", "luz-verde", S.t0 + 0.02, S.peek("Las defensas"), scale=1.14, label=REC)
    tag(s, "F", S.t0 + 0.3)
    t = S.w("Una luz verde")
    s.text("lvt", "LUZ VERDE", "ttl", "amarillo", 960, 900, t, size=170, rot=-5, misreg=True)
    s.sfx("braam", t, -5)

    s = S.scene(S.w("Las defensas"), bg="tinta", enter="cut")
    full(s, "ej", "escudos-juntos", s.start + 0.02, S.peek("Y Strange dice"), scale=1.14, label=REC)
    t = S.w("impenetrables")
    s.globo("im", "«LAS DEFENSAS SON IMPENETRABLES»", 140, 120, 960, 180, t - 0.8, size=52)
    t = S.w("levantan sus escudos")
    s.text("zz", "¡ZZAP!", "ono", "amarillo", 1550, 860, t, rot=-6)
    s.speed("sp", t, mode="radial", dur=0.5)

    s = S.scene(S.w("Y Strange dice"), bg="rojo", enter="whip")
    full(s, "nc", "strange-no-contra", s.start + 0.02, S.peek("Una explosión"), scale=1.2, label=REC)
    t = S.w("Ningún lugar es seguro")
    s.text("nl", "«NINGÚN LUGAR ES SEGURO»", "ttl", "amarillo", 960, 880, t, size=130, rot=-4, misreg=True, zoom=True)

    s = S.scene(S.w("Una explosión"), bg="doom", enter="cut", color="doom")
    full(s, "ex", "explosion-verde", s.start + 0.02, S.peek("la pantalla"), scale=1.25, label=REC)
    s.text("bo", "¡KRA-BOOOM!", "ono", "papel", 960, 520, s.start + 0.1, size=240, rot=-6)
    s.flash(s.start + 0.05)
    s.shake("ex", s.start + 0.1, amp=22, dur=0.6)
    s = S.scene(S.w("la pantalla"), bg="tinta", enter="ink")
    t = S.w("a negro")
    s.text("fn", "FUNDIDO A NEGRO", "kw", "papel", 960, 540, t - 0.3, size=80, rot=-2)
