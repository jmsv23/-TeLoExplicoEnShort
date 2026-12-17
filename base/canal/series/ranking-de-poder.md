# Sección «Ranking de poder» (desde el 4-dic-2026)

Es una sección fija del canal, junto a «Explicado / noticias» y los Shorts (ver `../LINEA-EDITORIAL.md` → «Secciones»). En `video.json` se marca con `"serie": "ranking-de-poder"`.

## La esencia (lo que no se negocia)

Cada video es un **catálogo**: todos los personajes de un universo o de un grupo, ordenados por poder del más débil al más poderoso, explicados con sus hazañas. **No es una noticia.** Debe servir igual hoy que dentro de seis meses.

- **Una lista de muchos personajes, nunca un perfil.** El perfil de un personaje va como Short y apunta al ranking.
- **Las hazañas salen de los cómics y de la pantalla.** Así el video no depende de lo que muestre una película que aún no se estrena.
- **Provoca debate.** Todo mundo tiene su propio orden, y los comentarios son la señal que más le falta al canal.
- **Siempre el mismo look y la misma etiqueta.** Una serie se reconoce cuando es siempre lo mismo.

## La inspiración: Marvel con Tony (@marvelcontony)

Medido el 4-dic-2026 con datos públicos (channel-insights → `public`). La copia completa está en `~/.cache/channel-insights/2026-12-04/bench-MarvelconTony.md`.

**El canal:**
- Nació el 24-mar-2026. En 8 meses tiene 63 videos, **todos largos** de 15–17 min, a un ritmo fijo de 2 por semana (martes y viernes).
- Tiene 35,100 suscriptores y 20.5 M de vistas. La **mediana es de 217,866 vistas por video**, unas 580 vistas por suscriptor: su público llega por sugeridos y exploración, no por suscripción.

**Lo que aprendimos de él:**
1. **Catálogos que no caducan.** «Todos los sueros de súper soldado» tiene 1.3 M, «Cada armadura de Iron Man» 1.3 M y «Todas las escenas post créditos» 733 mil. Videos de julio todavía hacen miles de vistas al día.
2. **Los rankings de poder son su mejor formato.** «Los 10 personajes más ROTOS de Marvel» tiene **2.7 M**. Le siguen «Miembros más rotos de cada equipo» (452 mil), «Las 34 entidades cósmicas más rotas» (422 mil) y «Los 10 villanos más rotos» (363 mil). En España, «roto» quiere decir «muy poderoso».
3. **La lista le gana al perfil, incluso a él.** «El origen de Doctor Doom» sacó 22 mil, «Por qué Wolverine fue crucificado» 15 mil y «Recorrido de Spider-Man» 16 mil.
4. **Usa Doomsday de gancho, no de tema.** «Situación de cada Vengador ANTES de Doomsday» tiene 618 mil y «Los 10 personajes que Doom TEME» 477 mil. Ese último es casi nuestro largo de los 7 duelos, que sacó 409 vistas: el suyo es una lista de 10 basada en cómics; el nuestro especulaba sobre 7 peleas de la película.
5. **Etiqueta fija.** Todos sus títulos siguen «Todos / Cada / Los N + [cosa] + Más [ADJETIVO] + de Marvel» y terminan en «**EXPLICADO en Detalle**».
6. **La miniatura es el catálogo.** Fondo blanco con 3–6 personajes de cuerpo completo en columnas. Cada uno lleva su nombre arriba en negro con una palabra subrayada. Se lee en medio segundo que es «una lista de muchos» y deja la duda de quién falta.
7. **Su gancho es una sorpresa:** «¿Sabías que Hulk ni siquiera entra en el top 5…?», tanto en la descripción como al inicio.

**Lo que no se copia:**
- Sus títulos tal cual.
- Su palabra «ROTOS»: en México se busca «más poderosos».
- Sus personajes generados: aquí van **fotogramas reales** (ver la memoria «miniaturas con imagen real»).
- Su arranque: él ya tiene 35 mil suscriptores que le dan la primera ola. Empezó en marzo desde cero, así que el modelo sí sirve para un canal chico, pero hay que darle tiempo.

## El respaldo de demanda (4-dic-2026)

Corrida de youtube-trends: `~/.cache/youtube-trends/runs/teloexplicoenshort/2026-12-04-0121/`.

- **Autocompletado** (México, español):
  - «personajes más poderosos de marvel» es la sugerencia que más aparece (27 veces).
  - Hay interés cruzado de universos: «personajes más poderosos de marvel y dc», «personajes de marvel que pueden vencer a superman» y «cual es mejor marvel o dc».
- **Google Trends** (YouTube, México, 3 meses):
  - «avengers doomsday personajes» es lo único que sube, con «qué personajes» disparada.
  - «tier list marvel» está **contaminado por Marvel Rivals** (el videojuego).
- **Consecuencia para los títulos:** no se usa «tier list». La cuadrícula S/A/B/C se queda solo como recurso visual.

## La fórmula

**Título:** la búsqueda va al inicio, más la etiqueta fija de la serie.
- Etiqueta de trabajo: «… del Más Débil al Más PODEROSO». Se confirma con el primer video y desde ahí no cambia.
- Ejemplo: «Todos los Personajes de Avengers: Doomsday, del Más Débil al Más PODEROSO».

**Duración:** 13–16 min. Son más horas por vista, que es la meta de 4,000 h (ver la memoria «meta de horas de largos»).

**Guion:**
1. **Hook con sorpresa:** «¿Sabías que Thor ni siquiera entra al top 3…?». Sin saludo.
2. **Las reglas del ranking** en 20–30 s: qué cuenta como poder (hazañas de los cómics y de la pantalla) y qué no.
3. **Tiers de abajo hacia arriba.** Los bajos van rápido, en ráfaga. Los tiers A y S llevan su momento completo con su mejor hazaña.
4. **Pregunta de debate a mitad del video:** «¿En qué tier pondrías a X?».
5. **El número 1 al final**, con el bucle abierto desde el hook.
6. **Cierre:** remate del tema. La pantalla final la pone el canal.

**Sellos:**
- El orden del ranking es **LECTURA**.
- Las hazañas de los cómics llevan el rótulo «EN LOS CÓMICS».
- Lo que se dice de la película es **CONFIRMADO** solo si se vio en los tráileres o en el anuncio oficial. Si no, es TEORÍA o FILTRACIÓN.

**Estilo:** `ranking` (`estilos/ranking/ESTILO.md`), exclusivo de esta sección. Los recortes se hacen con `./tl assets recortar <video>` (skill global `remove-background`).

**Miniatura** (la misma composición en todos los videos; plantilla `estilos/ranking/miniatura-catalogo.html`):
- Fondo claro.
- De 3 a 5 personajes en columnas, con fotogramas reales recortados.
- El nombre arriba, con una palabra subrayada.
- El lugar del número 1 con «¿?».

**Shorts:**
- Perfiles de un personaje («¿Quién es X?»), que cierran con «¿En qué tier quedó?».
- El **video relacionado** siempre apunta al ranking.

**Ritmo:** uno a la semana para empezar, siempre el mismo día. Tony hace dos.

## La expansión (en este orden)

1. **Marvel** (dic-2026 a ene-2027), con el empujón de Doomsday. Ideas para después del primero: los personajes más poderosos de Marvel (la búsqueda número 1) y los villanos.
2. **DC**, cuando haya varios de Marvel publicados. Ya hay interés cruzado en el autocompletado.
3. **Dragon Ball, como prueba.** Es anime: un público vecino, pero no el mismo. Antes hay que agregar el anime a la línea editorial. Si el primero de DC o de Dragon Ball rinde menos de la mitad que los de Marvel, la audiencia todavía no lo acepta y se regresa a Marvel.

## Cómo medir cada video

En el portal y en Studio, a los 3, 7 y 14 días:
- impresiones (meta: más de 50 mil);
- retención (meta: más de 50 %);
- vistas por día (no deben caer a cero, porque es un catálogo);
- comentarios.

Anota el resultado en la tabla de abajo.

| # | Video | Publicado | Impresiones / CTR | Retención | Vistas a 14 días | Nota |
|---|---|---|---|---|---|---|
| 1 | `videos/028-2026-12-personajes-doomsday-ranking-de-poder` | (lun 8 o mar 9-dic) | | | | |
