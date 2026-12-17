"""Short 02 · ¿un Skywalker secreto? (1080×1920). Sello TEORÍA. Cortes cada 1-1.5 s; cierra en bucle con el plano del segundo 0."""


def _gancho(S, t, t1, t2):
    S.add("foto", t, "corte", video="b-kade-cabina-2", kb="in", pos="45% 30%", kick="RYAN GOSLING · STAR WARS",
          l1="¿ES UN", l2="SKYWALKER?", t1=t1, t2=t2, fs2=130, sello="TEORÍA", tsello=t2 + 0.35, fsello=48)


def hook(S):
    w = S.w
    _gancho(S, S.t0, S.t0, S.t0 + 0.15)
    S.add("foto", w("se llama"), "corte", video="b-kade-mirada", kb="in", pos="50% 30%", l1="SE LLAMA", l2="KADE",
          t1=w("se llama"), t2=w("se llama") + 0.3, fs2=170)
    S.add("foto", w("en Star Wars"), "corte", video="b-hiperespacio", kb="in", kick="STAR WARS · 2027")
    S.add("foto", w("Y en los cómics"), "latigo", img="legacy-1-portada", kb="in", pos="50% 20%", kick="CÓMICS · 2006")
    S.add("foto", w("existió un"), "zoom", img="cade-skywalker", kb="in", pos="45% 20%", l1="CADE", l2="SKYWALKER",
          t1=w("existió un") + 0.4, t2=w("existió un") + 0.8, fs2=110)


def coincidencias(S):
    w = S.w
    S.add("titulo", w("Uno:"), "latigo", kick="COINCIDENCIA 1 / 3", l1="KADE", l2="CADE", t1=w("Uno"),
          t2=w("el nombre"), fs1=150, fs2=190)
    S.add("foto", w("Casi idéntico"), "corte", video="b-kade-cabina", kb="in", pos="50% 30%", l2="CASI IDÉNTICO",
          t2=w("Casi idéntico"), fs2=96)
    S.add("foto", w("Dos:"), "latigo", img="cade-skywalker-sable", kb="in", pos="50% 25%", kick="COINCIDENCIA 2 / 3")
    S.add("foto", w("dejó a los Jedi"), "corte", img="legacy-1-portada", kb="out", pos="50% 35%", kick="DEJÓ A LOS JEDI")
    S.add("foto", w("y se volvió"), "corte", img="cade-skywalker", kb="r", pos="45% 20%", l2="PIRATA",
          t2=w("se volvió pirata"), fs2=170)
    S.add("foto", w("es el autoproclamado"), "latigo", video="b-kade-capucha", kb="in", pos="50% 30%", kick="KADE",
          l2="PIRATA", t2=w("Pirata de las"), fs2=170)
    S.add("foto", w("Rocas de Kaneen"), "corte", video="b-planeta", kb="in", l1="DE LAS ROCAS", l2="DE KANEEN",
          t1=w("Rocas"), t2=w("de Kaneen"), fs2=120)
    S.add("foto", w("Tres:"), "latigo", img="cade-skywalker-sable", kb="out", bn=True, pos="50% 40%", kick="COINCIDENCIA 3 / 3")
    S.add("foto", w("escondía su pasado"), "corte", img="cade-skywalker", kb="in", bn=True, pos="45% 20%", l1="PASADO JEDI",
          l2="ESCONDIDO", t1=w("su pasado"), t2=w("Jedi"), fs2=120)
    S.add("foto", w("Y en la nave"), "corte", video="b-kade-nave-interior", kb="in", pos="60% 30%", kick="LA NAVE DE KADE")
    S.add("foto", w("hay un sable"), "zoom", video="b-sable-gastado", kb="in", pos="55% 50%", l1="UN SABLE",
          l2="ESCONDIDO", t1=w("un sable de luz"), t2=w("escondido"), fs2=120)


def problema(S):
    w = S.w
    S.add("foto", w("Ojo"), "latigo", video="b-kade-mirada", kb="in", pos="50% 30%", kick="OJO",
          sello="TEORÍA DE FANS", tsello=w("teoría de fans"), fsello=56, ysello=760)
    S.add("titulo", w("Y tiene un problema"), "zoom", kick="PERO", l1="UN PROBLEMA", l2="ENORME", t1=w("un problema"),
          t2=w("enorme"), fs2=170)
    S.add("foto", w("en el canon"), "corte", video="b-hiperespacio", kb="in", kick="EN EL CANON")
    S.add("foto", w("Luke nunca"), "corte", img="luke-skywalker", kb="in", pos="50% 30%", l1="LUKE NUNCA", l2="TUVO HIJOS",
          t1=w("Luke nunca"), t2=w("tuvo hijos"), fs2=130)


def cierre(S):
    w = S.w
    S.add("foto", w("Casualidad o pista"), "latigo", video="b-sable-gastado", kb="out", pos="55% 50%", l1="¿CASUALIDAD",
          l2="O PISTA?", t1=w("Casualidad"), t2=w("o pista"), fs2=150)
    S.add("foto", w("Te leo"), "corte", video="b-kade-rone-nave", kb="in", pos="60% 30%", kick="TE LEO EN COMENTARIOS")
    S.add("foto", w("Porque no es"), "corte", video="b-kade-mirada", kb="in", pos="50% 30%", l1="NO ES", l2="CASUALIDAD",
          t1=w("no es casualidad"), t2=w("casualidad", n=2), fs2=120)
    _gancho(S, w("Gosling se llame"), w("Gosling se llame"), w("se llame"))
