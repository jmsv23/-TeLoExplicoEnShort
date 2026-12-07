"""Dirección visual del largo (estilo «ranking»). Una función por sección del guion (mismo id, con _ en lugar de -).

S.w("frase") → tiempo absoluto de la frase. S.add(tipo, t, entrada, **params). Planos: ./tl planos ranking.
Recortes: «<id>-recorte». El orden del ranking es LECTURA.
"""

# Nº, id del recorte, nombre en pantalla, palabra subrayada, tier, barras (fuerza, poder, combate)
RANK = [
    (36, "peggy", "PEGGY CARTER", "CARTER", "D", (2, 0, 6)),
    (35, "mobius", "MOBIUS", "MOBIUS", "D", (1, 0, 2)),
    (34, "kate", "KATE BISHOP", "BISHOP", "D", (2, 0, 7)),
    (33, "yelena", "YELENA BELOVA", "YELENA", "D", (3, 0, 8)),
    (32, "torres", "JOAQUÍN TORRES", "TORRES", "C", (3, 2, 5)),
    (31, "red-guardian", "RED GUARDIAN", "GUARDIAN", "C", (6, 2, 5)),
    (30, "us-agent", "US AGENT", "AGENT", "C", (6, 2, 6)),
    (29, "mystique", "MYSTIQUE", "MYSTIQUE", "C", (3, 4, 7)),
    (28, "ghost", "GHOST", "GHOST", "C", (3, 5, 6)),
    (27, "bucky", "BUCKY BARNES", "BUCKY", "C", (6, 3, 8)),
    (26, "sam", "SAM WILSON", "SAM", "C", (5, 4, 8)),
    (25, "mbaku", "M'BAKU", "M'BAKU", "C", (6, 3, 8)),
    (24, "bestia", "BESTIA", "BESTIA", "C", (7, 3, 6)),
    (23, "nightcrawler", "NIGHTCRAWLER", "NIGHT", "C", (3, 5, 7)),
    (22, "attuma", "ATTUMA", "ATTUMA", "C", (7, 4, 6)),
    (21, "namora", "NAMORA", "NAMORA", "C", (7, 5, 6)),
    (20, "cassie", "CASSIE LANG", "CASSIE", "C", (6, 5, 4)),
    (19, "ant-man", "ANT-MAN", "ANT", "C", (7, 6, 5)),
    (18, "reed", "REED RICHARDS", "REED", "B", (3, 6, 4)),
    (17, "steve", "STEVE ROGERS", "STEVE", "B", (6, 6, 10)),
    (16, "shuri", "SHURI", "SHURI", "B", (5, 5, 8)),
    (15, "gambito", "GÁMBITO", "GÁMBITO", "B", (3, 7, 7)),
    (14, "antorcha", "LA ANTORCHA", "ANTORCHA", "B", (2, 8, 4)),
    (13, "la-cosa", "LA COSA", "COSA", "B", (9, 4, 6)),
    (12, "wong", "WONG", "WONG", "B", (2, 7, 5)),
    (11, "ciclope", "CÍCLOPE", "CÍCLOPE", "B", (2, 8, 7)),
    (10, "shang-chi", "SHANG-CHI", "SHANG", "A", (5, 7, 10)),
    (9, "namor", "NAMOR", "NAMOR", "A", (9, 7, 8)),
    (8, "sue", "SUE STORM", "SUE", "A", (3, 9, 5)),
    (7, "magneto", "MAGNETO", "MAGNETO", "A", (3, 9, 6)),
    (6, "xavier", "CHARLES XAVIER", "XAVIER", "A", (1, 9, 2)),
    (5, "strange", "DOCTOR STRANGE", "STRANGE", "A", (2, 9, 6)),
    (4, "thor", "THOR", "THOR", "S", (10, 10, 9)),
    (3, "sentry", "SENTRY", "SENTRY", "S", (10, 10, 6)),
    (2, "loki", "LOKI", "LOKI", "S", (4, 10, 7)),
    (1, "doom", "DOCTOR DOOM", "DOOM", "S", (7, 10, 9)),
]
POR_ID = {r[1]: r for r in RANK}
ORDEN_TIER = "DCBAS"


def rec(i):
    return f"{i}-recorte"


def ya_antes(tier):
    """Chips de los tiers ya cerrados (los de abajo)."""
    k = ORDEN_TIER.index(tier)
    return [(rec(r[1]), r[4]) for r in RANK if ORDEN_TIER.index(r[4]) < k]


def tablero_tier(S, t, tier, entrada="fundido", paso=0.28):
    nuevos = [r for r in RANK if r[4] == tier]
    S.add("tablero", t, entrada, ya=ya_antes(tier), foco=tier,
          items=[(rec(r[1]), tier, t + 0.6 + j * paso) for j, r in enumerate(nuevos)])


def ficha(S, i, t, alias, dato, entrada="desliza", sello=None, tsello=None, extra=(), tdato=None, pos=None):
    n, rid, nombre, u, tier, (fu, po, co) = POR_ID[i]
    barras = [("FUERZA", fu, t + 1.1), ("PODER", po, t + 1.4), ("COMBATE", co, t + 1.7)]
    barras += [(e, v, t + 2.0 + k * 0.3) for k, (e, v) in enumerate(extra)]
    p = dict(img=rec(rid), nombre=nombre, u=u, alias=alias, tier=tier, ttier=t + 0.8, barras=barras,
             dato=dato, tdato=tdato or (t + 2.3), etq=(f"{n:02d}", nombre))
    if sello:
        p.update(sello=sello, tsello=tsello or (t + 2.8))
    if pos:
        p["pos"] = pos
    S.add("ficha", t, entrada, **p)


def etq(i):
    n, _, nombre, *_ = POR_ID[i]
    return (f"{n:02d}", nombre)


def clip(S, name, i=None):
    b = S.clip_beat(name)
    p = dict(clip=name)
    if i:
        p["etq"] = etq(i)
    S.add("clip", b["start"] - 0.3, "corte", **p)


# ------------------------------------------------------------------ secciones
def hook(S):
    w = S.w
    S.add("hazana", w("Doctor Doom le acaba"), "corte", img="doom-detiene-stormbreaker", lado="izq",
          kick="EL PRIMER CLIP OFICIAL", titulo="DOOM VS. THOR", u="THOR", tt=w("su propio rayo"))
    S.add("titulo", w("Y en este ranking"), "latigo", l1="THOR", l2="FUERA DEL TOP 3", u="TOP 3", col="S",
          t1=w("Y en este ranking") + 0.15, t2=w("Thor ni siquiera"), recs=[(rec("thor"), w("Y en este ranking") + 0.2)])
    clip(S, "doom-thor-gma")
    S.add("hazana", w("Es el primer clip oficial"), "crece", img="doom-mascara", lado="der",
          kick="AVENGERS: DOOMSDAY", titulo="CAMBIA TODO", u="TODO", tt=w("y cambia todo"), sello="CONFIRMADO", tsello=w("cambia todo") + 0.4)
    S.add("titulo", w("Así que hoy van"), "desliza", kick="RANKING DE PODER", l1="LOS 36 PERSONAJES", t1=w("treinta y seis personajes"),
          l2="DEL MÁS DÉBIL AL MÁS PODEROSO", u="PODEROSO", col="S", fs2=118, t2=w("del más débil"),
          recs=[(rec(x), w("del más débil") + 0.2 + j * 0.15) for j, x in enumerate(["peggy", "kate", "bucky", "steve", "magneto", "thor"])])
    S.add("titulo", w("Y al final te digo"), "latigo", l1="¿QUIÉN ESTÁ", l2="ARRIBA DE THOR?", u="THOR", col="S",
          t1=w("Y al final") + 0.2, t2=w("arriba de Thor"), recs=[(rec("thor"), w("Y al final") + 0.3)])


def reglas(S):
    w = S.w
    S.add("reglas", w("Antes de empezar"), "fundido", items=[
        ("PANTALLA Y CÓMICS", "Te digo siempre de dónde viene cada hazaña.", w("Cuenta lo que hicieron")),
        ("SOLO CONFIRMADOS", "Wanda, Hulk y Wolverine… antes del final.", w("Solo entran")),
    ])
    S.add("tablero", w("Los tiers van así"), "desliza", ya=[])
    for k, frase in [("D", "en el D"), ("C", "en el C"), ("B", "en el B"), ("A", "en el A"), ("S", "en el S")]:
        S.add("tablero", w(frase), "corte", ya=[], foco=k)
    S.add("titulo", w("Y el orden es mi lectura"), "crece", l1="EL ORDEN ES", l2="MI LECTURA", u="LECTURA", col="D",
          t1=w("el orden es"), t2=w("mi lectura"), sub="Hazañas contra hazañas. Si no estás de acuerdo, a los comentarios.",
          ts=w("hazañas contra"), sello="LECTURA", tsello=w("mi lectura") + 0.5)
    S.add("tablero", w("Empezamos desde abajo"), "latigo", ya=[], foco="D")


def tier_d(S):
    w = S.w
    S.add("titulo", w("Tier D"), "crece", kick="TIER D", l2="SIN PODERES", u="PODERES", col="D", t2=w("los que no tienen"),
          sub="Que estén aquí abajo no quiere decir que no sirvan.", ts=w("que estén aquí"))
    t = w("treinta y seis Peggy")
    ficha(S, "peggy", t, "LA ESPOSA DE STEVE", "Ningún poder… pero si Steve está en esta guerra, ella también.", tdato=w("Ningún poder"))
    S.add("hazana", w("es la esposa de Steve"), "fundido", img="steve-peggy-baile", lado="der", kick="DESDE ENDGAME",
          titulo="LA SEÑORA ROGERS", u="ROGERS", etq=etq("peggy"))
    t = w("treinta y cinco Mobius")
    ficha(S, "mobius", t, "ANALISTA DE LA TVA", "Su arma: la burocracia del multiverso. Y una moto acuática.",
          sello="CONFIRMADO", tsello=w("acaba de confirmar"), tdato=w("Su arma"))
    t = w("treinta y cuatro Kate")
    ficha(S, "kate", t, "OJO DE HALCÓN", "Arquera, campeona de esgrima, cero poderes.", tdato=w("Arquera"))
    S.add("hazana", w("le atina a todo"), "latigo", img="kate-trailer", lado="izq", kick="TRÁILER FINAL",
          titulo="LE ATINA A TODO", u="TODO", etq=etq("kate"))
    t = w("treinta y tres Yelena")
    ficha(S, "yelena", t, "CUARTO ROJO", "En los cómics superó las marcas de Natasha. Hoy dirige a los Nuevos Vengadores.",
          sello="EN LOS CÓMICS", tsello=w("En los cómics superó"), tdato=w("Entrenada"))
    tablero_tier(S, w("Cuatro en el tier D"), "D")


def tier_c(S):
    w = S.w
    S.add("titulo", w("Tier C"), "crece", kick="TIER C", l2="HUMANOS MEJORADOS", u="MEJORADOS", col="C", t2=w("humanos mejorados"),
          sub="…y poderes de calle. Aquí vamos rápido.", ts=w("poderes de calle"))
    ficha(S, "torres", w("treinta y dos Joaquín"), "EL NUEVO FALCON", "En los cómics: mitad halcón, alas propias y factor de curación.",
          sello="EN LOS CÓMICS", tsello=w("En los cómics se convierte"), tdato=w("En la serie usa"))
    ficha(S, "red-guardian", w("treinta y uno Red"), "SÚPER SOLDADO SOVIÉTICO", "Sus mejores años ya pasaron… y él te lo va a negar.",
          tdato=w("Sus mejores años"))
    ficha(S, "us-agent", w("treinta US Agent"), "JOHN WALKER", "Dobla tubos de metal con las manos. Fuerza tiene. Juicio, no tanto.",
          tdato=w("se inyectó"))
    ficha(S, "mystique", w("veintinueve Mystique"), "CAMBIAFORMAS", "Copia cara, voz, huellas y retina. No te gana a golpes: te gana siendo tú.",
          sello="EN LOS CÓMICS", tsello=w("En los cómics copia"), tdato=w("copia la cara"))
    S.add("hazana", w("Te gana siendo tú"), "latigo", img="mystique-trailer", lado="der", kick="TRÁILER FINAL",
          titulo="TE GANA SIENDO TÚ", u="TÚ", etq=etq("mystique"))
    ficha(S, "ghost", w("veintiocho Ghost"), "EN FASE", "Atraviesa paredes, puertas y personas.", tdato=w("Entra en fase"))
    ficha(S, "bucky", w("veintisiete Bucky"), "EL SOLDADO DEL INVIERNO", "Brazo de vibranio hecho en Wakanda.", tdato=w("Súper soldado con"))
    ficha(S, "sam", w("veintiséis Sam"), "EL CAPITÁN AMÉRICA ACTUAL", "Con su traje de vibranio aguantó contra Red Hulk.",
          tdato=w("Con su traje"))
    S.add("hazana", w("Sin el traje"), "latigo", img="sam-capitan", lado="izq", kick="SIN EL TRAJE",
          titulo="UN HUMANO MUY VALIENTE", u="VALIENTE", etq=etq("sam"))
    ficha(S, "mbaku", w("veinticinco M'Baku"), "LÍDER DE LOS JABARI", "En los cómics, un ritual le da fuerza sobrehumana.",
          sello="EN LOS CÓMICS", tsello=w("En los cómics un ritual"), tdato=w("El líder de los"))
    ficha(S, "bestia", w("veinticuatro Bestia"), "HANK MCCOY", "Levanta unas diez toneladas… y es de los científicos más brillantes.",
          sello="EN LOS CÓMICS", tsello=w("En los cómics levanta"), tdato=w("levanta unas diez"))
    ficha(S, "nightcrawler", w("veintitrés Nightcrawler"), "TELETRANSPORTE", "Unos 3 km… y una vez, más de 80. Nadie le gana a escapar.",
          sello="EN LOS CÓMICS", tsello=w("En los cómics una vez"), tdato=w("Se teletransporta"))
    ficha(S, "attuma", w("veintidós y veintiuno"), "TALOKAN", "Diez veces la fuerza normal de un atlante.", tdato=w("Attuma tiene diez"))
    ficha(S, "namora", w("Namora es igual"), "TALOKAN", "Igual de fuerte… y vuela con las alas de sus tobillos.",
          entrada="latigo", tdato=w("Namora es igual") + 0.6)
    ficha(S, "cassie", w("veinte y diecinueve"), "LA FAMILIA LANG", "Los mismos poderes que su papá. En los cómics es Stature.",
          sello="EN LOS CÓMICS", tsello=w("en los cómics es Stature"), tdato=w("Ella tiene los mismos"))
    ficha(S, "ant-man", w("Y Scott Ant-Man"), "SCOTT LANG", "Del Reino Cuántico a gigante. El que más puede sorprender a Doom.",
          entrada="latigo", tdato=w("se encoge hasta"))
    tablero_tier(S, w("Catorce en el tier C"), "C", paso=0.18)


def pregunta(S):
    w = S.w
    S.add("hazana", w("Antes de seguir"), "crece", img="steve-mjolnir-trailer", lado="izq", kick="TRÁILER FINAL",
          titulo="STEVE + MJOLNIR", u="MJOLNIR", tt=w("vuelve con el Mjolnir"))
    S.add("pregunta", w("En qué tier pondrías"), "latigo", img=rec("steve"), l2="STEVE CON EL MJOLNIR", fs2=120,
          tl=w("con el martillo"), sub="Déjalo en los comentarios.", ts=w("Déjalo en los comentarios"))


def tier_b(S):
    w = S.w
    S.add("titulo", w("Tier B"), "crece", kick="TIER B", l2="PODER REAL", u="REAL", col="B", t2=w("poder real"),
          sub="…o un equipo legendario.", ts=w("equipo legendario"))
    ficha(S, "reed", w("dieciocho Reed"), "MISTER FANTÁSTICO", "El hombre más inteligente de la Tierra.",
          extra=[("INTELECTO", 10)], sello="EN LOS CÓMICS", tsello=w("En los cómics es el hombre"), tdato=w("En los cómics es el hombre"))
    S.add("hazana", w("En Primeros pasos le arrancó"), "desliza", img="reed-franklin", lado="izq", kick="PRIMEROS PASOS",
          titulo="CONTRA GALACTUS", u="GALACTUS", sub="Le arrancó a su hijo Franklin de la mano.", ts=w("a su hijo"), etq=etq("reed"))
    S.add("hazana", w("Y en el clip nuevo es el único"), "latigo", img="doom-mascara", lado="der", kick="EL CLIP NUEVO",
          titulo="¿TÚ HICISTE ESTO?", u="ESTO", tt=w("y le pregunta"), etq=etq("reed"), sello="CONFIRMADO", tsello=w("le agarra el brazo"))
    ficha(S, "steve", w("diecisiete Steve"), "CON EL MJOLNIR", "Ahí está mi respuesta.", tdato=w("Ahí está mi respuesta"))
    clip(S, "steve-mjolnir", "steve")
    S.add("hazana", w("En Endgame levantó"), "fundido", img="steve-mjolnir-trailer", lado="izq", kick="Y LO VUELVE A CARGAR",
          titulo="DIGNO", u="DIGNO", etq=etq("steve"))
    S.add("titulo", w("hasta le pide el hacha"), "latigo", kick="METRAJE DE CCXP", l1="«TAL VEZ", l2="CUANDO SEAS MAYOR»", u="MAYOR",
          col="B", fs2=130, t1=w("Thor le contesta"), t2=w("cuando seas mayor"), sello="FILTRACIÓN", tsello=w("Según quienes vieron") + 0.6)
    S.add("tablero", w("Con el Mjolnir Steve sube"), "fundido", ya=ya_antes("B"), foco="B", items=[(rec("steve"), "B", w("sube de tier"))])
    ficha(S, "shuri", w("dieciséis Shuri"), "BLACK PANTHER", "Venció a Namor en un duelo… y le perdonó la vida.", tdato=w("Venció a Namor"))
    S.add("hazana", w("Y en un avance de julio"), "desliza", img="shuri-mbaku", lado="der", kick="AVANCE DE JULIO",
          titulo="WAKANDA", u="WAKANDA", sub="Junto a Namor, M'Baku y la Cosa.", ts=w("junto a Namor"), etq=etq("shuri"))
    ficha(S, "gambito", w("quince Gámbito"), "REMY LEBEAU", "Carga de energía lo que toca. Esa energía le protege la mente.",
          sello="FILTRACIÓN", tsello=w("destruye un Centinela"), tdato=w("Carga de energía"))
    S.add("hazana", w("destruye un Centinela"), "latigo", img="gambito-trailer", lado="izq", kick="METRAJE DE CCXP",
          titulo="DESTRUYE UN CENTINELA", u="CENTINELA", etq=etq("gambito"), sello="FILTRACIÓN", tsello=w("destruye un Centinela") + 0.4)
    ficha(S, "antorcha", w("catorce la Antorcha"), "JOHNNY STORM", "1,500 °C… y su llama nova es todavía más caliente.",
          sello="EN LOS CÓMICS", tsello=w("llama nova"), tdato=w("Sus llamas normales"))
    S.add("hazana", w("En Primeros pasos estuvo"), "fundido", img="johnny-ben", lado="der", kick="PRIMEROS PASOS",
          titulo="DISPUESTO A SACRIFICARSE", u="SACRIFICARSE", fst=80, etq=etq("antorcha"))
    ficha(S, "la-cosa", w("trece la Cosa"), "BEN GRIMM", "De 5 a unas 85 toneladas. Es la hora de las tortas.",
          sello="EN LOS CÓMICS", tsello=w("cinco toneladas"), tdato=w("Empezó levantando"))
    ficha(S, "wong", w("doce Wong"), "HECHICERO SUPREMO DEL MCU", "Desde que Strange desapareció en el chasquido.", tdato=w("desde que Strange"))
    S.add("hazana", w("Según la escena filtrada"), "latigo", img="wong-santuario", lado="izq", kick="ESCENA FILTRADA DE SPIDER-MAN",
          titulo="VE LLEGAR A DOOM", u="DOOM", etq=etq("wong"), sello="FILTRACIÓN", tsello=w("escena filtrada") + 0.5)
    ficha(S, "ciclope", w("once Cíclope"), "SCOTT SUMMERS", "Sus rayos derriban lo que le pongas enfrente.", tdato=w("Sus rayos"))
    S.add("hazana", w("En los cómics recibió parte"), "desliza", img="cyclops-sam", lado="der", kick="EN LOS CÓMICS: FÉNIX OSCURO",
          titulo="A TODA POTENCIA", u="POTENCIA", tt=w("a toda potencia"), etq=etq("ciclope"),
          sello="FILTRACIÓN", tsello=w("según los asistentes"))
    S.add("hazana", w("En el tráiler final ya chocó"), "latigo", img="rayo-ciclope", lado="izq", kick="TRÁILER FINAL",
          titulo="¡A MÍ, MIS X-MEN!", u="X-MEN", tt=w("luego grita"), etq=etq("ciclope"), sello="CONFIRMADO", tsello=w("ya chocó") + 0.5)
    tablero_tier(S, w("Ocho en el tier B"), "B")


def tier_a(S):
    w = S.w
    S.add("titulo", w("Tier A"), "crece", kick="TIER A", l2="CAMBIAN UNA BATALLA", u="BATALLA", col="A", fs2=140, t2=w("pueden cambiar"),
          sub="…ellos solos.", ts=w("ellos solos"))
    ficha(S, "shang-chi", w("diez Shang-Chi"), "LOS DIEZ ANILLOS", "Venció a su padre y al Morador en la Oscuridad.", tdato=w("Con los Diez Anillos"))
    S.add("hazana", w("Para muchos el mejor"), "desliza", img="shang-chi-anillos", lado="der", kick="COMIC BASICS",
          titulo="1 DE 6 QUE PELEAN CON DOOM", u="DOOM", fst=78, etq=etq("shang-chi"), sello="TEORÍA", tsello=w("Eso es teoría"))
    ficha(S, "namor", w("nueve Namor"), "REY DE TALOKAN", "En el cine inundó Wakanda.", tdato=w("En el cine inundó"))
    S.add("hazana", w("En los cómics en Avengers contra"), "desliza", img="comic-avx-namor-wakanda", pagina=True, lado="izq",
          kick="AVENGERS VS. X-MEN", titulo="NAMOR FÉNIX", u="FÉNIX", sub="Ahogó Wakanda y apartó a Thor de un golpe.",
          ts=w("ahogó Wakanda"), etq=etq("namor"), sello="EN LOS CÓMICS", tsello=w("recibió parte de la Fuerza"))
    ficha(S, "sue", w("ocho Sue"), "LA MUJER INVISIBLE", "La más poderosa de los Cuatro Fantásticos.", tdato=w("Es la más poderosa"))
    S.add("hazana", w("En Primeros pasos empujó"), "desliza", img="sue-vs-galactus", lado="der", kick="PRIMEROS PASOS",
          titulo="EMPUJA A GALACTUS", u="GALACTUS", etq=etq("sue"))
    S.add("titulo", w("Y en los cómics puede crear"), "latigo", kick="EN LOS CÓMICS", l1="CAMPOS DE FUERZA", l2="DENTRO DE TU CUERPO",
          u="CUERPO", col="A", fs2=130, t1=w("puede crear esos"), t2=w("dentro de tu cuerpo"), sello="EN LOS CÓMICS", tsello=w("dentro de un objeto"))
    S.add("hazana", w("La teoría de The Direct"), "crece", img="doom-mascara", lado="izq", kick="THE DIRECT",
          titulo="DENTRO DE LA ARMADURA", u="ARMADURA", fst=84, etq=etq("sue"), sello="TEORÍA", tsello=w("La teoría de") + 0.5)
    ficha(S, "magneto", w("siete Magneto"), "AMO DEL MAGNETISMO", "Levantó un estadio y tomó el control de los Centinelas.", tdato=w("levantó un estadio"))
    S.add("hazana", w("levantó un estadio"), "desliza", img="magneto-dofp-centinelas", lado="der", kick="DÍAS DEL FUTURO PASADO",
          titulo="LOS CENTINELAS", u="CENTINELAS", etq=etq("magneto"))
    S.add("hazana", w("Y en los cómics le arrancó"), "desliza", img="comic-xmen-25", pagina=True, lado="izq", kick="X-MEN #25 · 1993",
          titulo="ADIÓS, ADAMANTIUM", u="ADAMANTIUM", etq=etq("magneto"), sello="EN LOS CÓMICS", tsello=w("el adamantium del esqueleto"))
    S.add("hazana", w("Ojo el ejército de Doom"), "latigo", img="doom-centinelas", lado="der", kick="EL EJÉRCITO DE DOOM",
          titulo="ES DE CENTINELAS", u="CENTINELAS", sub="Y su armadura es de metal.", ts=w("Y su armadura"),
          etq=etq("magneto"), sello="TEORÍA", tsello=w("Es teoría"))
    S.add("ficha", w("seis el profesor"), "desliza", img=rec("xavier"), nombre="CHARLES XAVIER", u="XAVIER", alias="EL PROFESOR X",
          tier="A", ttier=w("seis el profesor") + 0.8, etq=etq("xavier"),
          barras=[("FUERZA", 1, w("seis el profesor") + 1.1), ("PODER", 9, w("seis el profesor") + 1.4), ("COMBATE", 2, w("seis el profesor") + 1.7)])
    S.add("hazana", w("En los cómics Xavier"), "fundido", img="xavier", lado="der", kick="CEREBRO",
          titulo="TODAS LAS MENTES DEL PLANETA", u="PLANETA", fst=78, sub="ComicBook: la segunda amenaza de toda la película.",
          ts=w("ComicBook lo pone"), etq=etq("xavier"), sello="EN LOS CÓMICS", tsello=w("telépatas más poderosos"))
    ficha(S, "strange", w("cinco Doctor Strange"), "HECHICERO SUPREMO", "Se acaba de confirmar oficialmente en la película.",
          sello="CONFIRMADO", tsello=w("acaba de confirmarse"), tdato=w("que acaba de"))
    clip(S, "dormammu-bucle", "strange")
    S.add("hazana", w("Encerró a Dormammu"), "fundido", img="strange-oficial", lado="izq", kick="EL BUCLE DE DORMAMMU",
          titulo="HASTA QUE SE RINDIÓ", u="RINDIÓ", etq=etq("strange"))
    S.add("compara", w("Por qué no está más arriba"), "latigo", kick="EN MAGIA",
          a=(rec("strange"), "STRANGE", "A"), b=(rec("doom"), "DOOM", "S"),
          filas=[("MAGIA", 9, 9, w("Wanda lo superó")), ("HECHICERO SUPREMO", 10, 9, w("también reclamó")),
                 ("MIEDO", 3, 0, w("Doom no le tiene miedo"))], sello="EN LOS CÓMICS", tsello=w("también reclamó") + 0.4)
    tablero_tier(S, w("Seis en el tier A"), "A")


def no_entran(S):
    w = S.w
    S.add("titulo", w("Antes del top cuatro"), "crece", l1="LOS QUE NO ENTRAN…", l2="TODAVÍA", u="TODAVÍA", col="S",
          t1=w("los que no entran"), t2=w("todavía"))
    S.add("hazana", w("Wanda Doom la despertó"), "latigo", img="wanda-visionquest", lado="der", kick="VISIONQUEST",
          titulo="WANDA", u="WANDA", sub="Elizabeth Olsen dijo que no sale.", ts=w("Elizabeth Olsen"), x=True, tx=w("dijo que no sale"))
    S.add("hazana", w("Doom se lo llevó"), "latigo", img="hulk-ruffalo", lado="izq", kick="ENDGAME ENCORE",
          titulo="HULK", u="HULK", sub="Mark Ruffalo no está en el reparto.", ts=w("Mark Ruffalo"), x=True, tx=w("no está en el reparto"))
    S.add("titulo", w("Wolverine y Deadpool"), "latigo", l1="WOLVERINE · DEADPOOL", l2="NADA CONFIRMADO", u="NADA", col="S", fs2=130,
          t2=w("nada confirmado"))
    S.add("titulo", w("Y dos más"), "desliza", kick="SEGÚN JAMES MACK", l1="EL PUNISHER", t1=w("el Punisher de"), l2="UN CAMEO", u="CAMEO",
          col="S", t2=w("tiene un cameo"), sello="FILTRACIÓN", tsello=w("según el insider"))
    S.add("titulo", w("Y Chris Pratt"), "latigo", kick="CHRIS PRATT", l1="STAR-LORD", l2="«NO SÉ»", u="NO SÉ", col="S", t2=w("dijo no sé"),
          sello="TEORÍA", tsello=w("salió en un promo"))
    S.add("titulo", w("Si cualquiera aparece"), "fundido", l1="SI APARECEN…", l2="ESTE RANKING CAMBIA", u="CAMBIA", col="S", fs2=130,
          t2=w("este ranking cambia"))


def thor(S):
    w = S.w
    S.add("titulo", w("Tier S"), "crece", kick="TIER S", l2="NIVEL CÓSMICO", u="CÓSMICO", col="S", t2=w("Nivel cósmico"),
          sub="Y aquí empieza lo bueno.", ts=w("aquí empieza"))
    ficha(S, "thor", w("Número cuatro Thor"), "DIOS DEL TRUENO", "Forjó Stormbreaker aguantando la energía de una estrella.",
          entrada="latigo", tdato=w("forjó Stormbreaker"))
    S.add("hazana", w("y se la clavó"), "desliza", img="thor-stormbreaker-thanos", lado="der", kick="INFINITY WAR",
          titulo="EN EL PECHO DE THANOS", u="THANOS", fst=84, sub="Con el guantelete completo.", ts=w("guantelete completo"), etq=etq("thor"))
    clip(S, "thanos-cabeza", "thor")
    S.add("hazana", w("En los cómics es todavía más"), "desliza", img="comic-rey-de-las-runas", lado="izq", kick="YGGDRASIL",
          titulo="REY DE LAS RUNAS", u="RUNAS", sub="Su magia bloquea a todas las demás.", ts=w("la magia de las runas"),
          etq=etq("thor"), sello="EN LOS CÓMICS", tsello=w("En los cómics es todavía"))
    S.add("hazana", w("En el tráiler final tiene rayos"), "latigo", img="thor-dorado", lado="der", kick="TRÁILER FINAL",
          titulo="¿LA FUERZA ODÍN?", u="ODÍN", tt=w("la Fuerza Odín"), etq=etq("thor"), sello="TEORÍA", tsello=w("La teoría es"))
    S.add("hazana", w("Entonces por qué el cuatro"), "crece", img="doom-detiene-stormbreaker", lado="izq", kick="PRIMER TRÁILER",
          titulo="DOOM LO DETIENE", u="DETIENE", tt=w("detuvo Stormbreaker"), sub="Y en el clip nuevo absorbe su rayo.",
          ts=w("absorbe su rayo"), etq=etq("thor"), sello="CONFIRMADO", tsello=w("detuvo Stormbreaker") + 0.5)
    S.add("titulo", w("Dos veces en pantalla"), "latigo", l1="DOS VECES", l2="PIERDE CONTRA EL Nº 1", u="Nº 1", col="S", fs2=130,
          t1=w("Dos veces"), t2=w("pierde contra"), recs=[(rec("thor"), w("Dos veces") + 0.3)])


def sentry(S):
    w = S.w
    ficha(S, "sentry", w("Número tres Sentry"), "EL CENTINELA DORADO", "El poder de un millón de soles explotando.",
          entrada="latigo", sello="EN LOS CÓMICS", tsello=w("En los cómics tiene"), tdato=w("un millón de soles"))
    S.add("hazana", w("En Siege partió"), "desliza", img="comic-siege-sentry-ares", pagina=True, lado="der", kick="SIEGE #2 · 2010",
          titulo="CONTRA ARES", u="ARES", sub="El dios de la guerra, frente a todos.", ts=w("el dios de la guerra"),
          etq=etq("sentry"), sello="EN LOS CÓMICS", tsello=w("partió en dos"))
    S.add("hazana", w("En un anuncio de Thunderbolts"), "desliza", img="sentry-thunderbolts", lado="izq", kick="VALENTINA",
          titulo="MÁS FUERTE QUE TODOS", u="TODOS", fst=84, sub="…los Vengadores juntos.", ts=w("todos los Vengadores"),
          etq=etq("sentry"), sello="CONFIRMADO", tsello=w("lo dice clarito"))
    S.add("hazana", w("En Thunderbolts dominó"), "latigo", img="sentry-vacio", lado="der", kick="THUNDERBOLTS*",
          titulo="EL VACÍO", u="VACÍO", tt=w("como el Vacío"), sub="¿Cómo lo detuvieron? Con un abrazo.", ts=w("cómo lo detuvieron"), etq=etq("sentry"))
    S.add("hazana", w("Ese es su problema"), "desliza", img="incursion", lado="izq", kick="SEGÚN JAMES MACK",
          titulo="DETIENE UNA INCURSIÓN", u="INCURSIÓN", fst=84, tt=w("detiene una incursión"),
          sub="¿Llega como héroe… o como el Vacío?", ts=w("Pero no sabemos"), etq=etq("sentry"), sello="FILTRACIÓN", tsello=w("Según el insider"))
    S.add("compara", w("Por qué arriba de Thor"), "latigo", kick="LADO A LADO",
          a=(rec("thor"), "THOR", "S"), b=(rec("sentry"), "SENTRY", "S"),
          filas=[("EXPERIENCIA", 9, 5, w("Thor gana en experiencia")), ("CONTROL", 9, 3, w("y en control")),
                 ("FUERZA", 9, 10, w("Sentry gana en fuerza")), ("VELOCIDAD", 8, 10, w("en velocidad")),
                 ("AGUANTE", 8, 10, w("y en aguante"))], sello="LECTURA", tsello=w("Sentry no necesita nada"))


def loki(S):
    w = S.w
    ficha(S, "loki", w("Número dos Loki"), "EL DIOS DE LAS HISTORIAS", "Sostiene con sus manos todas las ramas del multiverso.",
          entrada="latigo", tdato=w("Al final de su serie"))
    S.add("hazana", w("sostuvo con sus manos"), "desliza", img="loki-trono", lado="der", kick="LOKI · TEMPORADA 2",
          titulo="AL FINAL DEL TIEMPO", u="TIEMPO", etq=etq("loki"))
    S.add("titulo", w("En los cómics dejó de ser"), "latigo", kick="EN LOS CÓMICS", l1="DE LAS MENTIRAS…", l2="A LAS HISTORIAS", u="HISTORIAS",
          col="S", t1=w("el dios de las mentiras"), t2=w("el dios de las historias"), recs=[(rec("loki"), w("dejó de ser"))],
          sello="EN LOS CÓMICS", tsello=w("dejó de ser") + 0.5)
    S.add("hazana", w("ComicBook lo pone"), "desliza", img="loki-dios-historias", lado="izq", kick="COMICBOOK",
          titulo="AMENAZA Nº 1", u="Nº 1", sub="Pero su poder lo tiene atado.", ts=w("Su poder lo tiene atado"), etq=etq("loki"))
    S.add("titulo", w("Si lo suelta para pelear"), "latigo", l1="SI LO SUELTA…", l2="TODO SE CAE", u="CAE", col="S",
          t1=w("Si lo suelta"), t2=w("todo se cae"), sello="LECTURA", tsello=w("todo se cae") + 0.3)
    S.add("hazana", w("Y aun así ya se movió"), "crece", img="loki-tva", lado="der", kick="ENDGAME ENCORE",
          titulo="TOCA A LA PUERTA", u="PUERTA", tt=w("toca a la puerta"), sub="«Puedo ayudarlos».", ts=w("puede ayudarlos"), etq=etq("loki"))


def doom(S):
    w = S.w
    S.add("revela", w("Y el número uno"), "crece", img="doom-poster", nombre="DOCTOR DOOM", u="DOOM",
          n="1", trev=w("Doomsday", after=w("El más poderoso")) + 0.2, sello="LECTURA")
    clip(S, "doom-reed-gma", "doom")
    S.add("hazana", w("Mira lo que pasa"), "desliza", img="doom-detiene-stormbreaker", lado="izq", kick="EN UNA SOLA BATALLA",
          titulo="ABSORBE EL RAYO", u="RAYO", tt=w("absorbe el rayo"), etq=etq("doom"), sello="CONFIRMADO", tsello=w("Doom absorbe") + 0.3)
    S.add("hazana", w("Y según quienes vieron"), "latigo", img="doom-centinelas", lado="der", kick="METRAJE DE CCXP",
          titulo="GÁMBITO · XAVIER · CENTINELAS", u="CENTINELAS", fst=70, tt=w("quita a Gámbito"),
          sub="Le regresa a Xavier su propio poder.", ts=w("le regresa a Xavier"), etq=etq("doom"), sello="FILTRACIÓN", tsello=w("según quienes vieron") + 0.5)
    S.add("tablero", w("Tres del top quince"), "fundido", ya=[(rec(r[1]), r[4]) for r in RANK if r[0] != 1],
          items=[(rec("doom"), "S", w("Ninguno lo tira"))], foco="S")
    S.add("hazana", w("Y no es la primera vez"), "desliza", img="doom-mascara", lado="izq", kick="SYFY",
          titulo="NI THANOS PUDO", u="THANOS", tt=w("ni Thanos pudo"), sub="Forbes: poder propio, sin gemas ni guanteletes.",
          ts=w("Forbes dice"), etq=etq("doom"), sello="CONFIRMADO", tsello=w("detuvo Stormbreaker con"))
    S.add("hazana", w("Y en los cómics es peor"), "desliza", img="comic-secret-wars-dios-emperador", pagina=True, lado="der",
          kick="SECRET WARS · 2015", titulo="DIOS EMPERADOR", u="EMPERADOR", tt=w("Dios Emperador"),
          sub="Le arranca el esqueleto a Thanos. Encierra al Mjolnir.", ts=w("Cuando Thanos se niega"),
          etq=etq("doom"), sello="EN LOS CÓMICS", tsello=w("En Secret Wars Doom"))
    S.add("compara", w("Se puede vencer"), "latigo", kick="EL ÚNICO QUE LO LOGRÓ",
          a=(rec("doom"), "DOOM", "S"), b=(rec("reed"), "REED", "B"),
          filas=[("PODER", 10, 6, w("Se puede vencer") + 0.6), ("INTELECTO", 9, 10, w("el único que lo logró"))],
          sello="EN LOS CÓMICS", tsello=w("Reed Richards el número"))


def tablero(S):
    w = S.w
    todos = [(rec(r[1]), r[4]) for r in RANK]
    S.add("tablero", w("Así queda el ranking"), "crece", ya=todos, sello="LECTURA", tsello=w("treinta y seis personajes"))
    S.add("columnas", w("Arriba de todo"), "latigo", llenar=True,
          items=[(rec("doom"), "DOCTOR DOOM", "DOOM", w("Arriba de todo") + 0.2), (rec("loki"), "LOKI", "LOKI", w("Loki")),
                 (rec("sentry"), "SENTRY", "SENTRY", w("Sentry")), (rec("thor"), "THOR", "THOR", w("y Thor"))])
    S.add("tablero", w("En el tier A"), "fundido", ya=todos, foco="A")
    S.add("tablero", w("Y abajo los que pelean"), "fundido", ya=todos, foco="D")
    S.add("pregunta", w("Moverías a alguien"), "latigo", img=rec("sentry"), l1="¿SENTRY DEBERÍA SER", l2="EL Nº 1?",
          tl=w("Sentry debería"), sub="Te leo en los comentarios.", ts=w("Te leo en"))


def cierre(S):
    w = S.w
    S.add("titulo", w("Doom no necesita"), "crece", l1="NO NECESITA SER EL MÁS FUERTE", fs1=84, t1=w("ser el más fuerte"),
          l2="SOLO GANAR EL 18 DE DICIEMBRE", u="18 DE DICIEMBRE", col="S", fs2=120, t2=w("Solo necesita ganar"),
          recs=[(rec("doom"), w("Doom no necesita") + 0.3)])
