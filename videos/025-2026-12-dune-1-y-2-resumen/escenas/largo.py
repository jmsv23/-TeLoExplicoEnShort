"""Dirección visual del largo de Dune 1 y 2, tema arena, estilo historia."""
from __future__ import annotations

import json
from pathlib import Path

VIDEO_DIR = Path(__file__).resolve().parent.parent
SVG_DIR = "../../../../videos/025-2026-12-dune-1-y-2-resumen/ilustraciones/"
_MANIFEST = json.loads((VIDEO_DIR / "assets/manifest.json").read_text())
_BROLL_DUR = {c["id"]: max(.1, c["fin"] - c["inicio"])
              for c in _MANIFEST["cortes"] if c.get("tipo") == "broll"}


VETADOS = {"b-p04-entrenamiento-uno", "b-p04-entrenamiento-dos", "b-p03-caladan-trailer-a",
            "b-p10-voz-escape-a", "b-p10-escape-c", "tf-paul-solo"}  # making-of, tarjeta de créditos, cabina verde repetida
MAX_USOS, SEPARACION = 2, 60.0
# Escenas oscuras de origen (luma media ~22-35): se aclaran en CSS con brightness, que conserva el negro y el contraste.
OSCUROS: dict = {}  # el aclarado ahora va en el corte («gamma» en el manifest)
USOS: dict = {}


def reset_usos():
    USOS.clear()


def _libre(asset, t, maximo=MAX_USOS, sep=SEPARACION):
    u = USOS.get(asset, [])
    return (asset in _BROLL_DUR and asset not in VETADOS and len(u) < maximo
            and all(abs(t - x) >= sep for x in u))


def _elegir(t, preferidos, vecinos=()):
    """Primer corte libre: los del grupo temático, luego los vecinos y al final cualquiera.
    Si ya no queda ninguno con 2 usos, se permite un tercero a 45 s o más del anterior."""
    orden = list(preferidos) + list(vecinos) + sorted(_BROLL_DUR, key=lambda k: len(USOS.get(k, [])))
    for maximo, sep in ((MAX_USOS, SEPARACION), (MAX_USOS + 1, 45.0)):
        for a in orden:
            if _libre(a, t, maximo, sep):
                return a
    return None


def _broll_registry(S):
    """Permite clips visuales mudos con la voz continua sin tocar la línea de audio."""
    if hasattr(S, "_broll_beats"):
        return S._broll_beats
    original = S.clip_beat
    S._broll_beats = {}
    S._broll_index = {}

    def clip_beat(name):
        if name not in S._broll_beats:
            return original(name)
        i = S._broll_index.get(name, 0)
        beats = sorted(S._broll_beats[name], key=lambda b: b["start"])
        S._broll_index[name] = i + 1
        return beats[min(i, len(beats) - 1)]

    S.clip_beat = clip_beat
    return S._broll_beats


def _broll(S, cue, asset, tag="", entrada="corte", at=None, hook=None, brillo=None):
    """Corte mudo del manifiesto sobre la voz. Params: cue, asset, tag, entrada."""
    beats = _broll_registry(S)
    t = S.w(cue) if at is None else at
    if not _libre(asset, t, MAX_USOS + 1, 45.0) or (not _libre(asset, t) and at is None):
        asset = _elegir(t, GRUPO.get(asset, []), VECINOS.get(getattr(S, "id", ""), []))
        if asset is None:
            return
    USOS.setdefault(asset, []).append(t)
    start = max(S.t0, t - .12)
    duration = _BROLL_DUR.get(asset, 5.0)
    beats.setdefault(asset, []).append({"type": "clip", "sec": S.id, "clip": asset,
                                        "start": start, "end": start + duration + 8.0})  # el corte trae 12 s de último cuadro congelado: nunca negro
    params = {"clip": asset, "tag": tag}
    if hook:
        params["hook"] = hook
    brillo = brillo if brillo is not None else OSCUROS.get(asset)
    if brillo is not None:
        params["brillo"] = brillo
    S.add("clip", t, entrada, **params)


def _punctuate(S, pool, step=2.9, limit=4.0):
    """Intercala B-roll en huecos largos. Params: S, ids de B-roll temáticos, step, límite."""
    trans = {"corte": 0, "fundido": .48, "deslizar": .7, "zoom": .7, "telon": .9}
    shots = sorted(S.shots, key=lambda sh: sh["t"])
    inserts = []
    cursor = 0
    for i, sh in enumerate(shots):
        if i + 1 < len(shots):
            end_at = shots[i + 1]["t"] + trans.get(shots[i + 1]["entrada"], 0) + .05
            trailing = False
        else:
            end_at = S.t1 + .4
            trailing = True
        at = sh["t"]
        while end_at - at > limit:
            at += step
            if at >= end_at - .2:
                break
            asset = _elegir(at + .12, pool, VECINOS.get(getattr(S, "id", ""), []))
            if asset is None:
                break
            USOS.setdefault(asset, []).append(at + .12)
            inserts.append((at + .12, asset))
        if trailing:
            continue
    for at, asset in inserts:
        USOS[asset].remove(at)
        _broll(S, "", asset, entrada="corte", at=at)


def _audio_clip(S, asset, tag="", entrada="corte"):
    """Clip con audio original ya marcado en el guion. Params: asset, tag, entrada."""
    beat = S.clip_beat(asset)
    extra = {"brillo": OSCUROS[asset]} if asset in OSCUROS else {}
    S.add("clip", beat["start"], entrada, clip=asset, tag=tag, **extra)


def _escena(S, cue, name, entrada="corte", reveal=(), kick=None, l1=None, sello=None, cam="in"):
    """Ilustración SVG de video con capas reveladas al ritmo de voz. Params: cue, name, entrada, reveal, kick, l1, sello, cam."""
    t0 = S.w(cue)
    revela = sorted(((str(layer), S.w(phrase)) for layer, phrase in reveal), key=lambda r: r[1])
    # La ilustración nunca arranca vacía: la primera capa sale a los 0.3 s y las demás, máximo 1.5 s después.
    revela = [(c, min(max(t, t0 + .3), t0 + .3 + 1.2 * i)) if i < 2 else (c, max(t, t0 + .3))
              for i, (c, t) in enumerate(revela)]
    params = {"svg": SVG_DIR + name, "cam": cam, "revela": revela}
    if kick:
        params["kick"] = kick
    if l1:
        params["l1"] = l1
    if sello:
        params["sello"] = sello
    S.add("escena", t0, entrada, **params)


def _personaje(S, cue, img, nombre, rol, casa, entrada="deslizar", pos="50% 35%"):
    """Ficha de primera aparición de un personaje. Params: cue, img, nombre, rol, casa, entrada, pos."""
    S.add("personaje", S.w(cue), entrada, img=img, nombre=nombre, rol=rol, casa=casa,
          pos=pos, t_nombre=S.w(cue))


GRUPO = {  # si un corte ya no está libre, se busca un sustituto de su mismo tema
    "b-p01-explosion": ["tf-paul-explosion", "tf-explosiones", "tf-paul-luz"],
    "b-p01-grito-fremen": ["tf-fremen-ejercito", "tf-guerrero", "tf-fremen-estandarte"],
    "b-p02-chani-arrakis": ["tf-chani-close", "tf-paul-chani-close", "b-p04-chani-vision"],
    "b-p37-pareja-dunas": ["tf-pareja-dunas", "tf-pareja-atardecer", "tf-paul-chani-2"],
    "b-p29-voz-lider": ["b-p29-proclamacion", "tf-paul-retrato", "tf-bene-gesserit"],
    "b-p22-gusano-horizonte": ["tf-gusano-boca", "b-p22-domina-gusano", "tf-gusanos-carga"],
    "b-p31-piramide-explota": ["tf-explosiones", "tf-ataque", "tf-ornitopteros"],
    "b-p19-carrera-duna": ["tf-paul-solo", "b-p13-tormenta-a", "tf-pareja-atardecer"],
}
VECINOS = {  # relleno temático por sección para los huecos largos
    "acto-1": ["tf-mar", "tf-paul-retrato", "b-p07-nave-desierto", "b-p08-cosechadora", "b-p06-margot-giedi",
               "tf-dorado", "b-p13-tormenta-a", "tf-paul-luz"],
    "acto-2": ["b-p13-tormenta-a", "tf-paul-solo", "b-p19-carrera-duna", "tf-guerrero", "tf-fremen-estandarte",
               "tf-pareja-atardecer", "b-p22-gusano-horizonte"],
    "acto-3": ["tf-harkonnen-tropas", "tf-paul-chani-close", "tf-pareja-dunas", "tf-chani-close", "tf-feyd",
               "tf-feyd-blanco", "tf-feyd-retrato", "tf-cosechadora", "tf-paul-chani-2", "tf-fremen-ejercito"],
    "acto-4": ["tf-feyd-arena", "tf-fuego", "tf-harkonnen-tropas", "tf-bene-gesserit", "tf-sardaukar", "tf-dorado",
               "tf-irulan", "tf-gusanos-carga", "tf-paul-retrato"],
    "cierre": ["tf-ataque", "tf-ornitopteros", "tf-explosiones", "tf-gusano-boca", "tf-irulan", "tf-paul-explosion",
               "tf-pareja-atardecer", "tf-paul-chani-2", "tf-paul-solo"],
}


def acto_1(S):
    reset_usos()
    # P01 · El hook visual abre con Paul y la guerra que vio en sus sueños.
    _broll(S, "Paul vio la guerra santa", "b-p01-grito-fremen", "LA GUERRA QUE TEMÍA", "corte")
    _personaje(S, "Al final", "p-paul", "PAUL ATREIDES", "HEREDERO", "ATREIDES")
    _escena(S, "Y para entender", "vision-guerra", "zoom",
            reveal=[("3", "termina dando esa orden")], kick="LA GUERRA SANTA", l1="QUE PAUL VIO EN SUEÑOS")
    S.add("acto", S.w("hay que volver al principio"), "telon", num="I",
          titulo="La herencia era una trampa", sub="DUNE · PARTE UNO")
    _broll(S, "casa caída", "b-p01-paul-batalla", "UNA CASA CAÍDA")
    _broll(S, "antes de Parte Tres", "b-p01-explosion", "ANTES DE PARTE TRES", "zoom")

    # P02 · Arrakis, Chani, la especia y el poder imperial.
    _personaje(S, "Chani, una guerrera Fremen", "p-chani", "CHANI", "GUERRERA", "FREMEN")
    _broll(S, "presenta su planeta", "b-p02-chani-arrakis", "ARRAKIS · HOGAR FREMEN")
    _escena(S, "la especia, o melange", "especia", "fundido",
            reveal=[("3", "solo se extrae de Arrakis"), ("4", "la especia"),
                    ("2", "dependen los viajes por el espacio")], kick="MELANGE", l1="EL RECURSO DE ARRAKIS")
    _broll(S, "Los Fremen son el pueblo", "b-p02-reaccion-chani", "EL PUEBLO DEL DESIERTO")
    S.add("dato", S.w("Quien controla la especia"), "zoom", dato="ESPECIA",
          texto="CONTROLARLA ES CONTROLAR LOS VIAJES Y EL IMPERIO", sello="CONFIRMADO")
    _broll(S, "controla la especia", "b-p02-incursion-pareja", "UNA LUCHA POR SU HOGAR")

    # P03 · El traspaso del feudo pone a los Atreides frente a sus rivales.
    _personaje(S, "El emperador Shaddam Cuarto", "p-shaddam", "SHADDAM IV", "EMPERADOR", "CORRINO")
    _escena(S, "ordena que los Harkonnen", "casas", "deslizar",
            reveal=[("4", "que los Harkonnen"), ("3", "Leto Atreides"), ("5", "Shaddam Cuarto")],
            kick="TRES CASAS · UN PLANETA")
    _broll(S, "entrega el planeta", "tf-mar", "CALADAN QUEDA ATRÁS")
    S.add("mapa", S.w("entrega el planeta al duque"), "zoom", titulo="CALADAN → ARRAKIS",
          lugares=[("CALADAN", 365, 560, S.w("ordena que los Harkonnen")),
                   ("VIAJE", 900, 540, S.w("entrega el planeta")),
                   ("ARRAKIS", 1430, 500, S.w("dejen Arrakis"))],
          ruta=[(0, 1, S.w("entrega el planeta")), (1, 2, S.w("Leto Atreides"))])
    _personaje(S, "Jessica, la madre de Paul", "p-jessica", "JESSICA ATREIDES", "BENE GESSERIT", "ATREIDES")
    S.add("dato", S.w("manipula la política"), "corte", dato="BENE GESSERIT",
          texto="PODER POLÍTICO Y LINAJES EN SECRETO")

    # P04 · La preparación de Paul y la imagen recurrente de Chani.
    _personaje(S, "Gurney Halleck", "p-gurney", "GURNEY HALLECK", "MAESTRO DE ARMAS", "ATREIDES")
    _broll(S, "lo entrena en combate", "tf-paul-retrato", "ENTRENADO PARA GOBERNAR")
    _broll(S, "Jessica le enseña la Voz", "tf-bene-gesserit", "LA VOZ · DISCIPLINA")
    _broll(S, "En sus sueños aparece", "b-p04-chani-vision", "UNA IMAGEN EN SUS SUEÑOS", "fundido")
    S.add("dato", S.w("a quien todavía no conoce"), "corte", dato="CHANI",
          texto="UNA VISIÓN ANTES DE CONOCERLA")
    _escena(S, "Paul cree que esos sueños", "fremen", "deslizar", kick="CHANI", l1="UNA VISIÓN, TODAVÍA UN MISTERIO")
    S.add("dato", S.w("pero aún no sabe qué parte tendrá él"), "corte", dato="UN FUTURO INCIERTO",
          texto="PAUL AÚN NO SABE QUÉ PAPEL TENDRÁ EN ESA GUERRA")

    # P05 · Gom Jabbar, Kwisatz Haderach y la sospecha de Mohiam.
    _broll(S, "una aguja envenenada", "b-p05-caja", "GOM JABBAR · LA PRUEBA")
    S.add("dato", S.w("Kwisatz Haderach"), "zoom", dato="KWISATZ HADERACH",
          texto="EL HOMBRE QUE VERÍA FUTUROS Y MEMORIAS")
    S.add("dato", S.w("Jessica debía tener una hija"), "deslizar", dato="UN PLAN DE LINAJE",
          texto="JESSICA DEBÍA TENER UNA HIJA; TUVO A PAUL")
    _broll(S, "Paul aguanta el dolor", "b-p05-prueba", "NO RETIRA LA MANO", "corte")
    _broll(S, "una sospecha", "b-p05-grito", "MOHIAM YA TIENE UNA SOSPECHA")
    _audio_clip(S, "c-gom-jabbar", "GOM JABBAR · ESCENA CON SONIDO")

    # P06 · El barón planea recuperar Arrakis con ayuda de Piter.
    _personaje(S, "el barón Vladimir Harkonnen", "p-baron", "VLADIMIR HARKONNEN", "BARÓN", "HARKONNEN")
    _escena(S, "En Giedi Prime", "giedi-prime", "fundido",
            reveal=[("4", "planea recuperar Arrakis")], kick="GIEDI PRIME")
    _broll(S, "planea recuperar Arrakis", "b-p06-baron-giedi", "EL BARÓN OBSERVA")
    S.add("dato", S.w("Su mentat Piter de Vries"), "zoom", dato="PITER DE VRIES",
          texto="MENTAT Y ASESOR DEL BARÓN")
    S.add("dato", S.w("parece una recompensa"), "corte", dato="UNA TRAMPA",
          texto="LETO RECIBE ARRAKIS FRENTE A UN ENEMIGO QUE YA LO ESPERA")
    S.add("escena", S.w("el emperador teme"), "fundido", svg=SVG_DIR + "casas",
          cam="out", revela=[("4", S.w("demasiada influencia"))], kick="UN EQUILIBRIO QUE EL EMPERADOR TEME")

    # P07 · Llegada a Arrakeen y primer encuentro con el desierto.
    _broll(S, "La familia llega a Arrakeen", "b-p07-nave-desierto", "LLEGADA A ARRAKIS")
    _personaje(S, "Duncan Idaho", "p-duncan", "DUNCAN IDAHO", "ESPADACHÍN", "ATREIDES")
    _broll(S, "regresa de explorar el desierto", "b-p07-paul-cabina", "PAUL MIRA EL DESIERTO")
    _personaje(S, "Stilgar, líder Fremen", "p-stilgar", "STILGAR", "LÍDER", "FREMEN")
    _personaje(S, "Liet Kynes", "p-kynes", "LIET KYNES", "ECOLOGÍA IMPERIAL", "ARRAKIS")
    _broll(S, "regresa de explorar el desierto", "b-p07-nave-cosechadora", "ZONA DE COSECHA")

    # P08 · La cosechadora atrae al gusano y cambia las visiones de Paul.
    _broll(S, "una cosechadora de especia", "b-p08-cosechadora", "COSECHADORA ATRAPADA")
    _broll(S, "queda atrapada en la arena", "b-p08-cosecha-avanza", "LA ARENA CEDE")
    _escena(S, "un gusano gigantesco", "gusano", "zoom",
            reveal=[("5", "un gusano gigantesco")], kick="VIBRACIONES EN LA ARENA")
    _broll(S, "se acerca por las vibraciones", "b-p08-senal-gusano", "ALGO SE ACERCA")
    _broll(S, "Leto ordena rescatar", "b-p08-gusano-devora", "EL GUSANO EMERGE", "corte")
    _escena(S, "Paul queda cubierto de especia", "especia", "fundido",
            reveal=[("3", "desde entonces sus visiones"), ("4", "más intensas")], kick="LA ESPECIA ABRE OTRAS VISIONES")
    S.add("cita", S.w("el gusano no toca el timbre"), "deslizar",
          texto="En Arrakis, el gusano no toca el timbre: aparece bajo tus pies.",
          autor="NARRADOR · ACTO UNO")

    # P09 · La traición y el diente envenenado de Leto.
    _broll(S, "desactiva los escudos", "b-p09-bombardeo", "EL ATAQUE COMIENZA")
    _escena(S, "deja pasar a los Harkonnen", "traicion", "fundido",
            reveal=[("5", "deja pasar a los Harkonnen")], kick="LOS ESCUDOS CAEN")
    _broll(S, "los Sardaukar", "b-p09-sardaukar", "SARDaukar · ÉLITE IMPERIAL")
    _broll(S, "la Casa Atreides pierde Arrakis", "b-p09-complejo-explota", "EL COMPLEJO ATREIDES EXPLOTA")
    _broll(S, "Leto cae prisionero", "b-p09-gurney-ataque", "LA CASA ATREIDES PIERDE SU LÍDER")
    _escena(S, "un diente falso lleno de veneno", "diente", "zoom",
            reveal=[("3", "un diente falso"), ("4", "El duque lo activa"), ("5", "el barón sobrevive")], kick="EL ÚLTIMO RECURSO DE LETO")
    S.add("dato", S.w("la Casa Atreides pierde Arrakis"), "corte", dato="ARRAKIS CAMBIA DE MANOS",
          texto="LA CASA ATREIDES PIERDE SU PLANETA Y A SU LÍDER", sello="CONFIRMADO")
    _punctuate(S, ["b-p02-chani-arrakis", "b-p04-entrenamiento-uno", "b-p04-chani-vision",
                   "b-p05-prueba", "b-p06-baron-giedi", "b-p07-nave-desierto",
                   "b-p08-cosechadora", "b-p09-bombardeo", "b-p09-sardaukar"])


def acto_2(S):
    S.add("acto", S.w("Los Harkonnen llevan a Paul"), "telon", num="II",
          titulo="Sobrevivir no es escapar", sub="EL DESIERTO NO PERDONA")
    # P10 · Paul y Jessica escapan usando la Voz y un ornithóptero.
    _broll(S, "para abandonarlos", "b-p10-ornitoptero-b", "LA VOZ ABRE UNA SALIDA")
    _escena(S, "Escapan en un ornithóptero", "ornitoptero", "zoom",
            reveal=[("4", "ornithóptero")], kick="HUIDA SOBRE ARRAKIS")
    _broll(S, "Paul usa la Voz", "tf-paul-luz", "UNA ORDEN, UNA VENTANA")
    _broll(S, "Jessica aprovecha el instante", "b-p07-nave-desierto", "EL DESIERTO LOS ESPERA", "fundido")

    # P11 · La visión de guerra hace que Paul tema su propio futuro.
    _escena(S, "En una tienda", "vision-guerra", "corte",
            reveal=[("3", "ve cómo una guerra religiosa"), ("4", "estandarte Atreides"),
                    ("5", "se extiende por el universo")], kick="UNA GUERRA EN SUS SUEÑOS")
    S.add("cita", S.w("No quiere ser la causa de esa violencia"), "fundido",
          texto="No quiere ser la causa de esa violencia.", autor="LA VISIÓN DE PAUL")
    S.add("dato", S.w("una película que pueda apagar"), "deslizar", dato="NO ES UN SUEÑO QUE PUEDA APAGAR",
          texto="EL FUTURO EMPIEZA A PARECER REAL")

    # P12 · Duncan y Kynes cubren la huida en la estación ecológica.
    _broll(S, "Duncan encuentra a los dos", "b-p12-duncan", "DUNCAN CUBRE LA HUIDA")
    S.add("dato", S.w("Duncan se queda para cubrir la huida"), "corte", dato="DUNCAN SE QUEDA",
          texto="PAUL Y JESSICA PUEDEN ESCAPAR")
    _broll(S, "donde está Kynes", "b-p12-kynes", "KYNES DETECTA EL RIESGO")
    _escena(S, "atraer a un gusano", "gusano", "zoom",
            reveal=[("5", "golpea la arena")], kick="EL ÚLTIMO SACRIFICIO")

    # P13 · Tormenta, visión de Jamis y aprendizaje del ritmo Fremen.
    _broll(S, "En medio de la tormenta", "b-p13-tormenta-a", "DENTRO DE LA TORMENTA")
    _escena(S, "la corriente", "tormenta", "zoom",
            reveal=[("3", "En medio de la tormenta"), ("4", "sueña con Jamis"),
                    ("5", "dejarse llevar por la corriente")], kick="DEJARSE LLEVAR")
    _broll(S, "La visión le enseña", "b-p13-tormenta-b", "LA VISIÓN DE JAMIS", "fundido")
    _escena(S, "el grupo de Stilgar los captura", "fremen", "corte", kick="EL GRUPO DE STILGAR LOS RODEA")

    # P14 · Encuentro con Stilgar, Chani y Jamis; ruta hasta el sietch.
    _broll(S, "Jessica demuestra que puede defenderse", "b-p14-encuentro", "LOS FREMEN LOS ENCUENTRAN")
    _broll(S, "Chani, la mujer que Paul ha visto", "b-p14-chani-stilgar", "CHANI DESCONFÍA")
    S.add("mapa", S.w("llevarlos a Sietch Tabr"), "deslizar", titulo="ARRAKEEN → SIETCH TABR",
          lugares=[("ARRAKEEN", 365, 560, S.w("forasteros")),
                   ("DESIERTO", 1182, 516, S.w("acepta llevarlos a Sietch Tabr")),
                   ("SIETCH TABR", 1430, 500, S.w("comunidad subterránea"))],
          ruta=[(0, 1, S.w("acepta llevarlos a Sietch Tabr")),
                (1, 2, S.w("guardan el agua de Jamis"))])
    _broll(S, "Jamis también los rechaza", "b-p14-fremen-rechazan", "JAMIS LOS DESAFÍA")
    _broll(S, "reta a Jessica", "b-p14-jamis-reto", "JAMIS RETA A JESSICA")
    _escena(S, "Paul pelea por ella", "fremen", "zoom", kick="UNA PRUEBA DE CONFIANZA")

    # P15 · El duelo ritual termina con la muerte de Jamis.
    _broll(S, "así que Paul pelea", "b-p15-duelo-inicio", "PAUL ACEPTA EL DUELO")
    _broll(S, "oportunidades de rendirse", "b-p15-duelo-centro", "EL DUELO NO SE DETIENE")
    _broll(S, "termina solo cuando", "b-p15-duelo-sigue", "JAMIS NO SE RINDE")
    _broll(S, "termina solo cuando", "b-p15-jamis-herido", "UN DUELO SIN CELEBRACIÓN", "fundido")
    S.add("cita", S.w("Paul gana, pero no celebra"), "deslizar",
          texto="Paul gana, pero no celebra.", autor="EL PRECIO DE SOBREVIVIR")

    # P16 · Paul elige quedarse; el gusano abre la puerta a Parte Dos.
    _broll(S, "Decide quedarse con los Fremen", "b-p16-monta-gusano-a", "PODER DEL DESIERTO")
    _escena(S, "un guerrero montar un gusano", "gusano", "zoom",
            reveal=[("5", "montar un gusano")], kick="EL DESIERTO TIENE SUS PROPIAS REGLAS")
    S.add("linea", S.w("la primera película"), "fundido", titulo="PAUL ELIGE UN CAMINO",
          marcas=[("CALADAN", S.w("volver a Caladan")), ("ARRAKIS", S.w("quedarse con los Fremen")),
                  ("EL DESIERTO", S.w("poder del desierto"))])


    # P17 · Parte Dos abre con el registro imperial de Irulan.
    _personaje(S, "princesa Irulan", "p-irulan", "IRULAN CORRINO", "PRINCESA", "CORRINO")
    S.add("foto", S.w("registrando la caída"), "fundido", img="p-irulan", kb="in",
          l1="EL REGISTRO IMPERIAL", sello="CONFIRMADO")
    S.add("dato", S.w("Chani y los Fremen rescatan a Paul"), "corte", dato="ATREIDES EN EL DESIERTO",
          texto="LOS FREMEN LLEVAN A PAUL Y JESSICA A SIETCH TABR")
    _escena(S, "guardan el agua de Jamis", "sietch", "fundido",
            reveal=[("5", "guardan el agua de Jamis")], kick="SIETCH TABR · AGUA DE JAMIS")
    _punctuate(S, ["b-p10-ornitoptero-b", "b-p12-duncan", "b-p10-ornitoptero-b",
                   "b-p14-encuentro", "b-p15-duelo-centro", "b-p16-monta-gusano-a"])

def acto_3(S):
    S.add("acto", S.w("La reverenda madre Fremen está por morir"), "telon", num="III",
          titulo="El nombre del mesías", sub="LA PROFECÍA TOMA FORMA")
    _escena(S, "La reverenda madre Fremen está por morir", "agua-de-vida", "fundido",
            reveal=[("3", "Stilgar pide que Jessica"), ("4", "bebe el Agua de Vida"),
                    ("5", "despierta la conciencia de Alia")], kick="EL RITUAL CAMBIA A JESSICA Y A ALIA")
    S.add("dato", S.w("Jessica sobrevive"), "zoom", dato="MEMORIAS HEREDADAS",
          texto="JESSICA RECIBE LOS RECUERDOS DE OTRAS REVERENDAS MADRES")
    # P18 · Chani ve la profecía como herramienta de control.
    _broll(S, "Chani y su amiga Shishakli", "b-p18-chani-duda", "CHANI DESCONFÍA DE LA LEYENDA")
    S.add("dato", S.w("Chani ve la leyenda como una herramienta"), "corte", dato="UNA PROFECÍA SEMBRADA",
          texto="CHANI SOSPECHA QUE ALGUIEN LA USA PARA CONTROLAR")
    _escena(S, "la profecía", "sietch", "deslizar",
            reveal=[("5", "una herramienta que la Bene Gesserit sembró")], kick="UNA PROFECÍA, ¿O UNA HERRAMIENTA?")
    S.add("dato", S.w("solo quiere aprender a luchar"), "corte", dato="NO QUIERE GOBERNARLOS",
          texto="PAUL DICE QUE SOLO QUIERE LUCHAR A SU LADO")

    # P19 · Costumbres del desierto y el nombre Muad'Dib.
    _broll(S, "Paul aprende el idioma", "b-p19-carrera-duna", "APRENDER TAMBIÉN ES SOBREVIVIR")
    _escena(S, "Stilgar le da el nombre Usul", "fremen", "fundido", kick="USUL · MUAD’DIB")
    _broll(S, "Chani lo corrige", "b-p19-gusano-emerge", "EL RITMO DE LA ARENA")
    S.add("cita", S.w("caminar sin dejar un ritmo"), "deslizar",
          texto="Caminar sin dejar un ritmo que llame a un gusano requiere práctica.",
          autor="LAS REGLAS DEL DESIERTO")

    # P20 · Debate del punto medio.
    S.add("leccion", S.w("Y aquí va la pregunta de mitad del camino"), "zoom",
          texto="¿Paul todavía está eligiendo su rumbo o ya está cumpliendo la profecía que intentaba evitar?")
    S.add("dato", S.w("Lo importante no es solo lo que ve en el futuro"), "corte",
          dato="¿QUIÉN DECIDE?", texto="LO IMPORTANTE ES QUIÉN USA SUS VISIONES")
    _escena(S, "quién empieza a usar esas visiones", "vision-guerra", "fundido",
            reveal=[("3", "lo que ve en el futuro"), ("4", "quién empieza a usar"),
                    ("5", "decidir por él")], kick="LA VISIÓN", l1="¿SUYA O DE QUIEN LA USA?")

    # P21 · El barón busca un heredero más cruel en Giedi Prime.
    _personaje(S, "Rabban, su sobrino mayor", "p-rabban", "RABBAN", "SOBRINO MAYOR", "HARKONNEN")
    _personaje(S, "Feyd-Rautha", "p-feyd", "FEYD-RAUTHA", "HEREDERO", "HARKONNEN")
    _escena(S, "una arena bajo un sol negro", "giedi-prime", "zoom",
            reveal=[("4", "bajo un sol negro")], kick="UN SOL NEGRO")
    _broll(S, "celebra su cumpleaños", "b-p21-feyd-ataque", "LA ARENA HARKONNEN")
    _broll(S, "lo pone a prueba", "b-p21-feyd-desafio", "FEYD ES EVALUADO")
    _broll(S, "un heredero peor que Rabban", "b-p21-feyd-lucha", "UN HEREDERO MÁS CRUEL")
    _broll(S, "Feyd celebra su cumpleaños", "b-p06-feyd-arena", "FEYD EN LA ARENA")
    _broll(S, "Margot Fenring lo pone a prueba", "b-p06-margot-giedi", "LA PRUEBA DE MARGOT")
    S.add("dato", S.w("El mensaje es claro"), "deslizar", dato="UN HEREDERO MÁS CRUEL",
          texto="FEYD ES EL ARMA NUEVA DEL BARÓN")

    # P22 · La monta del gusano abre un clip oficial con sonido.
    _audio_clip(S, "c-gusano-monta", "PAUL MONTA EL GUSANO · ESCENA CON SONIDO")
    _broll(S, "los Fremen celebran", "b-p22-domina-gusano", "PODER DEL DESIERTO")
    _broll(S, "Chani queda impresionada", "b-p22-chanistilgar", "CHANI Y STILGAR LO VEN")
    _broll(S, "una prueba de que Paul", "b-p22-gusano-horizonte", "EL GUSANO AVANZA")

    # P23 · Incursiones: Paul y Chani ya son parte del pueblo.
    _broll(S, "se enamoran mientras participan", "b-p23-incursion-fremen", "UNA LUCHA POR SU HOGAR")
    _escena(S, "cosechadoras de especia", "especia", "fundido",
            reveal=[("4", "incursiones contra las cosechadoras")], kick="INCURSIONES FREMEN")
    _broll(S, "una emboscada y otra", "b-p23-paul-cohete", "EL ATAQUE SE COORDINA")
    _broll(S, "Hablan de Caladan", "b-p23-discusion-paul-chani", "UNA VIDA QUE QUIZÁ NO CONSERVEN")
    _broll(S, "una familia noble huyendo", "b-p23-victoria", "LOS FREMEN RESISTEN")
    S.add("cita", S.w("hablan de Caladan"), "deslizar", texto="Hablan de Caladan, de lluvia y de una vida que quizá no podrán conservar.", autor="PAUL Y CHANI")

    # P24 · Gurney revela dónde está el arsenal Atreides.
    _escena(S, "se reencuentra con Gurney", "casas", "corte",
            reveal=[("3", "Casa Atreides")], kick="EL LEGADO ATREIDES")
    S.add("dato", S.w("dónde está el arsenal atómico"), "zoom", dato="EL ARSENAL ATREIDES",
          texto="GURNEY CONOCE SU UBICACIÓN; PAUL AÚN NO QUIERE USARLO")
    S.add("cita", S.w("la guerra que teme"), "fundido",
          texto="Cada paso hacia la profecía lo acerca a la guerra que teme.", autor="PAUL ATREIDES")
    _punctuate(S, ["b-p18-chani-duda", "b-p19-carrera-duna", "b-p21-feyd-ataque",
                   "b-p22-domina-gusano", "b-p23-incursion-fremen", "b-p23-paul-cohete"])


def acto_4(S):
    S.add("acto", S.w("Jessica marcha al sur"), "telon", num="IV",
          titulo="El punto sin regreso", sub="EL NORTE YA NO ES SEGURO")
    # P25 · Jessica marcha al sur mientras Paul se queda al norte.
    S.add("mapa", S.w("al sur"), "zoom", titulo="NORTE → SUR · ARRAKIS",
          lugares=[("NORTE", 365, 560, S.w("Paul se queda en el norte")),
                   ("SUR", 1182, 516, S.w("Jessica marcha al sur")),
                   ("SIETCH TABR", 1430, 500, S.w("los Fremen"))],
          ruta=[(0, 1, S.w("marcha al sur")), (1, 2, S.w("profecía"))])
    _escena(S, "el líder de la guerra", "sur", "deslizar",
            reveal=[("4", "la guerra que vio en sus sueños")], kick="NORTE O SUR")

    # P26 · Feyd toma el mando y cae Sietch Tabr.
    _broll(S, "el barón se cansa", "b-p26-feyd-arena", "EL BARÓN CAMBIA DE HEREDERO")
    _broll(S, "le entrega el mando a Feyd", "b-p26-feyd-victoria", "FEYD TOMA EL MANDO")
    _escena(S, "destruye el refugio", "sietch-destruido", "zoom",
            reveal=[("3", "el barón se cansa"), ("4", "destruye el refugio"),
                    ("5", "la comunidad que protegía a Paul desaparece")], kick="SIETCH TABR CAE")
    _escena(S, "Shishakli muere resistiendo", "sietch-destruido", "fundido",
            reveal=[("5", "Shishakli muere resistiendo")], kick="LOS SOBREVIVIENTES HUYEN")
    S.add("dato", S.w("la comunidad que protegía a Paul desaparece"), "fundido",
          dato="LA ÚLTIMA EXCUSA DESAPARECE", texto="LOS SOBREVIVIENTES HUYEN AL SUR")

    # P27 · Paul toma el Agua de Vida.
    _escena(S, "decide beber el Agua de Vida", "agua-de-vida", "zoom",
            reveal=[("5", "decide beber el Agua de Vida")], kick="AGUA DE VIDA")
    S.add("dato", S.w("El veneno lo deja en coma"), "corte", dato="UN VENENO TRANSFORMADO",
          texto="EL RITUAL LO DEJA EN COMA")
    S.add("dato", S.w("solo sus lágrimas pueden despertarlo"), "zoom", dato="CHANI LO DESPIERTA",
          texto="EL AMOR DE CHANI LO DEVUELVE A LA VIDA")

    # P28 · El despertar revela el parentesco entre Paul y el barón.
    _escena(S, "Paul despierta con una visión más clara", "alia", "fundido",
            reveal=[("3", "Despierta con una visión")], kick="MEMORIAS Y LINAJES")
    S.add("dato", S.w("Jessica es hija del barón Harkonnen"), "zoom",
          dato="PAUL ES NIETO DEL BARÓN", texto="JESSICA ES HIJA DE VLADIMIR HARKONNEN", sello="CONFIRMADO")
    S.add("dato", S.w("El secreto une dentro de Paul"), "corte", dato="DOS LINAJES EN PAUL",
          texto="ATREIDES Y HARKONNEN EN LA MISMA SANGRE", sello="CONFIRMADO")


    # P29 · Paul se declara Lisan al-Gaib ante la multitud.
    _broll(S, "Ante los líderes del sur", "b-p29-proclamacion", "LA PROCLAMACIÓN")
    _audio_clip(S, "c-lisan-al-gaib", "LISAN AL-GAIB · ESCENA CON SONIDO")
    _broll(S, "demuestra que puede reconocer sus dudas", "b-p29-voz-lider", "LA VOZ DE PAUL")
    _broll(S, "La multitud lo aclama", "b-p29-multitud", "LA MULTITUD RESPONDE")
    _escena(S, "Chani no", "sur", "fundido",
            reveal=[("3", "Ante los líderes del sur"), ("4", "la multitud lo aclama"),
                    ("5", "Chani no")],
            kick="UNA ESPERANZA", l1="¿O UNA HERRAMIENTA DE PODER?")

    # P30 · Llegada de Shaddam, Irulan, Mohiam y Sardaukar.
    _escena(S, "Shaddam llega a Arrakis", "emperador", "zoom",
            reveal=[("4", "los Sardaukar")], kick="LLEGA EL EMPERADOR")
    _punctuate(S, ["b-p26-feyd-arena", "b-p26-feyd-victoria", "b-p29-proclamacion",
                   "b-p29-voz-lider", "b-p29-multitud"])



def cierre(S):
    S.add("acto", S.w("Los Fremen usan las armas atómicas"), "telon", num="V",
          titulo="El trono cuesta una guerra", sub="EL PRECIO DEL PODER")
    # P31 · Brecha en el Muro Escudo y asalto de los Fremen.
    _broll(S, "Los Fremen usan las armas atómicas", "b-p31-carga-fremen", "EL ATAQUE COMIENZA")
    _broll(S, "abrir una brecha", "b-p31-gusanos-muro", "EL MURO ESCUDO CEDE")
    _escena(S, "Muro Escudo", "muro-escudo", "zoom",
            reveal=[("4", "Montados sobre gusanos")], kick="UNA BRECHA EN LA DEFENSA")
    _broll(S, "atraviesan la defensa", "b-p31-ciudad-ataque", "LOS FREMEN ENTRAN")
    _broll(S, "la batalla que Paul quiso evitar", "b-p31-piramide-explota", "LA GUERRA YA ESTÁ EN MARCHA")

    # P32 · Paul reclama el trono; su duelo con Feyd cierra la decisión política.
    _broll(S, "Paul llega a la sala imperial", "b-p32-barón-muere", "EL BARÓN CAE")
    _audio_clip(S, "c-duelo-feyd", "PAUL Y FEYD · ESCENA CON SONIDO")
    _broll(S, "Feyd-Rautha se ofrece como campeón", "b-p32-duelo-inicio", "EL DUELO POR EL TRONO")
    _broll(S, "Irulan acepta el matrimonio", "b-p32-duelo-continuacion", "UNA ALIANZA IMPERIAL")
    _broll(S, "Paul vence", "b-p32-duelo-final", "EL DUELO TERMINA")
    S.add("dato", S.w("que su padre siga con vida"), "corte", dato="EL EMPERADOR SOBREVIVE",
          texto="IRULAN ACEPTA EL MATRIMONIO CON UNA CONDICIÓN")

    # P33 · Las Grandes Casas rechazan a Paul y él ordena el ataque.
    _escena(S, "Las Grandes Casas rechazan", "guerra-santa", "fundido",
            reveal=[("3", "orden de atacar sus naves")], kick="LAS GRANDES CASAS DICEN NO")
    S.add("dato", S.w("da la orden de atacar sus naves"), "zoom", dato="LA GUERRA SANTA COMIENZA",
          texto="LA VISIÓN DE PAUL DEJA DE SER UNA ADVERTENCIA")
    _escena(S, "la guerra santa que vio al tocar la especia", "guerra-santa", "fundido",
            reveal=[("4", "la guerra santa que vio al tocar la especia")], kick="LA VISIÓN SE VUELVE REAL")

    # P34 · Chani se marcha sin inclinarse ante Paul.
    _escena(S, "Chani se niega a inclinarse", "chani-se-va", "deslizar",
            reveal=[("3", "Chani se niega a inclinarse"), ("4", "se marcha sola"),
                    ("5", "sobre un gusano")], kick="CHANI SE MARCHA")
    _escena(S, "gana una guerra y deja atrás", "trono-vacio", "fundido",
            reveal=[("3", "El emperador consigue el trono"), ("4", "pierde la confianza"),
                    ("5", "el último lazo")], kick="GANA EL TRONO", l1="PIERDE EL ÚLTIMO LAZO")

    # P35 · Datos confirmados de Dune: Parte Tres.
    S.add("foto", S.w("diecisiete años después"), "zoom", img="p-paul-alt", pos="50% 35%", kb="in",
          kick="DUNE · PARTE TRES", l1="17 AÑOS DESPUÉS", sello="CONFIRMADO")
    S.add("dato", S.w("diecisiete años después"), "deslizar", dato="17 AÑOS",
          texto="EL SALTO OFICIAL DESPUÉS DE PARTE DOS", sello="CONFIRMADO")
    S.add("linea", S.w("la sinopsis oficial presenta a Paul"), "fundido", titulo="EL SALTO DE LA SAGA",
          marcas=[("PARTE DOS", S.w("después de Parte Dos")),
                  ("PARTE TRES", S.w("diecisiete años después"))])
    S.add("dato", S.w("coloca a Chani en el centro"), "corte", dato="CHANI EN EL CENTRO",
          texto="EL REGRESO DE PAUL Y CHANI MARCA EL NUEVO CAPÍTULO", sello="CONFIRMADO")

    # P36 · Reparto confirmado, con retratos de prensa ya registrados.
    S.add("foto", S.w("Jason Momoa vuelve"), "corte", img="p-duncan", kb="in", kick="JASON MOMOA REGRESA", sello="CONFIRMADO")
    S.add("dato", S.w("ahora su personaje se llama Hayt"), "zoom", dato="DUNCAN REGRESA COMO HAYT",
          texto="JASON MOMOA INTERPRETA A HAYT", sello="CONFIRMADO")
    S.add("dato", S.w("Robert Pattinson como Scytale"), "fundido", dato="ROBERT PATTINSON",
          texto="SE SUMA COMO SCYTALE", sello="CONFIRMADO")
    S.add("dato", S.w("Paul y Chani tendrán gemelos"), "corte", dato="LOS GEMELOS",
          texto="LETO SEGUNDO Y GHANIMA", sello="CONFIRMADO")
    _escena(S, "Anya Taylor-Joy regresa como Alia", "alia", "zoom",
            reveal=[("3", "Alia, ya adulta")], kick="ALIA · YA ADULTA", sello="CONFIRMADO")
    S.add("dato", S.w("adapta El Mesías de Dune"), "corte", dato="DOCE → DIECISIETE AÑOS",
          texto="LA PELÍCULA AMPLÍA EL SALTO DE LA NOVELA", sello="CONFIRMADO")
    S.add("dato", S.w("el salto es de doce años"), "deslizar", dato="LA NOVELA SALTA 12 AÑOS",
          texto="LA PELÍCULA LO AMPLÍA A 17", sello="CONFIRMADO")

    # P37 · Regresa el gusano y la pregunta queda abierta; última imagen: Chani.
    _broll(S, "La pregunta que queda", "b-p22-gusano-horizonte", "VOLVER AL INICIO")
    _escena(S, "¿eligió su destino o la profecía lo empujó?", "chani-se-va", "zoom",
            reveal=[("5", "¿eligió su destino")], kick="¿QUIÉN ORDENÓ LA GUERRA?",
            l1="¿PAUL ELIGIÓ SU DESTINO O LO EMPUJÓ LA PROFECÍA?")
    _punctuate(S, ["b-p31-carga-fremen", "b-p31-ciudad-ataque", "b-p32-duelo-final",
                   "b-p37-pareja-dunas", "b-p22-chanistilgar", "b-p31-gusanos-muro"])
