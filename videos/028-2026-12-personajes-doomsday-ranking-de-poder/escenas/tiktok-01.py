"""TikTok 01 · Lo que Marvel enseñó en CCXP (solo TikTok, estilo «ranking», 9:16).
Narra escena por escena el metraje de CCXP (FILTRACIÓN) y luego pasa completo el clip oficial de GMA (CONFIRMADO)."""


def tiktok(S):
    w = S.w
    t0 = w("Marvel enseñó cinco minutos")
    S.add("titulo", t0, "corte", kick="CCXP · SÃO PAULO", l1="5 MINUTOS DE DOOMSDAY", l2="QUE NO PUBLICARON", u="NO PUBLICARON",
          col="S", t1=t0, t2=t0 + 0.6, recs=[("doom-recorte", t0 + 0.2)])
    t = w("Esto es todo lo que")
    S.add("columnas", t, "latigo", kick="TODO LO QUE SE VIO", llenar=True,
          items=[("steve-recorte", "STEVE", "STEVE", t), ("thor-recorte", "THOR", "THOR", t + 0.25),
                 ("doom-recorte", "DOOM", "DOOM", t + 0.5), ("gambito-recorte", "GÁMBITO", "GÁMBITO", t + 0.75)])

    # escena 1: la torre
    S.add("hazana", w("Primero Steve Rogers"), "latigo", img="steve-barba", kick="ESCENA 1", titulo="STEVE LLEGA A LA TORRE",
          u="TORRE", sub="Con los Cuatro Fantásticos.", ts=w("con los Cuatro"), sello="FILTRACIÓN", tsello=w("Steve Rogers llega"))
    t = w("a la nueva torre")
    S.add("columnas", t, "desliza", kick="LA NUEVA TORRE DE LOS VENGADORES", llenar=True,
          items=[("reed-recorte", "REED", "REED", t), ("sue-recorte", "SUE", "SUE", t + 0.2),
                 ("antorcha-recorte", "JOHNNY", "JOHNNY", t + 0.4), ("la-cosa-recorte", "BEN", "BEN", t + 0.6)])
    t = w("les pide a todos")
    S.add("titulo", t, "crece", l1="«CONFÍEN", l2="EN ELLOS»", u="ELLOS", col="A", t1=t, t2=w("que confíen"),
          recs=[("steve-recorte", t + 0.2)])

    # escena 2: el hacha y el martillo
    S.add("hazana", w("Luego Steve y Thor"), "latigo", img="steve-mjolnir-trailer", kick="ESCENA 2", titulo="EL HACHA Y EL MARTILLO",
          u="MARTILLO", sello="FILTRACIÓN", tsello=w("bromean con el hacha"))
    t = w("yo me quedo con")
    S.add("titulo", t, "corte", kick="STEVE", l1="«YO ME QUEDO", l2="CON EL HACHA»", u="HACHA", col="A", t1=t, t2=t + 0.4,
          recs=[("steve-recorte", t)])
    t = w("tal vez cuando seas")
    S.add("titulo", t, "corte", kick="THOR", l1="«TAL VEZ CUANDO", l2="SEAS MAYOR»", u="MAYOR", col="S", t1=t, t2=t + 0.4,
          recs=[("thor-recorte", t)])
    S.add("hazana", w("Y Thor carga Stormbreaker"), "latigo", img="thor-dorado", titulo="CARGA STORMBREAKER", u="STORMBREAKER",
          sub="Y llama al Mjolnir.", ts=w("y llama al"))

    # escena 3: el mundo de los X-Men
    S.add("hazana", w("Después en el mundo"), "latigo", img="magneto-dofp-centinelas", kick="ESCENA 3", titulo="EL MUNDO DE LOS X-MEN",
          u="X-MEN", sello="FILTRACIÓN", tsello=w("Thor se enfrenta"))
    t = w("Thor se enfrenta a Doom")
    S.add("titulo", t, "corte", l1="THOR", l2="CONTRA DOOM", u="DOOM", col="S", t1=t, t2=w("a Doom"),
          recs=[("thor-recorte", t), ("doom-recorte", w("a Doom"))])
    S.add("hazana", w("Doom absorbe su rayo"), "latigo", img="doom-detiene-stormbreaker", titulo="ABSORBE SU RAYO", u="RAYO",
          sub="Y lo envuelve en magia, como una serpiente.", ts=w("lo envuelve en magia"))
    S.add("hazana", w("Gámbito lo ataca"), "latigo", img="gambito-trailer", titulo="GÁMBITO ATACA", u="ATACA",
          x=True, tx=w("lo quita de en medio"), sub="Doom lo quita de en medio sin esfuerzo.", ts=w("lo quita de en medio"))
    S.add("hazana", w("Xavier intenta frenarlo"), "latigo", img="xavier", titulo="XAVIER, CON LA MENTE", u="MENTE",
          sub="Doom le regresa su propio poder.", ts=w("le regresa su propio"))

    # escena 4: los Centinelas
    S.add("hazana", w("Y el final"), "latigo", img="doom-centinelas", kick="EL FINAL", titulo="CONTRA LOS CENTINELAS", u="CENTINELAS",
          sub="Vengadores, X-Men y Cuatro Fantásticos.", ts=w("Vengadores X-Men"), sello="FILTRACIÓN", tsello=w("Centinelas de Doom"))
    t = w("Gámbito tumba uno")
    S.add("columnas", t, "desliza", kick="EL COMBATE FINAL", llenar=True,
          items=[("gambito-recorte", "GÁMBITO", "GÁMBITO", t), ("thor-recorte", "THOR", "THOR", w("Thor pelea")),
                 ("ciclope-recorte", "CÍCLOPE", "CÍCLOPE", w("y Cíclope"))])
    S.add("hazana", w("se quita el visor"), "latigo", img="rayo-ciclope", titulo="SIN EL VISOR", u="VISOR",
          sub="Y los barre a todos.", ts=w("los barre"))

    # cierre de la filtración → clip oficial
    S.add("hazana", w("Todo eso lo cuentan"), "latigo", img="incursion", kick="NADIE LO HA PUBLICADO", titulo="LO CUENTAN LOS ASISTENTES",
          u="ASISTENTES", sello="FILTRACIÓN", tsello=w("los que estuvieron"))
    t = w("Esto en cambio")
    S.add("titulo", t, "crece", l1="ESTO SÍ", l2="ES OFICIAL", u="OFICIAL", col="S", t1=t, t2=w("sí lo publicó"),
          recs=[("doom-recorte", t + 0.2)])
    b = S.clip_beat("gma-completo")
    S.add("clip", b["start"] - 0.3, "corte", clip="gma-completo", kick="CLIP OFICIAL · MARVEL / GMA", titulo="DOOM VS. THOR", u="THOR")

    S.add("revela", w("Ese es Doom"), "crece", img="doom-poster", nombre="DOCTOR DOOM", u="DOOM", n="1",
          trev=w("Ese es Doom") + 0.7, sello="LECTURA")
