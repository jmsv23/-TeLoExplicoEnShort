"""Short vertical: una idea, arranque en movimiento y cierre en bucle."""
from largo import _broll, _punctuate, reset_usos, VECINOS, VETADOS


def short(S):
    reset_usos()
    VETADOS.add("b-p01-paul-batalla")  # desierto casi blanco: en vertical se ve vacío
    VECINOS[S.id] = ["tf-paul-retrato", "tf-paul-chani-close", "tf-fremen-ejercito", "tf-explosiones", "tf-gusano-boca",
                     "tf-chani-close", "tf-paul-luz", "tf-ataque", "tf-pareja-atardecer", "tf-feyd-retrato",
                     "tf-irulan", "tf-guerrero", "tf-fremen-estandarte", "tf-ornitopteros"]
    # El primer fotograma ya es un clip real en movimiento, sin entrada animada.
    _broll(S, "Paul vio la guerra santa", "b-p01-explosion", "¿ÉL LA ORDENÓ?", "corte", at=0, hook="¿ÉL LA ORDENÓ?")
    _broll(S, "Al final, él la ordena", "tf-paul-explosion", "LA ORDENÓ", "corte")
    _broll(S, "en sus sueños", "b-p04-chani-vision", "UNA VISIÓN", "corte")
    _broll(S, "la guerra santa", "tf-explosiones", "GUERRA SANTA", "corte")

    _broll(S, "La visión empieza", "b-p02-chani-arrakis", "ARRAKIS", "corte")
    _broll(S, "la especia lo toca", "b-p08-cosechadora", "LA ESPECIA", "corte")
    _broll(S, "Chani, guerrera Fremen", "b-p02-incursion-pareja", "CHANI FREMEN", "corte")
    _broll(S, "no necesitan un mesías", "b-p02-reaccion-chani", "NO UN MESÍAS", "corte")
    _broll(S, "Paul promete luchar a su lado", "b-p19-carrera-duna", "LUCHA A SU LADO", "corte")
    _broll(S, "aprende sus costumbres", "b-p19-carrera-duna", "RITMO FREMEN", "corte")
    _broll(S, "costumbres", "b-p19-gusano-emerge", "EL RITMO ARENA", "corte")

    _broll(S, "tras la caída de Sietch Tabr", "b-p26-feyd-victoria", "SIETCH CAE", "corte")
    _broll(S, "bebe el Agua de Vida", "b-p29-voz-lider", "AGUA DE VIDA", "corte")
    _broll(S, "se declara Lisan al-Gaib", "b-p29-proclamacion", "EL PROFETA", "corte")
    _broll(S, "desafía al emperador Shaddam", "b-p29-voz-lider", "DESAFÍA AL IMPERIO", "corte")
    _broll(S, "Las Grandes Casas rechazan", "b-p31-gusanos-muro", "LAS CASAS DICEN NO", "corte")
    _broll(S, "ordena el ataque", "b-p31-ciudad-ataque", "ORDENA EL ATAQUE", "corte")
    _broll(S, "la guerra santa", "b-p31-piramide-explota", "GUERRA SANTA", "corte")

    _broll(S, "Chani se niega a inclinarse", "b-p37-pareja-dunas", "CHANI SE NIEGA", "corte")
    _broll(S, "se marcha", "b-p22-gusano-horizonte", "EL TRONO", "corte")
    S.add("dato", S.w("diecisiete años después"), "corte", dato="17 AÑOS",
          texto="DUNE: PARTE TRES · CONFIRMADO", sello="CONFIRMADO")
    _broll(S, "Chani está en el centro", "b-p37-pareja-dunas", "CHANI AL CENTRO", "corte")
    _broll(S, "¿quién ordenó la guerra santa", "b-p01-grito-fremen", "¿QUIÉN ORDENÓ?", "corte")
    _punctuate(S, ["b-p02-chani-arrakis", "b-p08-cosechadora",
                   "b-p18-chani-duda", "b-p19-gusano-emerge", "b-p26-feyd-victoria",
                   "b-p29-proclamacion", "b-p31-piramide-explota", "b-p37-pareja-dunas"],
               step=.7, limit=1.5)
