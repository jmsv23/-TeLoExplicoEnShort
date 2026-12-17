"""Dirección visual del largo (16:9, estilo Hiperespacio). Una función por sección del guion.

S.w("frase") → segundo en que la voz la dice. S.add(tipo, t, entrada, **params).
Salto a hiperespacio (entrada «salto») una vez por sección, para cambiar de tema.
B-roll mudo: ids de assets/manifest.json → cortes (b-*). Clips con sonido: clip-*.
"""


def clip(S, name, tag="", entrada="iris"):
    b = S.clip_beat(name)
    S.add("clip", b["start"], entrada, clip=name, tag=tag)


def frio(S):
    w = S.w
    S.add("foto", w("El tráiler más visto"), "corte", video="b-cabina-final", kb="in", sombra="l",
          kick="RÉCORD DE LUCASFILM", l1="EL TRÁILER", l2="MÁS VISTO", t1=w("El tráiler más visto"), t2=w("más visto"))
    S.add("foto", w("no es de Luke"), "corte", img="luke-skywalker", kb="in", pos="50% 30%", kick="NO ES DE LUKE")
    S.add("foto", w("Ni de Rey"), "corte", img="rey-skywalker", kb="r", pos="60% 30%", kick="NI DE REY")
    S.add("foto", w("Ni de Darth Vader"), "corte", img="darth-vader", kb="l", pos="40% 30%", kick="NI DE DARTH VADER")
    S.add("foto", w("Es de Ryan Gosling"), "zoom", video="b-kade-cabina", kb="in", sombra="l",
          kick="ES DE", l2="RYAN GOSLING", t2=w("Ryan Gosling"))
    S.add("dato", w("Ciento veintiséis millones"), "latigo", img="poster-starfighter", num="126", suf=" M",
          kick="VISTAS EN 24 HORAS", label="en un solo día", tn=w("Ciento veintiséis"), tl=w("un solo día"),
          sello="CONFIRMADO", tsello=w("un solo día"))
    S.add("foto", w("Y escondida"), "barrido", video="b-sable-gastado", kb="in", hud="PISTA · DETECTADA")
    S.add("foto", w("podría convertir"), "zoom", video="b-kade-mirada", kb="in", sombra="l",
          kick="¿Y SI ES…", l2="UN SKYWALKER?", t2=w("en un Skywalker"), sello="TEORÍA", tsello=w("en un Skywalker"))
    clip(S, "clip-mama-me-mando", "TRÁILER OFICIAL · DOBLADO")
    S.add("titulo", w("Hoy te explico"), "salto", kick="STAR WARS · STARFIGHTER", l1="¿QUIÉN ES", l2="KADE AUBERON?",
          t1=w("quién es ese piloto"), t2=w("quién es ese piloto") + 0.4)
    S.add("foto", w("las cinco pistas"), "barrido", video="b-simbolo-imperial", kb="in", sombra="l",
          kick="EN ESTE VIDEO", l2="5 PISTAS", t2=w("las cinco pistas"))
    S.add("foto", w("la teoría que tiene"), "corte", video="b-sable-gastado", kb="in", sombra="l",
          kick="Y", l2="1 TEORÍA", t2=w("la teoría que tiene"))
    S.add("foto", w("cuadro por cuadro"), "latigo", video="b-kade-rone-cantina", kb="r")
    S.add("leccion", w("Y al final te digo"), "zoom", kick="AL FINAL", texto="¿De verdad se sostiene?", tq=w("si de verdad"))


def record(S):
    w = S.w
    S.add("foto", w("Empecemos por el número"), "salto", video="b-nave-noche", kb="in", hud="DATO · OFICIAL")
    S.add("foto", w("Disney lo confirmó"), "corte", img="poster-starfighter", kb="in", pos="65% 30%",
          sello="CONFIRMADO", tsello=w("Disney lo confirmó") + 0.2)
    S.add("titulo", w("El tráiler de Starfighter salió"), "barrido", kick="TEASER OFICIAL", l1="30 DE NOVIEMBRE", l2="2026",
          t1=w("el treinta de noviembre"), t2=w("el treinta de noviembre") + 0.4)
    S.add("dato", w("en veinticuatro horas"), "zoom", num="126", suf=" M", kick="REPRODUCCIONES · 24 H",
          label="récord de Lucasfilm", tn=w("ciento veintiséis millones de reproducciones"), tl=w("reproducciones"))
    S.add("ranking", w("Para que te des una idea"), "latigo", kick="TRÁILERS MÁS VISTOS · 24 HORAS", unidad="M",
          items=[("The Last Jedi", 120, "120 M", w("Para que te des una idea") + 0.5, False),
                 ("Mandalorian & Grogu", 119, "119 M", w("The Mandalorian and Grogu"), False),
                 ("El despertar de la Fuerza", 112, "112 M", w("El despertar de la Fuerza"), False),
                 ("El ascenso de Skywalker", 112, "112 M", w("El ascenso de Skywalker"), False)])
    S.add("posters", w("O sea"), "barrido",
          items=[("poster-last-jedi", "120 M", w("O sea")), ("poster-mando-grogu", "119 M", w("O sea") + 0.3),
                 ("poster-force-awakens", "112 M", w("O sea") + 0.6), ("poster-rise-skywalker", "112 M", w("O sea") + 0.9),
                 ("poster-starfighter", "126 M", w("le ganó"))])
    S.add("foto", w("le ganó a los tráilers"), "zoom", video="b-kade-cabina-2", kb="in", sombra="l",
          kick="UN PERSONAJE NUEVO", l2="LE GANÓ A TODOS", t2=w("le ganó"))
    S.add("dato", w("Y no solo fueron vistas"), "latigo", num="167", suf=" MIL",
          kick="MENCIONES EN REDES", label="menciones en redes", tn=w("ciento sesenta y siete mil"), tl=w("menciones en redes"))
    S.add("foto", w("Star Wars fue la tendencia"), "barrido", video="b-celebration-publico", kb="r", sombra="b",
          kick="TENDENCIA EN X", l2="#1 · 6 HORAS", t2=w("número uno"))
    S.add("ranking", w("Para comparar"), "latigo", kick="MENCIONES EN REDES · MISMO PERIODO", img="hail-mary-gosling",
          items=[("Starfighter", 167, "167 MIL", w("Para comparar"), True),
                 ("Project Hail Mary", 46, "46 MIL", w("cuarenta y seis mil"), False)])


def que_es(S):
    w = S.w
    S.add("poster", w("Ahora, qué es exactamente"), "salto", img="poster-starfighter", kick="LA PELÍCULA",
          l2="STARFIGHTER", sub="Star Wars · 2027")
    S.add("foto", w("Starfighter la dirige"), "barrido", video="b-levy", kb="l", sombra="l", pos="60% 30%",
          kick="DIRECTOR", l2="SHAWN LEVY", t2=w("Shawn Levy"), sub="Deadpool y Wolverine", ts=w("el director de Deadpool"))
    S.add("foto", w("la escribió Jonathan Tropper"), "corte", img="levy-gosling", kb="in", pos="50% 30%",
          kick="GUION · JONATHAN TROPPER")
    S.add("dato", w("Se estrena solo en cines"), "zoom", num="28", kick="SOLO EN CINES · 2027", label="de mayo de 2027",
          tn=w("el veintiocho de mayo"), tl=w("de dos mil veintisiete"), sello="CONFIRMADO", tsello=w("en Latinoamérica"))
    S.add("titulo", w("en Latinoamérica un día antes"), "barrido", kick="LATINOAMÉRICA", l1="27 DE MAYO", l2="50 AÑOS",
          t1=w("en Latinoamérica"), t2=w("cumple cincuenta años"), sub="El aniversario de Star Wars", ts=w("cumple cincuenta años") + 0.4)
    S.add("linea", w("Y aquí está lo importante"), "salto", kick="LÍNEA TEMPORAL",
          marcas=[("EL ASCENSO DE SKYWALKER", "35 DBY", w("Y aquí está lo importante") + 0.4, False),
                  ("STARFIGHTER", "~40 DBY", w("unos cinco años"), True)],
          sub="La película más adelante en la saga", ts=w("más lejos ha llegado"))
    S.add("foto", w("Palpatine está muerto"), "corte", video="b-batalla-fuego", kb="in", kick="PALPATINE · MUERTO")
    S.add("foto", w("La Primera Orden cayó"), "corte", video="b-explosion-nave", kb="in", kick="LA PRIMERA ORDEN · CAYÓ")
    S.add("foto", w("Luke, Leia y Han"), "corte", img="luke-skywalker", kb="out", bn=True, kick="LUKE · LEIA · HAN")
    S.add("foto", w("Y Levy lo planteó"), "latigo", video="b-gosling-hablando", kb="in")
    S.add("cita", w("a dónde vas"), "zoom", img="poster-starfighter", texto="¿A dónde vas después del supuesto final?",
          autor="SHAWN LEVY · VANITY FAIR", tq=w("a dónde vas"), ta=w("supuesto final"))
    S.add("foto", w("Qué conflictos hay"), "barrido", video="b-villanos", kb="in", kick="SIN BUENOS NI MALOS")
    S.add("foto", w("ya no está tan claro"), "corte", video="b-villana", kb="in", sombra="l",
          l1="¿QUIÉN ES", l2="EL BUENO?", t1=w("quién es el bueno"), t2=w("quién es el malo"))


def kade(S):
    w = S.w
    S.add("ficha", w("En esa galaxia"), "salto", video="b-kade-cabina", kick="PERSONAJE · STARFIGHTER", nombre="KADE",
          apellido="AUBERON", tn=w("Kade Auberon"),
          datos=[("ACTOR", "R. GOSLING", w("el personaje de Gosling")), ("OFICIO", "PIRATA", w("autoproclamado Pirata"))])
    S.add("foto", w("La ficha oficial"), "barrido", video="b-kade-capucha", kb="in", hud="FICHA OFICIAL · LUCASFILM")
    S.add("foto", w("autoproclamado Pirata"), "corte", video="b-kade-cabina-noche", kb="in", sombra="l",
          l1="PIRATA DE LAS", l2="ROCAS DE KANEEN", t1=w("autoproclamado Pirata"),
          t2=w("Rocas de Kaneen"), sello="CONFIRMADO", tsello=w("Rocas de Kaneen") + 0.5)
    S.add("foto", w("un ladrón de combustible"), "corte", video="b-valle", kb="r", kick="LADRÓN DE COMBUSTIBLE")
    S.add("foto", w("perfora asteroides"), "corte", video="b-planeta", kb="in", kick="PERFORA ASTEROIDES")
    S.add("foto", w("un paso adelante de la ley"), "latigo", video="b-cantina", kb="in")
    S.add("foto", w("Un día se le acerca"), "barrido", video="b-rone", kb="in", sombra="l", pos="40% 30%",
          kick="FLYNN GRAY", l2="RONE", t2=w("Rone"))
    S.add("cita", w("Kade Auberon? Mi mamá"), "corte", img="poster-starfighter", texto="¿Kade Auberon? Mi mamá me pidió que te buscara.",
          autor="RONE", tq=w("Mi mamá me pidió"), ta=w("que te buscara"))
    S.add("foto", w("Y Kade le contesta"), "latigo", video="b-kade-rone-cantina", kb="r", sombra="b",
          l1="SIETE PALABRAS QUE", l2="NADIE QUIERE OÍR", t1=w("siete palabras"), t2=w("ningún hombre"))
    S.add("foto", w("La mamá de Rone"), "barrido", video="b-amy-adams", kb="in", sombra="l",
          kick="LA MAMÁ DE RONE", l2="AMY ADAMS", t2=w("Amy Adams"))
    S.add("foto", w("según la sinopsis oficial"), "corte", video="b-amy-arma", kb="in", hud="SINOPSIS · OFICIAL")
    S.add("foto", w("ese encuentro obliga"), "corte", video="b-rone-abrazo", kb="in")
    S.add("foto", w("pasado misterioso y lo pone"), "zoom", video="b-kade-mirada", kb="in", sombra="l",
          l1="PASADO MISTERIOSO", l2="DESTINO", t1=w("pasado misterioso"), t2=w("con su destino"),
          sello="CONFIRMADO", tsello=w("con su destino") + 0.4)
    S.add("foto", w("Pero hay un detalle"), "latigo", video="b-propulsor", kb="in", hud="ANOMALÍA · DETECTADA")
    S.add("foto", w("Un simple ladrón"), "corte", video="b-kade-cabina-2", kb="in")
    S.add("foto", w("pilotea la nave más rápida"), "zoom", video="b-cabina-roja", kb="in", sombra="b",
          kick="NAVE IMPERIAL", l2="LA MÁS RÁPIDA", t2=w("la nave más rápida"))
    S.add("leccion", w("Cómo la consiguió"), "barrido", kick="PREGUNTA ABIERTA", texto="¿Cómo consiguió esa nave?",
          tq=w("Cómo la consiguió"))
    S.add("foto", w("un cómic de hace veinte años"), "zoom", img="legacy-1-portada", kb="in", pos="50% 20%",
          kick="2006 · UN CÓMIC")


def pistas(S):
    w = S.w
    S.add("titulo", w("Vamos con las pistas"), "salto", kick="ANÁLISIS DEL TRÁILER", l1="LAS 5", l2="PISTAS",
          t1=w("Son cinco"), t2=w("Son cinco") + 0.3, sub="Y qué tan confirmada está cada una", ts=w("qué tan confirmada"))
    # 1 · el sable
    S.add("foto", w("Pista uno"), "barrido", video="b-sable-gastado", kb="in", sombra="l",
          kick="PISTA 1 / 5", l2="EL SABLE", t2=w("el sable de luz escondido"), sello="CONFIRMADO", tsello=w("sable gastado"))
    S.add("foto", w("En la nave de Kade"), "corte", video="b-kade-nave-interior", kb="in", hud="PISTA 1 / 5 · NAVE DE KADE")
    S.add("foto", w("tirado sobre un asiento"), "corte", video="b-sable-gastado", kb="out", hud="PISTA 1 / 5 · SABLE GASTADO")
    S.add("foto", w("No es del villano"), "latigo", video="b-villana", kb="in", kick="NO ES DEL VILLANO")
    S.add("foto", w("es un sable normal"), "corte", img="luke-skywalker", kb="in", pos="50% 30%", kick="UN SABLE DE JEDI")
    S.add("foto", w("Es suyo"), "corte", video="b-kade-mirada", kb="in", kick="¿ES SUYO?")
    S.add("foto", w("Lo robó"), "corte", video="b-pasillo", kb="r", kick="¿LO ROBÓ?")
    S.add("foto", w("Era de alguien que murió"), "corte", video="b-kade-capucha", kb="in", kick="¿DE ALGUIEN QUE MURIÓ?")
    S.add("foto", w("El tráiler no lo dice"), "latigo", video="b-kade-rone-nave", kb="in")
    S.add("leccion", w("Pero un pirata"), "zoom", kick="PISTA 1 / 5", texto="Un pirata con sable de luz no es un pirata cualquiera.",
          tq=w("un pirata que guarda"))
    # 2 · la nave
    S.add("foto", w("Pista dos"), "barrido", video="b-cabina-roja", kb="in", sombra="l",
          kick="PISTA 2 / 5", l2="LA NAVE", t2=w("la nave"))
    S.add("foto", w("En el material"), "corte", video="b-nave-verde", kb="in", hud="D23 · MATERIAL EXCLUSIVO",
          sello="CONFIRMADO", tsello=w("convención D23"))
    S.add("ficha", w("Kade dice que es"), "latigo", video="b-propulsor", kick="PISTA 2 / 5 · D23", nombre="G-17",
          apellido="REAPER", tn=w("Reaper imperial"),
          datos=[("ORIGEN", "IMPERIO", w("Reaper imperial")), ("ESTADO", "DE BAJA", w("dado de baja")),
                 ("VELOCIDAD", "LA MÁXIMA", w("dado de baja") + 0.6)], hud="NAVE · CLASIFICADA")
    S.add("foto", w("la nave más rápida jamás"), "zoom", video="b-bosque-persecucion", kb="in", sombra="b",
          l2="LA MÁS RÁPIDA", t2=w("la nave más rápida jamás"))
    S.add("foto", w("Rone dice que nunca"), "corte", video="b-rone-hangar", kb="in", hud="PISTA 2 / 5 · NAVE SECRETA")
    S.add("foto", w("hay una razón para eso"), "zoom", video="b-kade-rone-nave", kb="in", sombra="b",
          l2="HAY UNA RAZÓN", t2=w("hay una razón"))
    S.add("foto", w("el símbolo del Imperio"), "zoom", video="b-simbolo-imperial", kb="in", hud="PISTA 2 / 5 · SÍMBOLO IMPERIAL")
    clip(S, "clip-persecucion", "PERSECUCIÓN · TRÁILER OFICIAL")
    # 3 · el sable rojo
    S.add("foto", w("Pista tres"), "barrido", video="b-villana", kb="in", sombra="l",
          kick="PISTA 3 / 5", l2="EL SABLE ROJO", t2=w("el sable rojo"))
    S.add("foto", w("una figura con túnica negra"), "corte", video="b-explosion-pelea", kb="in", hud="PISTA 3 / 5 · FIGURA DE NEGRO")
    S.add("foto", w("enciende un sable rojo"), "corte", video="b-sable-rojo", kb="in",
          sello="CONFIRMADO", tsello=w("enciende un sable rojo") + 0.3)
    S.add("foto", w("y Rone la mira aterrado"), "corte", video="b-rone-abrazo", kb="in", hud="PISTA 3 / 5 · TESTIGO")
    S.add("foto", w("Los fans apuntan"), "latigo", img="mia-goth", kb="in", pos="50% 25%", sombra="l",
          kick="¿LA DEL SABLE ROJO?", l2="MIA GOTH", t2=w("Mia Goth"), sello="TEORÍA", tsello=w("Eso todavía es teoría"))
    clip(S, "clip-sable-rojo", "SABLE ROJO · TRÁILER OFICIAL")
    # 4 · la familia
    S.add("foto", w("Pista cuatro"), "barrido", video="b-kade-rone-cantina", kb="in", sombra="l",
          kick="PISTA 4 / 5", l2="LA FAMILIA", t2=w("la familia"), sello="FILTRACIÓN", tsello=w("convocatorias de casting"))
    S.add("foto", w("Rone no es un niño cualquiera"), "corte", video="b-rone", kb="in", sombra="l",
          kick="SEGÚN EL CASTING", l2="SOBRINO DE KADE", t2=w("el sobrino de Kade"))
    S.add("foto", w("Eso convertiría a Amy Adams"), "latigo", video="b-amy-adams", kb="in", sombra="l",
          kick="¿AMY ADAMS?", l2="SU HERMANA", t2=w("en su hermana"))
    S.add("foto", w("Y la filtración dice algo más"), "barrido", video="b-kade-rone-nave", kb="in", kick="FILTRACIÓN")
    S.add("foto", w("que es sensible"), "corte", video="b-rone", kb="in", sombra="b",
          l1="SENSIBLE", l2="A LA FUERZA", t1=w("sensible a la Fuerza"), t2=w("sensible a la Fuerza") + 0.3)
    S.add("foto", w("con la nueva Orden Jedi"), "corte", video="b-hiperespacio", kb="in", kick="LA NUEVA ORDEN JEDI")
    S.add("foto", w("Ojo: esto es filtración"), "corte", video="b-valle", kb="in",
          sello="FILTRACIÓN", tsello=w("Ojo: esto es filtración"), fsello=56)
    # 5 · la sinopsis
    S.add("foto", w("Pista cinco"), "barrido", video="b-kade-mirada", kb="in", sombra="l",
          kick="PISTA 5 / 5", l2="LA SINOPSIS", t2=w("la sinopsis"), sello="CONFIRMADO", tsello=w("Lucasfilm escogió"))
    S.add("titulo", w("Lucasfilm escogió las palabras"), "zoom", kick="SINOPSIS OFICIAL", l1="PASADO MISTERIOSO", l2="DESTINO",
          t1=w("las palabras pasado misterioso"), t2=w("misterioso y destino"))
    S.add("foto", w("En Star Wars, cuando alguien"), "latigo", img="luke-skywalker", kb="in", pos="50% 30%")
    S.add("foto", w("casi siempre hay un apellido"), "zoom", video="b-cabina-final", kb="in", sombra="l",
          kick="CASI SIEMPRE HAY", l2="UN APELLIDO", t2=w("un apellido detrás"))


def debate(S):
    w = S.w
    S.add("leccion", w("Y antes de entrar"), "salto", kick="TE PREGUNTO", fs=80,
          texto="¿Kade Skywalker… o un héroe que no tenga nada que ver con esa familia?", tq=w("tú quieres que Kade"))
    S.add("comentarios", w("Déjamelo en los comentarios"), "barrido", img="poster-starfighter",
          items=[("“Que sea Skywalker”", "+", w("Déjamelo"), 140, 160),
                 ("“Basta de Skywalkers”", "-", w("esto divide mucho"), 1060, 640)],
          centro="EN COMENTARIOS", tc=w("en los comentarios"), fsc=100)


def cade(S):
    w = S.w
    S.add("titulo", w("Ahora sí, la teoría"), "salto", kick="LA TEORÍA", l1="EL OTRO", l2="CADE",
          t1=w("la teoría"), t2=w("Cade Skywalker"), sello="TEORÍA", tsello=w("la teoría") + 0.3)
    S.add("poster", w("En dos mil seis salió"), "barrido", img="legacy-1-portada", kick="DARK HORSE · 2006",
          l2="LEGACY", sub="John Ostrander y Jan Duursema")
    S.add("ficha", w("Su protagonista se llama"), "zoom", img="cade-skywalker", pos="50% 20%", kick="CÓMIC · LEGACY · 2006",
          nombre="CADE", apellido="SKYWALKER", tn=w("se llama Cade Skywalker"),
          datos=[("ERA", "~130 DBY", w("más de un siglo")), ("SANGRE", "DE LUKE", w("descendiente de Luke"))],
          hud="ARCHIVO · LEYENDAS")
    S.add("titulo", w("Cade. Con ce."), "corte", l1="KADE", l2="CADE", t1=w("Cade. Con ce.") - 0.4, t2=w("Con ce"), fs2=220)
    S.add("linea", w("Cade es descendiente de Luke"), "salto", kick="LÍNEA TEMPORAL",
          marcas=[("UNA NUEVA ESPERANZA", "0 DBY", w("descendiente de Luke"), False),
                  ("STARFIGHTER", "~40 DBY", w("y vive más"), False),
                  ("CADE SKYWALKER", "~130 DBY", w("más de un siglo"), True)])
    S.add("foto", w("Lo criaron como Jedi"), "barrido", img="cade-skywalker-sable", kb="in", pos="50% 20%", sombra="l",
          kick="CRIADO COMO", l2="JEDI", t2=w("como Jedi"))
    S.add("foto", w("cuando vio morir a su padre"), "corte", img="cade-skywalker-sable", kb="out", bn=True, pos="50% 40%",
          kick="LA MUERTE DE SU PADRE")
    S.add("foto", w("Escondió su conexión"), "latigo", img="cade-skywalker", kb="in", pos="50% 20%", sombra="l",
          kick="CAZARRECOMPENSAS", l2="PIRATA", t2=w("y pirata"))
    S.add("foto", w("y hasta coqueteó"), "zoom", video="b-sable-rojo", kb="in", kick="EL LADO OSCURO")
    S.add("versus", w("Te suena"), "salto", kick="¿TE SUENA?",
          a=("cade-skywalker", "CADE", w("Te suena")), b=("poster-starfighter", "KADE", w("Un piloto pirata")),
          pos_a="50% 20%", pos_b="65% 30%",
          filas=[("OFICIO", "Pirata", "Pirata", w("Un piloto pirata")),
                 ("PASADO", "Jedi", "¿Jedi?", w("un pasado Jedi")),
                 ("SABLE", "Escondido", "Escondido", w("un sable guardado"))])
    S.add("foto", w("Ahí está la respuesta"), "barrido", video="b-cabina-roja", kb="in", hud="RESPUESTA · LA NAVE")
    S.add("foto", w("si Kade tuvo otra vida"), "corte", video="b-kade-mirada", kb="in", kick="¿OTRA VIDA?")
    S.add("foto", w("una nave imperial secreta"), "corte", video="b-simbolo-imperial", kb="in", hud="NAVE IMPERIAL · SECRETA")
    S.add("foto", w("deja de ser un misterio"), "zoom", video="b-kade-cabina", kb="in", sombra="l",
          l2="UNA PISTA", t2=w("se vuelve una pista"))
    S.add("foto", w("Ese cómic hoy es parte"), "latigo", img="legacy-1-portada", kb="out", bn=True, pos="50% 20%",
          kick="LEYENDAS · FUERA DEL CANON", sello="CONFIRMADO", tsello=w("desde dos mil catorce"))
    S.add("foto", w("Pero Disney ya ha rescatado"), "barrido", img="thrawn", kb="in", pos="55% 25%", sombra="l",
          kick="DE LEYENDAS AL CANON", l2="THRAWN", t2=w("Gran Almirante Thrawn"))
    S.add("foto", w("el apellido Auberon"), "zoom", video="b-kade-cabina", kb="in", sombra="l",
          l1="AUBERON =", l2="OBERÓN", t1=w("el apellido Auberon"), t2=w("viene de Oberón"),
          sello="TEORÍA", tsello=w("el rey de las hadas"))
    S.add("leccion", w("Un alias que suena"), "corte", kick="TEORÍA DE FANS", texto="Un alias que suena a realeza.",
          tq=w("Un alias"))


def sostiene(S):
    w = S.w
    S.add("titulo", w("Entonces, ¿se sostiene?"), "salto", kick="VEREDICTO", l1="¿SE", l2="SOSTIENE?",
          t1=w("se sostiene"), t2=w("se sostiene") + 0.3)
    S.add("procon", w("A favor"), "barrido", img="cade-skywalker", pos="40% 20%", fs=48, bloques=[
        ("A FAVOR", "oro", [("El nombre: casi idéntico", w("el nombre es casi")), ("El sable escondido", w("el sable escondido")),
                            ("Pasado misterioso y destino", w("el pasado misterioso")),
                            ("Un niño sensible a la Fuerza", w("una familia con un niño"))])])
    S.add("titulo", w("En contra"), "latigo", kick="EN CONTRA", l2="EL CANON", t2=w("en el canon"))
    S.add("foto", w("Luke nunca tuvo hijos"), "corte", img="luke-skywalker", kb="in", pos="50% 25%", sombra="l",
          kick="EN CONTRA · 1", l2="SIN HIJOS", t2=w("nunca tuvo hijos"), sello="CONFIRMADO", tsello=w("nunca tuvo hijos") + 0.3)
    S.add("foto", w("Ben Solo murió"), "corte", img="ben-solo", kb="in", pos="50% 25%", sombra="l",
          kick="EN CONTRA · 2", l2="MURIÓ EN EXEGOL", t2=w("murió en Exegol"))
    S.add("foto", w("Y Rey no es Skywalker"), "corte", img="rey-skywalker", kb="in", pos="50% 25%", sombra="l",
          kick="EN CONTRA · 3", l1="SKYWALKER", l2="ADOPTADO", t1=w("Skywalker de sangre"), t2=w("solo adoptó el apellido"))
    S.add("dato", w("Además, el Cade"), "zoom", num="75", kick="EN CONTRA · 4", suf=" AÑOS", label="después de Starfighter",
          tn=w("setenta y cinco años"), tl=w("después de la época"))
    S.add("foto", w("Mi lectura"), "salto", video="b-cabina-final", kb="in", sombra="l",
          kick="NUESTRA LECTURA", sello="LECTURA", tsello=w("Mi lectura") + 0.3)
    S.add("foto", w("probablemente no es"), "corte", img="cade-skywalker", kb="in", pos="45% 20%", sombra="l",
          l1="PROBABLEMENTE", l2="NO ES CADE", t1=w("probablemente no es"), t2=w("tal cual"))
    S.add("foto", w("Pero que Lucasfilm"), "corte", video="b-kade-capucha", kb="in", hud="UN NOMBRE…")
    S.add("foto", w("con un sable escondido"), "corte", video="b-sable-gastado", kb="in", hud="…Y UN SABLE")
    S.add("foto", w("no parece casualidad"), "zoom", video="b-kade-mirada", kb="in", sombra="b",
          l2="NO ES CASUALIDAD", t2=w("no parece casualidad"))
    S.add("leccion", w("Están jugando con la idea"), "barrido", kick="NUESTRA LECTURA",
          texto="Están jugando con la idea a propósito.", tq=w("Están jugando"))


def han(S):
    w = S.w
    S.add("foto", w("Y hay otra comparación"), "salto", img="han-solo-ford", kb="in", pos="45% 30%", sombra="l",
          kick="LA OTRA COMPARACIÓN", l2="HAN SOLO", t2=w("Han Solo"))
    S.add("foto", w("Un piloto cínico"), "corte", img="halcon-milenario", kb="r", kick="UN PILOTO CÍNICO")
    S.add("foto", w("que termina protegiendo"), "latigo", video="b-kade-rone-nave", kb="in", kick="PROTEGE A ALGUIEN")
    S.add("foto", w("El propio Shawn Levy"), "barrido", video="b-levy", kb="in", pos="60% 30%", sombra="l",
          kick="SHAWN LEVY", l1="COMO", l2="HARRISON FORD", t1=w("lo comparó con"), t2=w("Harrison Ford"),
          sello="CONFIRMADO", tsello=w("Harrison Ford") + 0.5)
    S.add("cita", w("puede romperte el corazón"), "corte", img="han-solo-ford", pos="45% 30%",
          texto="Puede romperte el corazón, ser un héroe de aventura y además ser gracioso.",
          autor="SHAWN LEVY, SOBRE GOSLING", tq=w("puede romperte"), ta=w("en la historia del cine"), fs=80)
    S.add("foto", w("Y Gosling dijo"), "latigo", video="b-gosling-gorra", kb="in", hud="NEVER TELL ME THE ODDS")
    S.add("cita", w("se habían robado las llaves"), "zoom", img="poster-starfighter",
          texto="Robamos las llaves del Starfighter y nos fuimos a dar una vuelta.", autor="RYAN GOSLING",
          tq=w("robado las llaves"), ta=w("a dar una vuelta"), fs=80)
    S.add("versus", w("La diferencia es"), "barrido", kick="LA DIFERENCIA",
          a=("han-solo-ford", "HAN", w("La diferencia es") + 0.2), b=("poster-starfighter", "KADE", w("La diferencia es") + 0.6),
          pos_a="45% 30%", pos_b="65% 30%",
          filas=[("ESCONDE", "Nada", "Un sable de luz", w("un sable de luz"))], ganador="b", ganador_t=w("un sable de luz") + 0.6)


def cierre(S):
    w = S.w
    S.add("foto", w("Ciento veintiséis millones de personas"), "salto", video="b-celebration-publico", kb="in", sombra="b",
          kick="126 MILLONES", l1="VIERON", l2="EL TRÁILER", t1=w("vieron el tráiler"), t2=w("en un día"))
    S.add("foto", w("Y ninguna sabe todavía"), "zoom", video="b-sable-gastado", kb="in", hud="PROPIETARIO · DESCONOCIDO")
    S.add("foto", w("Tal vez el mayor misterio"), "corte", video="b-kade-mirada", kb="in", sombra="b",
          kick="EL MAYOR MISTERIO")
    S.add("titulo", w("no es quién es"), "zoom", kick="STARFIGHTER", l1="NO QUIÉN ES", l2="SINO QUIÉN FUE",
          t1=w("no es quién es"), t2=w("sino quién fue"))
