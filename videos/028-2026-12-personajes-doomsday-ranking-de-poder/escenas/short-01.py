"""Short 01 · Thor fuera del top 3 (estilo «ranking», 9:16). Cambio cada ≤1.5 s; el final regresa al inicio (bucle)."""


def short(S):
    w = S.w
    t0 = w("Thor fuera del top")
    S.add("titulo", t0, "corte", l1="¿THOR FUERA", l2="DEL TOP 3?", u="TOP 3", col="S", t1=t0, t2=t0 + 0.4,
          recs=[("thor-recorte", t0)])
    S.add("hazana", w("Mira lo que le hizo"), "latigo", img="doom-mascara", kick="EL PRIMER CLIP OFICIAL",
          titulo="MIRA LO QUE LE HIZO", u="HIZO", sello="CONFIRMADO", tsello=w("le hizo Doom"))
    b = S.clip_beat("doom-thor-gma")
    S.add("clip", b["start"] - 0.3, "corte", clip="doom-thor-gma", kick="CLIP OFICIAL", titulo="DOOM VS. THOR", u="THOR")
    S.add("hazana", min(w("Thor le lanza un rayo"), b["end"]), "latigo", img="thor-dorado", titulo="EL RAYO DE THOR", u="RAYO", tt=w("un rayo"))
    S.add("hazana", w("Doom lo absorbe"), "latigo", img="doom-detiene-stormbreaker", titulo="LO ABSORBE", u="ABSORBE",
          tt=w("lo absorbe"), sub="Lo envuelve en magia y lo levanta como si nada.", ts=w("lo envuelve"))
    S.add("hazana", w("Y en el primer tráiler"), "latigo", img="doom-detiene-stormbreaker", pos="50% 40%", kick="PRIMER TRÁILER",
          titulo="EL HACHA, CON UNA MANO", u="UNA MANO", tt=w("detenido el hacha"), sello="CONFIRMADO", tsello=w("primer tráiler") + 0.3)
    t = w("Por eso en mi ranking")
    S.add("ficha", t, "desliza", img="thor-recorte", nombre="THOR", u="THOR", alias="RANKING DE PODER", tier="S",
          ttier=w("Thor queda cuarto"), etq=("04", "THOR"),
          barras=[("FUERZA", 10, t + 0.6), ("PODER", 10, t + 0.9), ("COMBATE", 9, t + 1.2)],
          sello="LECTURA", tsello=w("queda cuarto") + 0.3)
    S.add("titulo", w("Arriba hay tres"), "latigo", l1="ARRIBA HAY TRES", l2="Y UNO ES DOOM", u="DOOM", col="S", fs2=130, rh=1000,
          t1=w("Arriba hay tres"), t2=w("y uno es Doom"), recs=[("doom-recorte", w("y uno es Doom"))])
    S.add("titulo", w("Quiénes son los otros"), "crece", l1="¿Y LOS OTROS", l2="DOS?", u="DOS", col="S", t1=w("Quiénes son"),
          t2=w("los otros dos"))
    S.add("hazana", w("Una pista"), "latigo", img="thor-stormbreaker-thanos", kick="UNA PISTA", titulo="NINGUNO NECESITA UN HACHA",
          u="HACHA", tt=w("ninguno necesita"), x=True, tx=w("un hacha"))
    t1 = w("Por eso Thor está fuera")
    S.add("titulo", t1, "corte", l1="¿THOR FUERA", l2="DEL TOP 3?", u="TOP 3", col="S", t1=t1, t2=t1 + 0.4,
          recs=[("thor-recorte", t1)])
