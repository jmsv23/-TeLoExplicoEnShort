"""2 / 6 · Doom se roba la película (consenso) · Nik Strange rompe el consenso."""
from esc_largo._k import TGV, avatar, memeclip, mudo, spot, still, ytclip


def build(S):
    s = S.scene(S.t0, bg="doom", enter="ink", color="doom")
    still(s, "oj", "doom-ojos-verdes.jpg", (0, 0, 1920, 1080), None, kb=S.peek("regresó con todo"), pos="50% 40%", scale=1.2)
    t = S.w("el aura de Doom")
    s.text("au", "EL AURA DE DOOM", "ttl", "amarillo", 960, 880, t, size=170, rot=-4, misreg=True)

    s = S.scene(S.w("regresó con todo"), bg="tinta", enter="cut")
    spot(s, "iam", TGV, 6.1, s.start + 0.05, 4.6, slam=False, tag="SPOT OFICIAL")
    mudo(s, "leo", "leo-senalando", s.start + 0.9, 3.2, (1300, 640, 560, 315), rot=4, frm="R")
    t = S.w("lo explica mejor")
    s.cinta("kd", "LA BOTELLA DE KANDOR", color="amarillo", top=80, rot=-3, at=t)
    ytclip(S, 0, "kandor", bg="doom")

    s = S.scene(S.w("le gustó más este Doom"), bg="papel", enter="pageflip")
    still(s, "m", "doom-mascara.jpg", (60, 80, 620, 920), s.start + 0.05, kb=S.peek("siempre hay alguien"), frm="L", pos="50% 30%")
    avatar(s, "p", "peli", 860, 230, s.start + 0.1, size=200, rot=-5)
    s.globo("g1", "MEJOR QUE EL THANOS DE ENDGAME", 1000, 150, 860, 170, s.start + 0.3, size=50, rot=-2)
    t = S.w("ese es intocable")
    s.sello("int", "(EL DE INFINITY WAR, INTOCABLE)", 1340, 400, t, color="rojo", rot=-4, size=40)
    t = S.w("salió más contento")
    avatar(s, "h", "hdc", 860, 590, t, size=200, rot=4)
    s.globo("g2", "MÁS CONTENTO CON DOOM QUE CON THANOS", 1000, 510, 860, 170, t + 0.2, size=46, rot=2)
    t = S.w("sesenta reacciones")
    avatar(s, "st", "strip", 860, 920, t, size=200, rot=-3)
    s.globo("g3", "60 REACCIONES: HASTA LOS HATERS LO AMAN", 1000, 850, 860, 170, t + 0.3, size=44, rot=-1)

    s = S.scene(S.w("siempre hay alguien"), bg="tinta", enter="whip")
    avatar(s, "n", "nik", 500, 520, s.start + 0.1, size=400, rot=-4, label="NIK STRANGE")
    t = S.w("Doom impone")
    s.text("im", "IMPONE", "kw", "papel", 1350, 330, t, size=110, rot=-3)
    t = S.w("las peleas")
    s.text("pe", "PELEAS INCREÍBLES", "kw", "papel", 1350, 500, t, size=90, rot=2)
    t = S.w("pero que su historia")
    s.text("pr", "PERO…", "ono", "rojo", 1350, 720, t, size=200, rot=-6)
    ytclip(S, 1, "nik", bg="ceniza")
    memeclip(S, 2, "«¡DAÑO EMOCIONAL!»", ono="¡OUCH!")

    s = S.scene(S.w("O sea, el actor"), bg="papel", enter="cut")
    t = S.w("el actor está perfecto")
    s.text("ac", "ACTOR: 10", "ttl", "heroe", 960, 360, t, size=190, rot=-4)
    t = S.w("necesita más guion")
    s.text("gu", "GUION: ¿?", "ttl", "rojo", 960, 640, t, size=190, rot=3, misreg=True)
    t = S.w("la queja número uno")
    s.cinta("q1", "LA QUEJA N.º 1 →", color="rojo", top=880, rot=-4, at=t)
