"""Short 03 · versus Kade Auberon contra Han Solo (1080×1920). 4 rondas, cortes cada 1-1.5 s; la pregunta abre y cierra (bucle)."""

FILAS = [("OFICIO", "Contrabandista", "Ladrón de combustible"), ("NAVE", "Halcón Milenario", "G-17 Reaper"),
         ("PROTEGE A", "Luke y Leia", "Rone"), ("ESCONDE", "Nada", "Un sable de luz")]


def _gancho(S, t, t1, t2):
    S.add("foto", t, "corte", video="b-kade-cabina", kb="in", pos="50% 30%", kick="KADE AUBERON VS HAN SOLO",
          l1="¿QUIÉN ES", l2="MEJOR PILOTO?", t1=t1, t2=t2, fs2=110)


def hook(S):
    w = S.w
    _gancho(S, S.t0, S.t0, S.t0 + 0.15)
    S.add("foto", w("contra Han Solo") + 0.2, "latigo", img="han-solo-ford", kb="in", pos="45% 30%", l2="HAN SOLO",
          t2=w("contra Han Solo") + 0.3, fs2=150)
    t = w("Quién es mejor")
    S.add("versus", t, "zoom", kick="¿QUIÉN ES MEJOR PILOTO?", a=("han-solo-ford", "HAN", t), b=("poster-starfighter", "KADE", t + 0.2),
          pos_a="45% 30%", pos_b="72% 30%")


def oficio(S):
    w = S.w
    S.add("titulo", w("Oficio"), "latigo", kick="RONDA 1 / 4", l2="OFICIO", t2=w("Oficio"), fs2=170)
    S.add("foto", w("era contrabandista") - 0.4, "corte", img="han-solo-ford", kb="r", pos="45% 30%", kick="HAN",
          l2="CONTRABANDISTA", t2=w("contrabandista"), fs2=88)
    S.add("foto", w("es ladrón") - 0.4, "latigo", video="b-kade-capucha", kb="in", pos="50% 30%", kick="KADE", l1="LADRÓN DE",
          l2="COMBUSTIBLE", t1=w("es ladrón"), t2=w("de combustible"), fs2=100)
    S.add("foto", w("perfora asteroides"), "corte", video="b-planeta", kb="in", l2="PERFORA ASTEROIDES",
          t2=w("perfora asteroides"), fs2=80)


def nave(S):
    w = S.w
    S.add("titulo", w("La nave"), "latigo", kick="RONDA 2 / 4", l2="LA NAVE", t2=w("La nave"), fs2=170)
    S.add("foto", w("tiene el Halcón") - 0.3, "corte", img="halcon-milenario", kb="in", kick="HAN", l1="HALCÓN", l2="MILENARIO",
          t1=w("Halcón"), t2=w("Milenario"), fs2=120)
    S.add("foto", w("un G diecisiete") - 0.8, "latigo", video="b-kade-cabina-noche", kb="in", pos="50% 30%", kick="KADE")
    S.add("foto", w("un G diecisiete"), "corte", video="b-cabina-roja", kb="in", l2="G-17 REAPER", t2=w("Reaper"), fs2=120)
    S.add("foto", w("imperial"), "corte", video="b-simbolo-imperial", kb="in", sello="IMPERIAL", tsello=w("imperial"), fsello=56,
          ysello=760)
    S.add("foto", w("según él"), "zoom", video="b-bosque-persecucion", kb="in", l2="LA MÁS RÁPIDA", t2=w("la nave más rápida"), fs2=110)
    S.add("foto", w("jamás construida"), "corte", video="b-valle", kb="r", l1="JAMÁS", l2="CONSTRUIDA", t1=w("jamás"),
          t2=w("construida"), fs2=120)


def protege(S):
    w = S.w
    S.add("titulo", w("A quién protege"), "latigo", kick="RONDA 3 / 4", l1="A QUIÉN", l2="PROTEGE", t1=w("A quién"),
          t2=w("protege"), fs2=150)
    S.add("foto", w("a Luke y a Leia") - 0.4, "corte", img="luke-skywalker", kb="in", pos="50% 30%", kick="HAN",
          l2="LUKE Y LEIA", t2=w("a Luke"), fs2=120)
    S.add("foto", w("a Rone") - 0.5, "latigo", video="b-rone", kb="in", pos="45% 30%", kick="KADE", l2="RONE", t2=w("a Rone"), fs2=180)
    S.add("foto", w("un niño que llegó"), "corte", video="b-kade-rone-cantina", kb="r", pos="60% 30%", l1="UN NIÑO QUE",
          l2="LO BUSCÓ", t1=w("un niño"), t2=w("a buscarlo"), fs2=130)


def secreto(S):
    w = S.w
    S.add("titulo", w("Lo que esconde"), "latigo", kick="RONDA 4 / 4", l1="LO QUE", l2="ESCONDE", t1=w("Lo que"),
          t2=w("esconde"), fs2=150)
    S.add("foto", w("nada") - 0.6, "corte", img="han-solo-ford", kb="out", bn=True, pos="45% 30%", kick="HAN", l2="NADA",
          t2=w("nada"), fs2=200)
    S.add("foto", w("un sable de luz") - 0.5, "zoom", video="b-sable-gastado", kb="in", pos="55% 50%", kick="KADE",
          l1="UN SABLE", l2="DE LUZ", t1=w("un sable"), t2=w("de luz"), fs2=160)
    S.add("foto", w("en su nave"), "corte", video="b-kade-nave-interior", kb="in", pos="60% 30%", kick="EN SU NAVE")


def cierre(S):
    w = S.w
    S.add("foto", w("Hasta el director"), "latigo", video="b-levy", kb="in", pos="60% 30%", kick="SHAWN LEVY · DIRECTOR",
          l1="LO COMPARA CON", l2="HARRISON FORD", t1=w("lo compara"), t2=w("Harrison Ford"), fs2=96, sello="CONFIRMADO",
          tsello=w("Harrison Ford") + 0.4, fsello=44)
    t = w("Tú dime")
    S.add("versus", t, "zoom", kick="TÚ DECIDES", a=("han-solo-ford", "HAN", t), b=("poster-starfighter", "KADE", t + 0.15),
          pos_a="45% 30%", pos_b="72% 30%", filas=[(lab, a, b, t + 0.3 + k * 0.25) for k, (lab, a, b) in enumerate(FILAS)])
    _gancho(S, w("mejor piloto") - 0.4, w("quién es"), w("mejor piloto"))
