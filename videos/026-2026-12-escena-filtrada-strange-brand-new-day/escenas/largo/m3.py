"""MOMENTO 3/6 · «El multiverso se colapsa». Wong sospecha. PREGUNTA DE DEBATE."""
from esc_largo._k import tag, still, full, REC
import lib as L


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="ink")
    full(s, "wp", "wong-sospecha", S.t0 + 0.02, S.peek("Se nos acaba"), scale=1.12, label=REC)
    t = S.w("dónde ha estado")
    s.globo("dh", "¿DÓNDE HAS ESTADO?", 1060, 140, 720, 180, t - 0.2, size=60)
    t = S.w("no saluda")
    s.sello("ns", "SIN SALUDO", 400, 860, t, color="rojo", rot=-8, size=80)

    s = S.scene(S.w("Se nos acaba"), bg="multi", enter="whip", color="multi")
    full(s, "sc", "strange-mom-closeup", s.start + 0.02, S.peek("con toda la calma"), scale=1.16, pos="50% 35%", label="MULTIVERSO DE LA LOCURA")
    tag(s, "F", s.start + 0.2)
    t = S.w("el tiempo")
    s.globo("ti", "«SE NOS ACABA EL TIEMPO»", 140, 140, 820, 200, t - 0.3, size=58)
    t = S.w("se está colapsando")
    s.text("co", "¡EL MULTIVERSO SE COLAPSA!", "ttl", "amarillo", 960, 900, t - 0.5, size=110, rot=-4, misreg=True, zoom=True)
    s.sfx("braam", t, -6)

    s = S.scene(S.w("con toda la calma"), bg="papel", enter="pageflip")
    still(s, "wc", "wong-santuario", (980, 120, 820, 820), s.start + 0.02, kb=S.peek("Pero luego"), frm="R", pos="50% 40%")
    t = S.w("ya lo sé")
    s.globo("ys", "«SÍ, YA LO SÉ»", 120, 300, 760, 220, t - 0.3, size=80, rot=-3)
    s.text("ca", "CALMA TOTAL", "kw", "tinta", 500, 700, t + 0.3, size=70, rot=-3)

    s = S.scene(S.w("Pero luego"), bg="rojo", enter="whip")
    full(s, "ws", "wong-sospecha", s.start + 0.02, S.peek("Y es justo"), scale=1.14, label=REC)
    t = S.w("con sospecha")
    s.text("sos", "¿SOSPECHA?", "ono", "amarillo", 1500, 240, t, rot=-6)
    t = S.w("tejido de la realidad")
    s.globo("tr", "«NO SERÍA LA PRIMERA VEZ»", 140, 760, 900, 200, t - 0.8, size=58)

    s = S.scene(S.w("Y es justo"), bg="multi", enter="halftone", color="multi")
    t = S.w("No Way Home")
    s.obj("p1", L.portal(460), 520, 480, t - 0.2, how="pop")
    s.text("nwh", "NO WAY HOME", "kw", "papel", 520, 840, t, size=72, rot=-3)
    t = S.w("lo volvió a hacer")
    s.obj("p2", L.portal(460), 1400, 480, t, how="pop")
    s.text("mdl", "MULTIVERSO DE LA LOCURA", "kw", "papel", 1400, 840, t + 0.3, size=62, rot=-3)
    t = S.w("estaba escondido")
    s.text("x2", "¡2 VECES!", "ttl", "amarillo", 960, 200, t - 0.6, size=150, rot=-5, misreg=True)

    s = S.scene(S.w("Y aquí te pregunto"), bg="rojo", enter="whip")
    still(s, "sq", "strange-mom-closeup", (560, 140, 800, 560), s.start + 0.02, kb=S.t1, frm="B", pos="50% 35%")
    t = S.w("le creerías")
    s.text("lc", "¿LE CREERÍAS?", "ttl", "amarillo", 960, 830, t, size=170, rot=-5, misreg=True, zoom=True)
    t = S.w("tiene la culpa")
    s.sello("cu", "¿CULPABLE?", 1560, 220, t, color="tinta", rot=8, size=80)
    t = S.w("comentarios")
    s.text("cm", "¡COMENTA!", "ono", "papel", 360, 220, t, rot=-6)
