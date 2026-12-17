"""HOOK · la crítica la reprobó → Michael Scott → «yo no la he visto» → los youtubers → el marcador."""
from esc_largo._k import avatar, marcador, memeclip, still, IMG

RT = (f'<img src="{IMG}cap-rt-48.png" style="position:absolute;inset:0;width:100%;height:100%;object-fit:contain;background:#fff" />')


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="cut", color="doom")
    still(s, "dp", "doom-poster.jpg", (0, 0, 1920, 1080), None, kb=S.clip(0)["start"], pos="50% 22%", scale=1.15)
    s.text("cr", "LA CRÍTICA YA HABLÓ", "ttl", "papel", 960, 150, S.t0 + 0.02, size=110, rot=-3, sfx=False)
    s.sfx("braam", S.t0 + 0.02, -6)
    t = S.w("Cuarenta y ocho")
    s.panel("rt", RT, 180, 330, 900, 262, "#ffffff", -4, t, "L")
    s.text("p48", "48 %", "ttl", "rojo", 1450, 470, t + 0.1, size=240, rot=-6, misreg=True)
    t = S.w("tomate podrido")
    s.sello("pod", "¡PODRIDA!", 640, 720, t, color="rojo", rot=-8, size=90)
    t = S.w("dijo que es la peor")
    s.globo("ind", "«LA PEOR PELÍCULA EN LA HISTORIA DE MARVEL»", 960, 640, 860, 260, t, size=56, rot=2)
    s.shake("rt", t + 0.3, amp=14)

    memeclip(S, 0, "¡NO, DIOS, POR FAVOR, NO!", ono="¡NOOO!")

    s = S.scene(S.w("pero aquí va"), bg="papel", enter="whip")
    s.text("pt", "PLOT TWIST:", "kw", "rojo", 960, 260, s.start + 0.1, size=120, rot=-4)
    t = S.w("todavía no la veo")
    s.text("nv", "YO TODAVÍA NO LA VEO", "ttl", "tinta", 960, 520, t, size=150, rot=-3, misreg=True)
    t = S.w("La veo el lunes")
    s.sello("lun", "LA VEO EL LUNES", 960, 820, t, color="heroe", rot=-6, size=90)

    s = S.scene(S.w("Así que hice"), bg="heroe", enter="halftone")
    t = S.w("reseñas de los youtubers")
    s.text("yt", "LAS RESEÑAS DE LOS YOUTUBERS", "kw", "amarillo", 960, 140, t, size=96, rot=-3)
    keys = ["peli", "tc", "fdf", "kandor", "cem", "combo", "andru", "nik", "hdc"]
    for k, key in enumerate(keys):
        x = 330 + (k % 5) * 315 + (160 if k >= 5 else 0)
        y = 430 if k < 5 else 760
        avatar(s, f"a{k}", key, x, y, t + 0.35 + k * 0.28, size=230, rot=(-6 if k % 2 else 5), sfx=(k % 3 == 0))
    t = S.w("Horas y horas")
    s.text("hh", "HORAS Y HORAS", "ono", "rojo", 960, 980, t, size=120, rot=-5)

    s = S.scene(S.w("Y llevé un marcador"), bg="papel", enter="pageflip")
    marcador(s, "mk", "?", "?", "?", s.start + 0.1, box=(360, 250, 1200, 480), rot=-2, big=True, frm="B")
    t = S.w("no se parece nada")
    s.sello("ne", "≠ 48 %", 1600, 820, t, color="rojo", rot=-8, size=110)
    t = S.w("sin spoilers")
    s.sello("ss", "SIN SPOILERS", 420, 860, t, color="heroe", rot=-6, size=90)
