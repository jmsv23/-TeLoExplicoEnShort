from esc_short_01._k import ENDGAME, frame, live, motion_frame, photo


def build(S):
    s = S.scene(S.t0, bg="multi", enter="cut", color="multi")
    # Three quick preview panels keep the setup card moving and foreshadow the candidates.
    motion_frame(s, "preview-steve", "spot-steve-vuela.mp4", 41.0, S.t0,
                 crop="crop=500:560:850:140,eq=gamma=1.65:brightness=0.12",
                 box=(35, 1030, 320, 480), pos="50% 35%")
    photo(s, "preview-tobey", "tobey.jpg", S.t0, box=(380, 1030, 320, 480), pos="50% 35%")
    motion_frame(s, "preview-mjolnir", ENDGAME, 64.0, S.t0,
                 crop="crop=1200:800:300:120,eq=gamma=1.5:brightness=0.08",
                 box=(725, 1030, 320, 480), pos="50% 50%")
    for panel in ("preview-steve", "preview-tobey", "preview-mjolnir"):
        s.kenburns(panel, S.t0 + 0.05, S.t1, scale=1.12, x=8)
    s.text("three", "TRES SOSPECHOSAS", "ttl", "amarillo", 540, 680,
           S.w("Hay tres sospechosas"), size=120, rot=-3)
    s.text("open-q", "¿CUÁL ES?", "kw", "papel", 540, 830, S.t0 + 0.05,
           size=115, rot=-3)

    # Crop tightly onto Steve's face, cutting off the Turkish caption and foreign corner marks.
    t = S.w("Teoría")
    s = S.scene(t, bg="heroe", enter="cut", color="heroe")
    motion_frame(s, "steve-clear", "spot-steve-vuela.mp4", 36.0, t,
                 crop="crop=600:650:700:120,eq=gamma=1.35:brightness=0.08",
                 box=(80, 590, 920, 960), pos="50% 45%", kb=S.peek("Filtración"))
    s.text("counter1", "1 / 3", "ttl", "amarillo", 920, 650, t, size=96, rot=3)
    t_incursion = S.w("Steve causó la incursión")
    s.text("incursion", "STEVE CAUSÓ<br>LA INCURSIÓN", "kw", "papel", 540, 1510,
           t_incursion, size=88, rot=-3)
    s.sello("theory1", "TEORÍA", 540, 1780, t, color="multi", rot=-5, size=72)
    s.zoom(t_incursion, amt=1.12)
    s.shake("steve-clear", t_incursion, amp=8, dur=0.4)

    t = S.w("Filtración")
    t_tobey = S.w("Tobey")
    s = S.scene(t, bg="rojo", enter="cut", color="rojo")
    photo(s, "tobey", "tobey.jpg", t, box=(115, 410, 850, 900), pos="50% 38%")
    s.kenburns("tobey", t + 0.1, S.peek("Otra teoría"), scale=1.18, x=0, y=-8)
    s.text("counter2", "2 / 3", "ttl", "amarillo", 920, 650, t, size=96, rot=3)
    s.text("tobey-opens", "TOBEY ABRE<br>LA PELÍCULA", "kw", "papel", 540, 1390,
           t_tobey, size=88, rot=-3)
    s.sello("leak", "FILTRACIÓN", 540, 1710, t, color="rojo", rot=-5, size=68)
    s.shake("tobey", t_tobey, amp=18, dur=0.45)
    s.shake("leak", t + 0.2, amp=12, dur=0.35)
    s.zoom(t_tobey, amt=1.14)

    t = S.w("Otra teoría")
    s = S.scene(t, bg="heroe", enter="cut", color="heroe")
    # The clip is dark in its source; brighten it and crop the studio watermark with the portrait framing.
    # Hold a brightened representative frame under the short moving clip so the card
    # remains visually grounded after the live source ends.
    motion_frame(s, "steve-mjolnir-hold", ENDGAME, 64.0, t,
                 crop="crop=1400:790:260:145,eq=gamma=1.5:contrast=1.08:brightness=0.10",
                 box=(0, 230, 1080, 1450), pos="50% 50%")
    s.raw(f'<style>#{s.id("steve-mjolnir-hold")} img{{filter:brightness(1.3)}}</style>')
    live(s, "steve-mjolnir", ENDGAME, 64.0, t, 2.8, pos="50% 50%",
         scale=1.2, origin="50% 50%", brightness=2.0)
    s.text("counter3", "3 / 3", "ttl", "amarillo", 920, 650, t, size=96, rot=3)
    s.text("unworthy", "¿YA NO ES<br>DIGNO?", "ono", "amarillo", 540, 1250,
           S.w("digno del Mjolnir"), size=118, rot=-4)
    s.sello("theory3", "TEORÍA", 540, 1640, t, color="multi", rot=-5, size=72)
    s.sfx("braam", t, -7)

    # Hold Steve with the hammer through the beat before the closing question.
    t_bridge = S.t1 - 0.6
    s = S.scene(t_bridge, bg="heroe", enter="cut", color="heroe")
    motion_frame(s, "steve-mjolnir-bridge", ENDGAME, 64.0, t_bridge,
                 crop="crop=1400:790:260:145,eq=gamma=1.5:contrast=1.08:brightness=0.10",
                 box=(0, 230, 1080, 1450), pos="50% 50%")
