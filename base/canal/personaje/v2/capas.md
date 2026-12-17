# El Anónimo v2 — capas y pivotes

Cada carpeta de paleta contiene capas PNG de 1024×1024 RGBA: `fondo.png`, `cabeza.png`, `cuerpo.png`, `signo.png` y `signo-pico.png`.

## Orden de composición

`fondo < cabeza < cuerpo < signo`. La cabeza se prolonga bajo la zona superior del torso y cuello; el cuerpo va encima y oculta la junta. El solape permite mover la cabeza con ±5° y ±10 px sin abrir el borde del cuello.

## Pivotes

- Cabeza: `(512, 625)` px, base central del cuello alto.
- Signo: `(507, 475)` px, centro aproximado del glifo.

Las máscaras se segmentaron del arte de B-pose1 y se recolorearon por luminancia para conservar el grano de impresión. La cara queda lisa y clara; el aro y el forro toman el color de acento de cada paleta. `hoja.png` usa dos fotogramas extraídos de renders locales y una celda crema `#F3E9D8`. `movimiento.gif` dura 3 s, 25 fps y muestra la paleta cian.

La capa de cuerpo excluye la zona facial para evitar que el signo quede duplicado encima de la máscara. En el GIF, el signo sigue la inclinación y el desplazamiento de la cabeza y además tiene su giro/escala propios.
