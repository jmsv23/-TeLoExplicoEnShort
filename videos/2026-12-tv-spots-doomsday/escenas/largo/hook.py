"""HOOK: Marvel regaló los secretos en anuncios de 15 s. Flash de Magneto, rayo, Steve en la tumba. «Apaga la luz»."""
from esc_largo._k import tv, fz, VUELA, M31, TGV, CEN


def build(S):
    s = S.scene(S.t0, bg="tinta", enter="cut")
    tv(s, "a0", M31, 4.72, S.t0, S.peek("Y luego") - S.t0 + 0.1)
    s.text("tf", "TRÁILER FINAL", "kw", "amarillo", 960, 900, S.t0 + 0.05, size=110, rot=-3)
    t = S.w("sus secretos")
    s.text("se", "SECRETOS GUARDADOS", "kw", "papel", 960, 180, t, size=80, rot=-2)
    s = S.scene(S.w("Y luego"), bg="rojo", enter="whip")
    tv(s, "a1", CEN, 8.2, s.start + 0.02, S.peek("Magneto contra") - s.start + 0.1, box=(110, 60, 1700, 956))
    t = S.w("una sola semana")
    s.text("us", "EN UNA SEMANA", "ttl", "amarillo", 960, 160, t, size=120, rot=-4)
    t = S.w("quince segundos")
    s.text("15", "ANUNCIOS DE 15 SEGUNDOS", "kw", "papel", 960, 930, t, size=90, rot=-3, misreg=True)
    s.sfx("slam", t, -8)

    s = S.scene(S.w("Magneto contra"), bg="doom", enter="cut", color="doom")
    tv(s, "mg", TGV, 6.3, s.start, S.peek("Thor con un rayo") - s.start + 0.1)
    s.text("mg1", "MAGNETO VS DOOM", "kw", "amarillo", 960, 940, s.start + 0.1, size=90, rot=-3)
    s = S.scene(S.w("Thor con un rayo"), bg="heroe", enter="whip", color="heroe")
    tv(s, "th", M31, 13.56, s.start, S.peek("Y Steve Rogers") - s.start + 0.1)
    s.text("oc", "¿OTRO COLOR?", "ttl", "amarillo", 960, 930, s.start + 0.3, size=130, rot=-4)
    s = S.scene(S.w("Y Steve Rogers"), bg="tinta", enter="cut")
    fz(s, "tb", VUELA, 38.6, at=s.start + 0.02, kb=S.peek("Si pones"), scale=1.15)
    t = S.w("frente a una tumba")
    s.text("ut", "UNA TUMBA", "ttl", "papel", 960, 180, t, size=150, rot=-4, misreg=True)
    t = S.w("hijo de Doctor Doom")
    s.sello("hd", "DEL HIJO DE DOOM", 960, 930, t, color="doom", rot=-6, size=90)
    s.sfx("braam", t, -6)

    s = S.scene(S.w("Si pones"), bg="papel", enter="pageflip")
    for k, (src, tt, x) in enumerate([(TGV, 7.5, 70), (M31, 4.5, 670), (VUELA, 38.3, 1270)]):
        fz(s, f"p{k}", src, tt, (x, 230, 580, 330), at=s.start + 0.1 + 0.25 * k, frm="B", rot=(-3, 2, -2)[k])
    t = S.w("contar la película")
    s.text("cp", "YA PUEDES CONTAR LA PELÍCULA", "kw", "rojo", 960, 760, t, size=82, rot=-3)
    t = S.w("Seis escenas")
    s.text("6e", "6 ESCENAS", "ttl", "tinta", 960, 950, t, size=140, rot=-4, misreg=True)
    t = S.w("Apaga la luz")
    s = S.scene(t, bg="tinta", enter="ink")
    fz(s, "lz", M31, 2.6, at=t + 0.02, kb=S.t1, scale=1.15)
    s.text("al", "APAGA LA LUZ", "kw", "amarillo", 960, 540, t + 0.15, size=110, rot=-3)
