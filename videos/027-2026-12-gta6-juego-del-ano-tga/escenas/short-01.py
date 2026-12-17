"""Short 9:16 · GTA 6 gana el GOTY en The Game Awards 2026. Una sección (s1). Cambio de plano cada ~1-1.5 s.
Cierra en bucle: «Hasta anoche…» → «Rockstar nunca había ganado el Juego del Año».
"""


def s1(S):
    w = S.w
    # HOOK: escena reconocible en movimiento desde el cuadro 0, promesa en grande
    S.add("foto", 0.0, "corte", img="vi-keyart", pos="62% 50%", kb="in", kick="THE GAME AWARDS 2026", tk=0.0,
          titulo="¡SU PRIMER GOTY!", tt=0.0, fst=120)
    S.add("panel", w("el Juego del Año"), "flash", video="goty-escenario", kick="ROCKSTAR · 0 GOTY HASTA AHORA",
          titulo="GAME OF THE YEAR", tt=w("el Juego del Año") + 0.2)
    S.add("foto", w("Anoche"), "latigo", video="goty-festejo", pos="65% 50%", kb="in", kick="CONFIRMADO · 10 DIC 2026",
          cuenta=False, dato=("", "8", " DE 9", "premios en una noche", w("Anoche") + 0.2))
    # los premios, uno por palabra
    S.add("lista", w("Dirección"), "panel", kick="GOTY · Y ADEMÁS", fsi=100, fsn=130, gap=46, items=[
        ("DIRECCIÓN", "", w("Dirección"), "★"), ("NARRATIVA", "", w("narrativa"), "★"),
        ("MÚSICA", "", w("música"), "★"), ("AUDIO", "", w("audio"), "★"),
        ("VOTO DEL PÚBLICO", "Players' Voice", w("voto del público"), "★")])
    S.add("foto", w("Mejor Actuación"), "latigo", video="manni-butaca", pos="33% 50%", kb="in", kick="MEJOR ACTUACIÓN",
          titulo="MANNI L. PEREZ", tt=w("Mejor Actuación") + 0.2, fst=130)
    S.add("panel", w("para Lucía"), "flash", video="manni-trofeo", kick="CONFIRMADO · OVACIÓN DE PIE",
          titulo="ELLA ES LUCIA", tt=w("Lucía"), fst=140)
    # bucle abierto
    S.add("titulo", w("Pero hay un récord"), "flash", kick="PERO…", l1="HAY UN RÉCORD QUE", l2="NO PUDO ROMPER",
          t1=w("Pero hay un récord"), t2=w("no pudo romper"))
    # el único que perdió
    S.add("dato", w("Solo perdió uno"), "latigo", kick="EL ÚNICO QUE PERDIÓ", num="1", label="de 9 nominaciones",
          tn=w("perdió uno"), img="vi-cover")
    S.add("panel", w("dirección de arte"), "panel", img="zelda-oot-remake-keyart", pos="35% 40%",
          kick="DIRECCIÓN DE ARTE", titulo="GANÓ ZELDA", tt=w("contra Zelda"), sub="Ocarina of Time (remake)", ts=w("contra Zelda") + 0.3)
    # el récord que sí rompió
    S.add("panel", w("Con sus dos premios"), "panel", img="vi-keyart", kick="JUEGO MÁS ESPERADO", titulo="2024 + 2025",
          tt=w("Juego más esperado"))
    S.add("dato", w("suma diez"), "flash", kick="CONFIRMADO · RÉCORD DE LA GALA", num="10", label="premios en la historia de TGA",
          tn=w("diez"), tl=w("la historia"), video="goty-trofeo", pos="80% 50%")
    # el que no rompió
    S.add("foto", w("Pero en una sola noche"), "latigo", img="clair-obscur-keyart", kb="in", kick="RÉCORD DE UNA SOLA NOCHE",
          titulo="CLAIR OBSCUR", tt=w("Clair Obscur"))
    S.add("versus", w("sigue arriba"), "flash", kick="CONFIRMADO · EN UNA NOCHE",
          a=("9", "CLAIR OBSCUR · 2025", w("nueve")), b=("8", "GTA VI · 2026", w("sigue arriba") + 0.1, "mal"))
    # debate
    S.add("titulo", w("Merecido o exagerado"), "crece", kick="TE LEO EN LOS COMENTARIOS", l1="¿MERECIDO O", l2="EXAGERADO?",
          t1=w("Merecido"), t2=w("exagerado"))
    # la revancha de Red Dead 2 → bucle
    S.add("galeria", w("En dos mil dieciocho"), "panel", kick="THE GAME AWARDS 2018", destaca=1, pw=470, y0=480, items=[
        ("rdr2-portada", "PERDIÓ", w("Red Dead Redemption")), ("gow2018-portada", "GOTY 2018", w("God of War"))])
    S.add("foto", w("Hasta anoche"), "flash", video="goty-trofeo", pos="68% 50%", kb="in")
