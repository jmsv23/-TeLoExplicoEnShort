from esc_short_01._k import still


def build(S):
    s = S.scene(S.t0, bg="doom", enter="whip", color="doom")
    still(s, "dc", "doom-rdj-mascara", (0, 0, 1080, 1920), S.t0 + 0.02, kb=S.peek("Porque"), pos="50% 45%", scale=1.12, frm="B")
    t = S.w("con ellos")
    s.text("ce", "¿CON SUS HIJOS…", "ttl", "amarillo", 540, 520, t, size=84, rot=-4)
    t = S.w("o con Doom")
    s.text("cd", "…O CON DOOM?", "ttl", "rojo", 540, 700, t, size=96, rot=-4)
    t = S.w("Porque")
    s = S.scene(t, bg="heroe", enter="whip", color="heroe")
    # v2: el loop regresa a la foto de la familia del arranque (antes: vq-abrazo, que se veía como un hombro)
    s.img("bgf", "wv-familia-final.jpg", 0, 0, 1080, 1920, t + 0.01, frm="B", pos="45% 50%")
    s.raw(f'<style>#{s.id("bgf")} img{{filter:blur(24px) brightness(.5) saturate(1.2);transform:scale(1.15)}}</style>')
    still(s, "fam", "wv-familia-final", (0, 560, 1080, 800), t + 0.02, kb=S.t1, pos="42% 45%", scale=1.14, frm="B")
    s.raw(f'<style>#{s.id("fam")} img{{filter:brightness(1.12) contrast(1.08) saturate(1.1)}}</style>')
    t = S.w("siguen vivos")
    s.text("sv", "SIGUEN VIVOS", "ttl", "amarillo", 540, 1500, t, size=130, rot=-4, misreg=True)
