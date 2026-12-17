from esc_short_01._k import tag, fz, foto, TGV


def build(S):
    s = S.scene(S.t0, bg="doom", enter="ink", color="doom")
    foto(s, "ojos", "doom-poster.jpg", at=S.t0 + 0.02, kb=S.peek("en la premier"), scale=1.3, pos="50% 18%")
    t = S.w("Doom de Downey")
    s.text("dd", "EL DOOM DE DOWNEY", "kw", "papel", 540, 470, t, size=84, rot=-3)
    t = S.w("todos salvan")
    s.sello("sv", "SE SALVA", 540, 1450, t, color="doom", rot=-7, size=140)
    t = S.w("en la premier")
    s = S.scene(t, bg="heroe", enter="whip", color="heroe")
    foto(s, "p1", "premier-rdj.jpg", (30, 560, 520, 700), s.start + 0.02, kb=S.t1, pos="40% 25%", frm="L", rot=-2)
    foto(s, "p2", "premier-evans.jpg", (530, 600, 520, 700), s.start + 0.25, kb=S.t1, pos="50% 20%", frm="R", rot=2)
    foto(s, "p3", "premier-hemsworth.jpg", (180, 1250, 720, 470), S.peek("la mitad") + 0.05, pos="45% 6%", frm="B", rot=-1)
    s.text("pm", "LA PREMIER", "ttl", "amarillo", 540, 450, s.start + 0.1, size=140, rot=-4, misreg=True)
    t = S.w("la mitad")
    s.text("md", "9 DE 18 ENCANTADOS", "kw", "papel", 540, 1780, t, size=76, rot=-3)
    tag(s, "C", t + 0.3, x=260, y=1640)
