from esc_short_01._k import TRAILER, live, photo


def build(S):
    t = S.w("¿Cuál crees?")
    s = S.scene(t, bg="doom", enter="cut", color="doom")
    photo(s, "doom-loop", "doom-cierre.jpg", t, box=(40, 250, 1000, 1120),
          pos="50% 50%", frm="B")
    s.raw(f'<style>#{s.id("doom-loop")} img{{filter:brightness(1.35)}}</style>')
    s.kenburns("doom-loop", t + 0.1, S.t1, scale=1.18)
    # A second moving Doom angle punctuates the question before the image returns for the loop.
    td = t + 2.0
    live(s, "doom-close-punch", TRAILER, 102.0, td, 0.85, pos="58% 50%",
         scale=1.06, origin="58% 50%", brightness=1.12)
    s.text("poll", "¿CUÁL CREES?", "ttl", "amarillo", 540, 1390, t,
           size=132, rot=-4)
    t2 = S.w("ya saben qué te va a enojar")
    s.text("loop", "YA SABEN QUÉ TE VA A ENOJAR", "kw", "papel", 540, 1660,
           t2, size=68, rot=-2)
    s.shake("poll", t2, amp=10, dur=0.4)
    s.sfx("braam", t2, -8)
