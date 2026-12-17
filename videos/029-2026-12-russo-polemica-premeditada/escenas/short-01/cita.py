from esc_short_01._k import motion_frame, photo_contain


def build(S):
    s = S.scene(S.t0, bg="papel", enter="pageflip", color="papel")
    photo_contain(s, "russo-cita", "russo-prensa.jpg", S.t0 + 0.02,
                  box=(40, 700, 1000, 400), bg="tinta")
    s.kenburns("russo-cita", S.t0 + 0.1, S.peek("Es premeditada"), scale=1.18, x=10)
    s.text("joe-russo", "JOE RUSSO", "ttl", "tinta", 540, 560, S.w("Joe Russo"),
           size=82, rot=-2)

    t = S.w("Sabemos dónde va a estar la polémica")
    s.globo("quote-box", "SABEMOS DÓNDE VA A ESTAR<br>LA POLÉMICA", 70, 1160, 940, 250,
            t, kind="globo", size=58, rot=-2)
    s.sello("confirmed-quote", "CONFIRMADO", 780, 1480, S.w("polémica"),
            color="heroe", rot=-5, size=54)
    t = S.w("Es premeditada")
    s.text("premeditada", "ES PREMEDITADA", "ono", "rojo", 540, 1690, t,
           size=112, rot=-4)
    s.shake("russo-cita", t, amp=8, dur=0.55)
    s.shake("confirmed-quote", t, amp=10, dur=0.36)
    s.sfx("braam", t, -7)

    t = S.w("Y no la van a arreglar")
    s = S.scene(t, bg="multi", enter="cut", color="multi")
    motion_frame(s, "doom-secret-wars", "trailer-final.mp4", 99.0, t,
                 crop="crop=900:650:600:150,eq=gamma=1.2:brightness=0.05",
                 box=(40, 510, 1000, 880), pos="50% 50%", kb=S.t1)
    s.text("secret-wars", "SECRET WARS", "ttl", "amarillo", 540, 760, t,
           size=142, rot=-3)
    t_filming = S.w("Secret Wars")
    s.text("filming-jan", "SE FILMA EN ENERO", "kw", "papel", 540, 1040,
           t_filming, size=82, rot=-2)
    s.sello("confirmed-secret", "CONFIRMADO", 540, 1270, t_filming + 0.55,
            color="heroe", rot=-4, size=54)
    s.shake("confirmed-secret", t_filming + 0.55, amp=10, dur=0.35)
