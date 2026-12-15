from esc_short_01._k import TRAILER, live, photo, photo_contain


def build(S):
    # Doom is already moving at frame zero; the question is visible without an entrance animation.
    s = S.scene(S.t0, bg="tinta", enter="cut", color="doom")
    photo(s, "cover-frame", "doom-russo-portada.jpg", None, box=(0, 0, 1080, 1920),
          pos="50% 50%", frm="B")
    live(s, "doom-open", TRAILER, 99.0, S.t0, 0.92, pos="72% 50%", scale=1.0,
         origin="72% 50%", brightness=1.0)
    s.raw('<div class="c" style="left:540px;top:930px"><span class="ttl ttl--amarillo" '
          'style="font-size:164px;line-height:.82;--rot:-5deg">¿A<br>PROPÓSITO?</span></div>')
    s.sfx("braam", S.t0, -4)

    t = S.w("Los directores") + 0.62
    s = S.scene(t, bg="heroe", enter="cut", color="heroe")
    photo_contain(s, "russo-wide", "russo-prensa.jpg", t, box=(40, 450, 1000, 560), bg="tinta")
    s.text("directores", "LOS DIRECTORES", "ttl", "amarillo", 540, 720, t, size=112, rot=-3)
    t2 = S.w("qué te va a enojar")
    s.text("ya-saben", "YA SABEN QUÉ TE VA A ENOJAR", "kw", "papel", 540, 1250, t2,
           size=76, rot=-3)
    t_end = S.t1
    s.kenburns("russo-wide", t + 0.1, min(t + 1.0, t_end), scale=1.14)

    # Intercut Doom and the directors so the hook changes visual every second.
    td = t + 1.15
    s = S.scene(td, bg="doom", enter="cut", color="doom")
    live(s, "doom-hook-cut", TRAILER, 99.0, td, 0.72, pos="72% 50%", scale=1.0,
         origin="58% 50%", brightness=1.12)
    tr = td + 0.95
    s = S.scene(tr, bg="heroe", enter="cut", color="heroe")
    photo(s, "russo-return", "russo-prensa.jpg", tr, box=(40, 650, 1000, 520),
          pos="50% 48%", frm="B")
    s.text("directores-return", "LOS DIRECTORES", "ttl", "amarillo", 540, 720, tr,
           size=112, rot=-3)
    s.text("enojar-return", "YA SABEN QUÉ TE VA A ENOJAR", "kw", "papel", 540, 1320,
           tr + 0.1, size=76, rot=-3)
    s.kenburns("russo-return", tr + 0.05, S.t1, scale=1.2, x=12)
