def inicio(S):
    w=S.w
    S.add("acto",0,"corte",num="I",titulo="ARRAKIS",sub="Un mundo que no perdona")
    S.add("mapa",w("Arrakis"),"fundido",titulo="CALADAN → ARRAKIS",lugares=[("CALADAN",12,55,w("dejan Caladan")),("ARRAKEEN",48,40,w("hogar")),("SIETCH TABR",76,58,w("valiosa"))],ruta=[(0,1,w("Arrakis")),(1,2,w("hogar"))])
    S.add("personaje",w("Paul se acerca"),"deslizar",img="dune-paul-solo",nombre="PAUL ATREIDES",rol="HEREDERO · FREMEN",casa="ATREIDES",pos="50% 28%",t_nombre=w("Paul"))
    S.add("dato",w("aprende a escuchar"),"fundido",dato="ESCUCHAR LA ARENA",texto="La primera regla del desierto",sello="CONFIRMADO")
    S.add("escena",w("monta su primer gusano"),"telon",svg="gusano",cam="in",revela=[("5",w("gusano"))],kick="DUNE · PARTE UNO",l1="EL PRIMER GUSANO",sello="CONFIRMADO")
    S.add("escena",w("ornitópteros"),"zoom",svg="ornitoptero",cam="der",revela=[("4",w("ornitópteros"))],kick="VUELO SOBRE ARRAKIS")
    S.add("escena",w("desde la cresta"),"telon",svg="fremen",cam="out",revela=[("4",w("cresta"))],kick="PUEBLO SOBRE LA CRESTA")
