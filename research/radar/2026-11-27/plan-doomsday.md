# Plan de producción hasta el estreno de Doomsday (18-dic-2026)

Decidido el 2026-11-27. Compara dos ideas: (A) resúmenes de Loki y del Wandaverso, y (B) perfiles de cada personaje (un short por personaje, largos por grupo y un análisis a fondo del villano).
Datos: `youtube-ideas-doomsday.json`, con 10 consultas y 10 resultados por consulta.

## Demanda medida

| Tema | Histórico (top) | Esta semana | Hueco en español |
|---|---|---|---|
| Wanda + Doom (escena de VisionQuest) | 2.19 M, 2.13 M, 1.54 M (casi todo en inglés) | 255k, 127k | **Alto**: no hay ningún análisis en español esta semana |
| Resumen de WandaVision, Agatha y VisionQuest | FedeWolf 8.3 M (solo WandaVision); Adolfo Lora 358k («antes de VisionQuest») | Nada que una las 3 series con Doom | **Alto**: nadie conecta las 3 series con Doomsday |
| Final de VisionQuest explicado | Pelicomic 1.1 M, Top Comics 1.1 M | 213k, 65k | Medio |
| Resumen de Loki T1 y T2 | FedeWolf 8.7 M y 2.5 M, ENMINUTOS 1.4 M | Looper 24k (en inglés) | Medio: lo de siempre está saturado; «Loki antes de Doomsday» en español casi no existe |
| Quién es Doctor Doom | 988k, 398k, 216k (en español, varios formatos) | Varios en español | Bajo y medio: muy buscado, pero muy cubierto |
| X-Men antes de Doomsday | Pelicomic 918k, adr1an 325k | 480k (Adolfo Lora, general) | Medio |
| Perfiles sueltos (Gambito, Sylvie…) | Bajo: casi sin videos de más de 100k | — | La demanda depende del personaje |

## Contexto que cambia la prioridad

- **Wanda es noticia hoy.**
  - El 10-nov, en el final de VisionQuest, Doom despierta a Wanda.
  - Hoy, 27-nov, Marvel sacó un arte de Acción de Gracias con Wanda y Doom, y RDJ la nombró.
  - ScreenRant habla del «regreso» de Olsen, pero el reparto oficial no la incluye. Usa el sello LECTURA/FILTRACIÓN según la fuente (`003-2026-11-doomsday-equipos-y-duelos/investigacion/fuentes.md`, filas 14 a 16).
  - Ojo: `lo-que-debes-saber/guion/largo.md` (d13) dice «Olsen está confirmada». Eso contradice esa ficha, así que hay que revisarlo.
- **Loki:** Feige dice que Loki era «demasiado importante para dejarlo fuera» (GeekTyrant, 25-nov). Es noticia secundaria, no un pico.
- **Los resúmenes caducan el 18-dic.** Después del estreno ya nadie busca «lo que debes ver antes». Los perfiles («¿quién es X?») suben con el estreno y siguen vivos hasta Secret Wars.

## Orden de producción

1. **Wandaverso: WandaVision → Agatha → VisionQuest → por qué Doom quiere a Wanda.** Un largo y 1 o 2 shorts (uno con la escena de Doom y Wanda). Publicar antes del ~3-dic. Es la idea más oportuna y el hueco más claro.
2. **Doom a fondo** (empieza los perfiles). Un largo y un short.
   - Ya hay mucho sobre Doom, así que conviene enfocarlo en el Doom de RDJ: lo que ya mostraron, su magia y su tecnología, y el enlace con Magneto vs Doom.
   - Publicar ~5-7 dic.
3. **Shorts de perfiles, en tandas** (de 1 a 2 al día desde ~4-dic). Orden: los que tienen más demanda o un papel nuevo en Doomsday.
   - Wanda, Loki, Magneto, Xavier (con cuidado), Cíclope/X-Men, Gambito, Steve Rogers, Thor, Los 4 Fantásticos, Sam Wilson.
   - Los secundarios van después del estreno.
4. **Loki: T1 y T2 antes de Doomsday.** Un largo más corto (~12 min) enfocado en el telar y en por qué importa para Doom. Así no compite con los resúmenes de FedeWolf. Publicar ~8-10 dic.
5. **Largos por grupo**: primero X-Men, luego Avengers y los que no pertenecen a ningún equipo. Se arman con lo que ya se investigó para los shorts.
   - Hay que diferenciarlos de `doomsday-equipos-y-duelos` (que habla de bandos y poder): estos van de historia y lore.
   - Publicar 10-17 dic, y lo que no salga antes del estreno puede salir después.

Antes de todo eso: hay 6 videos de Doomsday sin URL de publicado en video.json. Si no han salido, publicarlos o programarlos rinde más que producir otros nuevos.

## Carpetas creadas (2026-11-27, sin desarrollar)
Cada carpeta tiene:
- `brief.md`: un borrador sin aprobar;
- `investigacion/semilla.md`: la demanda, los hechos con sello y fuente, dónde están los datos ya investigados, y las alertas.

Para empezar una: «desarrolla el video `<carpeta>` con crear-video, partiendo de `investigacion/semilla.md`». Formato y estilo ya están decididos.

| Orden | Carpeta | Formato | Publicar |
|---|---|---|---|
| 1 | `videos/010-2026-11-p1-wandaverso-antes-de-doomsday` | largo + 2 shorts | mié 2-dic |
| 2 | `videos/011-2026-11-p2-doom-a-fondo` | largo + short | dom 6-dic |
| 3 | `videos/012-2026-11-p3-perfiles-doomsday` | 14 shorts | 1 al día, del 3 al 16-dic |
| 4 | `videos/013-2026-11-p4-loki-antes-de-doomsday` | largo + short | mié 9-dic |
| 5 | `videos/014-2026-11-p5-x-men-de-doomsday` | largo + short | ~~sáb 12-dic~~ **CANCELADO** (4-dic) |
| 6 | `videos/015-2026-11-p6-4-fantasticos-de-doomsday` | largo + short | ~~mar 15-dic~~ **CANCELADO** (4-dic) |
| 7 | `videos/016-2026-11-p7-vengadores-de-doomsday` | largo + short | ~~jue 17-dic~~ **CANCELADO** (4-dic) |
| 8 | `videos/017-2026-11-p8-nuevos-vengadores-de-doomsday` | largo + short | ~~dom 20-dic (después del estreno)~~ **CANCELADO** (4-dic) |
| 9 | `videos/018-2026-11-p9-sin-equipo-de-doomsday` | largo + short | ~~mié 23-dic (después del estreno)~~ **CANCELADO** (4-dic) |

**4-dic-2026:** p5–p9 se cancelan. Los reemplaza un solo largo, `videos/028-2026-12-personajes-doomsday-ranking-de-poder` (sección «Ranking de poder», `base/canal/series/ranking-de-poder.md`), que reutiliza su investigación.

Demanda por personaje: `youtube-perfiles-doomsday.json`.
