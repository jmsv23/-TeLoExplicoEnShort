# Miniaturas y portadas

## Reglas visuales

- **3-5 palabras** grandes. Se tienen que leer en una miniatura de 168 px de ancho.
- **Una sola cara protagonista**, con emoción visible, ocupando de ⅓ a ½ del cuadro.
- **Contraste:** texto claro sobre fondo oscuro o al revés. La palabra clave va con el acento del estilo.
- **Complementa al título**, nunca lo repite: plantea la duda o el dato que el título no dice.
- **Largo:** 1280×720, siempre A y B. Las variantes cambian el ángulo, no solo el color.
- **Short:** portada 1080×1920. El texto va en el tercio bajo, por encima de la zona de botones (y < 1650 px).
- Marca de agua del canal: la pone YouTube (`base/canal/identidad/marca-agua-youtube.png`). No se mete en la miniatura.

## Lo que dicen los datos del canal (CTR de largos, 12-nov → 10-dic-2026)

Fuente: export de Studio (`data/Contenido 2026-11-12_2026-12-10 …zip`), 17 largos. El API del portal no da CTR: para medir, pide el export de Studio.

| Ganó (CTR ≥ 3.7 %) | Perdió (CTR < 2.2 %) |
|---|---|
| Starfighter, variante B: Cade 2006 contra Kade 2027, «EL ÚLTIMO SKYWALKER» (5.25 %) | Starfighter, variante A: mirada de Kade + insignias + «ESCONDE UN SABLE» (perdió la prueba) |
| James Bond: Pattinson grande, «¿ESTÁ A LA ALTURA?» y fila de los 6 Bonds (4.72 %) | Spider-Verse 3: dos caras animadas + insignia + «EL TRATO» (1.64 %) |
| Tráiler final: Doom grande, «TRÁILER FINAL FILTRADO» (3.69 %) | 10 teorías: Doom oscuro + 2 insignias + «10 TEORÍAS LOCAS» (0.77 %) |
| | Brand New Day: Strange + insignias + «¿ÉL ES EL SIGUIENTE?» (1.73 %) |
| | TV spots: Steve + insignias + «LOS SPOTS LO CONFIRMAN…» (2.16 %) |

### Reglas que salen de ahí

1. **Una cara famosa, grande y nítida.** Un actor que se reconoce al instante (Gosling, Pattinson, RDJ, Tobey). Una caricatura o un personaje animado no tiene el mismo efecto.
2. **El texto lleva un sustantivo que se entiende solo:** SKYWALKER, JAMES BOND, TRÁILER FILTRADO, TOBEY, TONY STARK.
   - Nada de pronombres ni frases cortadas: «EL TRATO», «¿ÉL ES EL SIGUIENTE?», «LO CONFIRMAN…» y «SU PAPEL SE FILTRÓ» no dicen de qué trata el video.
   - Un misterio funciona solo si quien lo ve ya sabe de qué se habla.
3. **Una tensión clara:** un versus (antes contra ahora, actor contra personaje), una pregunta de sí o no, o un debate («¿está a la altura?»).
4. **Sin insignias circulares.** A 168 px son puntos que nadie reconoce. Si hacen falta varias caras, que sea una fila de caras chicas que se lea como lista (los 6 Bonds).
5. **Contraste alto.** Nada de oscuro sobre oscuro (la máscara de Doom sobre fondo negro).
6. **Cansancio de tema:** el CTR de los largos de Doomsday bajó de 3.7 % a 0.8 % en tres semanas, con 9 de 17 miniaturas iguales (máscara de Doom + logo). Si el canal lleva varios videos del mismo tema, la miniatura nueva tiene que verse distinta: otra cara famosa, otro color, sin la máscara de Doom.
7. **La promesa se cumple pronto.** Si la miniatura vende una parte del video, pon su capítulo al inicio de la descripción («Lo de Tobey, en 4:14»).

### Pruebas A/B y rescates

- **Solo 2 variantes**, y las dos tienen que poder ganar solas. Una variante floja se lleva un tercio de las impresiones del arranque.
- **Prueba la miniatura y deja el título fijo.** Los largos chicos (menos de ~5 mil impresiones en la primera semana) no llegan a una conclusión: súbelos con una sola variante.
- **Revisa a las 48 h.** Si el CTR va abajo de ~2 %, cambia el paquete a mano (título y miniatura nuevos, con estas reglas). Starfighter pasó de 335 vistas por día a 6 mil después del cambio.

## Cómo se arman (base → estilo → video)

1. **Base:** estas reglas y los layouts genéricos del motor (`motor/miniaturas.py`):
   - `hero`: foto a la derecha, texto a la izquierda, fila opcional de caras;
   - `versus`: dos fotos con etiqueta y frase abajo;
   - `portada`: Short, foto arriba y texto abajo.
2. **Estilo:** `estilos/<slug>/miniatura.css` da la piel de las clases. Un estilo puede agregar layouts propios en `estilos/<slug>/miniaturas.py`.
3. **Video:** `miniaturas.json` con los datos de cada miniatura (ejemplo: `miniaturas.ejemplo.json`).
   - Para una composición que ningún layout cubre: `{"id": …, "pieza": …, "html": "miniaturas/x.html"}` con el `<body>` a mano. Usa las clases del estilo y `{IMG}` para la carpeta de imágenes.

`./tl miniaturas <video>` → `entrega/<id>.png`. Antes de entregar, mira las miniaturas juntas a tamaño de feed.
