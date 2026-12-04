"""Short 01 · el récord (1080×1920). Cortes cada 1-1.5 s. Arranca con Gosling en movimiento y la pregunta en grande;
el último plano repite el del segundo 0 para que el Short cierre en bucle."""


def _gancho(S, t, t1, t2):
    S.add("foto", t, "corte", video="b-kade-cabina-2", kb="in", pos="45% 30%", kick="RÉCORD · STAR WARS",
          l1="EL TRÁILER MÁS VISTO", l2="¿DE QUIÉN ES?", t1=t1, t2=t2, fs1=80, fs2=120)


def hook(S):
    w = S.w
    _gancho(S, S.t0, S.t0, S.t0 + 0.15)
    S.add("foto", w("de la historia"), "corte", video="b-celebration-publico", kb="in", kick="HISTORIA DE STAR WARS")
    S.add("foto", w("no es de Luke"), "corte", img="luke-skywalker", kb="in", pos="50% 30%", l2="NO ES DE LUKE",
          t2=w("no es de Luke"), fs2=96)
    S.add("foto", w("Ni de Rey"), "corte", img="rey-skywalker", kb="r", pos="62% 30%", l2="NI DE REY", t2=w("Ni de Rey"), fs2=110)
    S.add("foto", w("Es de Ryan Gosling"), "zoom", video="b-kade-cabina", kb="in", pos="50% 30%", l1="ES DE",
          l2="RYAN GOSLING", t1=w("Es de"), t2=w("Ryan Gosling"), fs2=92)


def ranking(S):
    w = S.w
    S.add("titulo", w("Empatados en cuarto"), "latigo", kick="CUARTO LUGAR", l1="#4", l2="EMPATADOS", t1=w("Empatados"),
          t2=w("en cuarto"), fs1=150, fs2=120)
    S.add("foto", w("El despertar de la Fuerza"), "corte", img="poster-force-awakens", kb="in", pos="50% 30%", kick="#4 · 2015")
    S.add("foto", w("El ascenso de Skywalker"), "corte", img="poster-rise-skywalker", kb="in", pos="50% 30%", kick="#4 · 2019")
    S.add("dato", w("Ciento doce millones"), "zoom", num="112", suf=" M", kick="EMPATADOS · #4", label="vistas en un día",
          tn=w("Ciento doce"), tl=w("en un día"))
    S.add("foto", w("Tercero"), "latigo", img="poster-mando-grogu", kb="in", pos="50% 30%", kick="#3 · TERCERO")
    S.add("dato", w("ciento diecinueve"), "zoom", num="119", suf=" M", kick="#3 · MANDALORIAN & GROGU", label="vistas en un día",
          tn=w("ciento diecinueve"))
    S.add("foto", w("Segundo"), "latigo", img="poster-last-jedi", kb="in", pos="50% 30%", kick="#2 · SEGUNDO")
    S.add("dato", w("ciento veinte"), "zoom", num="120", suf=" M", kick="#2 · THE LAST JEDI", label="vistas en un día",
          tn=w("ciento veinte"))
    S.add("foto", w("Y primero"), "latigo", video="b-propulsor", kb="in", kick="#1 · PRIMERO")
    S.add("foto", w("Starfighter"), "zoom", video="b-cabina-final", kb="in", pos="50% 30%", kick="#1", l2="STARFIGHTER",
          t2=w("Starfighter"), fs2=110)
    t = w("Ciento veintiséis")
    S.add("ranking", t, "barrido", kick="TRÁILERS MÁS VISTOS · 24 H",
          items=[("Starfighter", 126, "126 M", t, True), ("The Last Jedi", 120, "120 M", t + 0.2, False),
                 ("Mandalorian & Grogu", 119, "119 M", t + 0.4, False), ("El despertar de la Fuerza", 112, "112 M", t + 0.6, False),
                 ("El ascenso de Skywalker", 112, "112 M", t + 0.8, False)],
          sello="CONFIRMADO", tsello=w("veinticuatro horas"))


def cierre(S):
    w = S.w
    S.add("foto", w("Lo viste"), "latigo", video="b-kade-rone-cantina", kb="in", pos="60% 30%", l2="¿LO VISTE?", t2=w("Lo viste"), fs2=130)
    S.add("foto", w("Su personaje es nuevo"), "corte", video="b-kade-mirada", kb="in", pos="50% 30%", l1="UN PERSONAJE",
          l2="NUEVO", t1=w("Su personaje"), t2=w("es nuevo"), fs2=150)
    S.add("foto", w("y ya le ganó"), "zoom", video="b-explosion-nave", kb="in", l2="LE GANÓ", t2=w("le ganó"), fs2=150)
    S.add("foto", w("saga Skywalker"), "corte", video="b-hiperespacio", kb="in", l1="A TODA LA", l2="SAGA SKYWALKER",
          t1=w("a toda la"), t2=w("saga Skywalker"), fs2=92)
    S.add("foto", w("Porque el tráiler"), "latigo", video="b-valle", kb="r", kick="PORQUE…")
    _gancho(S, w("de Star Wars"), w("el tráiler más visto"), w("de Star Wars") + 0.2)
