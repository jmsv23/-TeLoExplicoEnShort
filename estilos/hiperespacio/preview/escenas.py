def prueba(S):
    w = S.w
    S.add("dato", w("Ciento"), "corte", num="126", suf=" M", kick="RÉCORD · 24 HORAS", label="vistas en un solo día",
          tn=w("Ciento"), tl=w("vistas"), sello="CONFIRMADO", tsello=w("solo día"))
    S.add("ranking", w("Superó"), "salto", kick="TRÁILERS MÁS VISTOS · 24 H",
          items=[("Starfighter", 126, "126 M", w("Superó"), True), ("The Last Jedi", 120, "120 M", w("Last Jedi"), False),
                 ("The Mandalorian", 119, "119 M", w("Mandalorian"), False)])
    S.add("ficha", w("Su protagonista"), "barrido", img="astronauta", kick="PILOTO · 40 DBY", nombre="UN PILOTO",
          apellido="SIN PASADO", tn=w("piloto"), datos=[("ERA", "40 DBY", w("pasado")), ("NAVE", "G-17", w("secreto"))])
    S.add("versus", w("Mejor"), "latigo", kick="¿QUIÉN VUELA MEJOR?", a=("astronauta", "EL NUEVO", w("Mejor")),
          b=("astronauta-2", "EL ORIGINAL", w("contrabandista")), filas=[("OFICIO", "Ladrón", "Contrabandista", w("original"))])
    S.add("foto", w("Y si"), "salto", img="nebulosa-carina", kb="in", hud="SEÑAL · DESCONOCIDA", l2="¿SKYWALKER?",
          t2=w("Skywalker"), sello="TEORÍA", tsello=w("en realidad"))
