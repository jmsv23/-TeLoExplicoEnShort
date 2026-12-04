from esc_short_01._k import still, clipsc, frame

# v2 (1-dic-2026): el v1 abría con un plano verde casi quieto y 50.8 % lo descartaba en el feed.
# Ahora el segundo 0 es movimiento real: Wanda abriendo los ojos, iluminada, con «¿MUERTA?» enorme.


def build(S):
    s = S.scene(S.t0, bg="doom-osc", enter="cut", color="doom")
    t_doom = S.peek("Y Doom")
    # fotograma final (ojos abiertos) congelado debajo del clip: tapa el hueco hasta «Y Doom»
    s.img("fz", frame("vq-poscreditos-limpio.mp4", 25.75), 0, 0, 1080, 1920, S.t0 + 0.01, frm="B", pos="38% 50%")
    s.raw(f'<style>#{s.id("fz")} img{{filter:brightness(1.6) contrast(1.15) saturate(1.1)}}</style>')
    s.video("ojos", "vq-poscreditos-limpio.mp4", 24.35, S.t0, min(1.55, t_doom - S.t0 + 0.1), 0, 0, 1080, 1920,
            pos="38% 50%", frm="B", slam=False, out=False, bg="transparent")
    s.raw(f'<style>#{s.id("ojos")}-v{{filter:brightness(1.6) contrast(1.15) saturate(1.1)}}</style>')
    s.zoom(S.t0 + 0.05, 1.12)
    s.text("mu", "¿MUERTA?", "ttl", "amarillo", 540, 560, S.t0 + 0.02, size=190, rot=-5, misreg=True)
    s.sfx("braam", S.t0 + 0.02, -6)

    t = S.w("Y Doom")
    s = S.scene(t, bg="doom", enter="whip", color="doom")
    still(s, "dr", "re/doom-rayos", (0, 0, 1080, 1920), t + 0.02, kb=S.clip(0)["start"], pos="64% 40%", scale=1.3, frm="B")
    s.speed("sp", t + 0.05)
    t2 = S.w("la despertó")
    s.text("ld", "DOOM LA DESPERTÓ", "kw", "papel", 540, 520, t2, size=100, rot=-3)
    t3 = S.w("Para qué")
    s.text("pq", "¿PARA QUÉ?", "ttl", "rojo", 540, 1500, t3, size=150, rot=-4, misreg=True)
    s.sfx("slam", t3, -6)

    s, c = clipsc(S, 0, bg="doom-osc")
    s.text("ps", "«TU PODER SERÁ MÍO»", "kw", "amarillo", 540, 1600, c["start"] + 4.6, size=84, rot=-3)
