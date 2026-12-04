from esc_short_01._k import still

# v2 (1-dic-2026): el v1 abría con una toma borrosa (un hombro) y «Los hijos de Wanda»; 59.2 % lo descartaba.
# Ahora el segundo 0 es la familia completa del final de WandaVision (Wanda, Visión, Billy y Tommy),
# nítida y reconocible, con la pregunta encima. Luego Billy y Tommy de ahora, en movimiento.


def build(S):
    s = S.scene(S.t0, bg="heroe", enter="cut", color="heroe")
    t_sv = S.peek("Siguen vivos")
    # fondo: la misma foto, desenfocada y oscura, para llenar el 9:16 sin bandas lisas
    s.img("bgf", "wv-familia-final.jpg", 0, 0, 1080, 1920, None, pos="45% 50%")  # at=None: visible desde el cuadro 0, sin entrada
    s.raw(f'<style>#{s.id("bgf")} img{{filter:blur(24px) brightness(.5) saturate(1.2);transform:scale(1.15)}}</style>')
    # la familia completa en una banda grande al centro
    s.img("fam", "wv-familia-final.jpg", 0, 560, 1080, 800, None, pos="42% 45%")
    s.kenburns("fam", S.t0 + 0.05, t_sv, scale=1.14)
    s.raw(f'<style>#{s.id("fam")} img{{filter:brightness(1.12) contrast(1.08) saturate(1.1)}}</style>')
    s.text("ta", "¿TE ACUERDAS?", "ttl", "amarillo", 540, 450, S.t0 + 0.02, size=150, rot=-5, misreg=True)
    t = S.w("gemelos")
    s.text("gw", "LOS GEMELOS DE WANDAVISION", "kw", "papel", 540, 1520, t, size=72, rot=-3)

    t = S.w("Siguen vivos")
    s = S.scene(t, bg="heroe", enter="whip", color="heroe")
    still(s, "bi", "agatha-billy-teen", (0, 0, 1080, 960), t + 0.02, kb=t + 2.4, pos="50% 35%", scale=1.15, frm="T")
    s.video("to", "vq-like-mother.mp4", 12.0, t + 0.15, 2.45, 0, 960, 1080, 960, pos="50% 35%", frm="B", slam=False, out=False)
    s.text("sv", "¡SIGUEN VIVOS!", "ttl", "amarillo", 540, 960, t + 0.05, size=140, rot=-4, misreg=True)
    t = S.w("Los dos")
    s.sello("ld", "LOS DOS", 540, 1720, t, color="rojo", rot=-6, size=100)
