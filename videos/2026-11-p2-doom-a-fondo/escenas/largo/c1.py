"""CAP. 1 · 1962 · El villano sin pasado: Lee (nombre), Kirby (la Muerte), FF #5."""
from esc_largo._k import tag, still, cap_anio, FULL


def build(S):
    cap_anio(S, "1962", "El villano sin pasado", n=1)

    s = S.scene(S.w("Los Cuatro Fantásticos se venden"), bg="ciencia", enter="whip", color="ciencia")
    still(s, "lk", "foto-lee-kirby", (140, 120, 820, 700), s.start + 0.05, kb=S.peek("Lee eligió"), frm="L", pos="50% 35%", label="JACK KIRBY Y STAN LEE")
    s.text("4f", "4", "ttl", "papel", 1450, 360, s.start + 0.15, size=320, rot=-6, misreg=True)
    t = S.w("necesita un villano")
    s.globo("nv", "¡NECESITO UN VILLANO!", 1080, 640, 720, 200, t - 0.2, size=60)

    s = S.scene(S.w("Lee eligió el nombre"), bg="papel", enter="pageflip")
    tag(s, "C", s.start + 0.1)
    s.text("dd", "DOCTOR DOOM", "ttl", "doom", 960, 420, s.start + 0.1, size=230, rot=-5, misreg=True, zoom=True)
    t = S.w("elocuente en su sencillez")
    s.globo("el", "«ELOCUENTE EN SU SENCILLEZ…»", 160, 640, 800, 220, t, size=54, rot=-2)
    t = S.w("magnífico en su amenaza")
    s.globo("ma", "«…MAGNÍFICO EN SU AMENAZA»", 980, 760, 800, 220, t, size=54, rot=2)
    s.cap("sl", "STAN LEE", s.start + 0.3, left=60, top=900, width=380)

    s = S.scene(S.w("Kirby puso la imagen"), bg="doom", enter="ink", color="doom")
    still(s, "ko", "comic-doom-kirby-origen", (120, 80, 1000, 840), s.start + 0.05, kb=S.peek("La carne tiene"), frm="L", pos="40% 40%", label="JACK KIRBY")
    t = S.w("la idea clásica de la Muerte")
    s.text("lm", "LA MUERTE", "ttl", "papel", 1500, 300, t, size=150, rot=-6, misreg=True)
    t = S.w("Máscara de Hierro")
    s.text("hm", "EL HOMBRE DE LA MÁSCARA DE HIERRO", "kw", "amarillo", 1500, 560, t - 0.3, size=48, rot=-3)
    s = S.scene(S.w("La carne tiene misericordia"), bg="tinta", enter="cut")
    still(s, "mk", "doom-cerca", FULL, s.start + 0.02, kb=S.peek("En su primera"), scale=1.2, pos="50% 45%")
    s.globo("cm", "«LA CARNE TIENE MISERICORDIA»", 140, 100, 900, 220, s.start + 0.2, size=56)
    t = S.w("Por eso la máscara")
    s.text("pm", "POR ESO LA MÁSCARA", "ttl", "amarillo", 960, 920, t, size=120, rot=-4, misreg=True)
    s.sfx("slam", t, -4)

    s = S.scene(S.w("En su primera aparición"), bg="papel", enter="pageflip")
    tag(s, "K", s.start + 0.1)
    still(s, "ff5", "comic-ff5-portada", (120, 60, 720, 960), s.start + 0.05, frm="L", pos="50% 30%", label="FANTASTIC FOUR #5 · 1962", kb=S.peek("Solo sabemos"))
    t = S.w("casi no tiene pasado")
    s.text("np", "¿Y SU PASADO?", "ttl", "rojo", 1350, 220, t, size=120, rot=-4)
    s = S.scene(S.w("Solo sabemos"), bg="ciencia", enter="whip", color="ciencia")
    still(s, "pr", "comic-ff5-prisioneros", (100, 60, 900, 960), s.start + 0.05, frm="L", pos="50% 30%", kb=S.peek("Nada más"))
    t = S.w("Reed Richards")
    s.img("rr", "reed-recorte.png", 1080, 120, 340, 780, t - 0.1, frm="R", rot=3, label="REED")
    t = S.w("experimento prohibido")
    s.text("ep", "EXPERIMENTO PROHIBIDO", "kw", "rojo", 1560, 300, t, size=58, rot=-4)
    t = S.w("lo expulsaron")
    s.sello("ex", "¡EXPULSADO!", 1560, 700, t, color="rojo", rot=-9, size=96)
    s.sfx("stamp", t, -3)

    s = S.scene(S.w("Nada más"), bg="tinta", enter="ink")
    s.text("sh", "UN VILLANO SIN HISTORIA", "ttl", "papel", 960, 440, s.start + 0.1, size=130, rot=-4, misreg=True)
    t = S.w("dos años")
    s.text("2a", "2 AÑOS DE MISTERIO", "kw", "amarillo", 960, 760, t, size=90, rot=-3, zoom=True)
