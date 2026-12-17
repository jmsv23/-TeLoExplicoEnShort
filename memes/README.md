# Biblioteca de memes

Los memes que ya usó el canal, listos para volver a usarse sin buscarlos otra vez. El catálogo es `memes.json` y está en git. Los videos se bajan a `fuentes/` y se cortan a `clips/`; esas dos carpetas quedan fuera de git y `./tl memes bajar` las reconstruye.

## Usar un meme en un video

1. Busca: `./tl memes` lista todo; `./tl memes decepción` filtra por palabra (frase, origen, emoción o uso). Cada meme dice cuántas veces se usó y en qué video fue el último.
2. En `assets/manifest.json` del video, agrega el corte con la clave `meme` en vez de `fuente` y tiempos:
   ```json
   {"id": "michael-no", "meme": "michael-no"}
   ```
3. En el guion: `[clip: michael-no]`. El narrador calla mientras suena, igual que con cualquier clip con sonido.
4. `./tl assets cortar <video>` copia el corte de la biblioteca, y lo baja y lo corta primero si aún no existe.

## Agregar un meme nuevo

Cuando un video necesite un meme que no está, agrégalo **aquí**, no al manifiesto del video:

```json
{
 "id": "michael-no",                    // minúsculas y guiones
 "url": "https://www.youtube.com/watch?v=…",
 "inicio": 3.6, "fin": 9.86,            // segundos en la fuente; de 1.5 a 5 s es lo ideal
 "tipo": "voz",                         // voz = suena su audio (normalizado); broll = solo imagen, el narrador habla encima
 "frase": "«No! God, please, no!»",     // lo que se oye o se lee, para buscarlo
 "origen": "The Office (Michael Scott)",
 "emocion": ["horror", "negación"],     // las etiquetas con que se busca
 "uso": "cuándo funciona: el remate que necesita",
 "gag": false,                          // true si es un rolling gag (ver abajo)
 "nota": "primer uso, en qué video"
}
```

Admite las mismas claves de encuadre que un corte normal (`zoom`, `crop`, `delogo`, `negro`, `gamma`). Revisa los tiempos con una hoja a 1 fps de la fuente antes de fijarlos. Después, `./tl memes bajar <id>`.

**Reglas para elegir la fuente**
- Usa el clip original o la subida más limpia: sin marcas de agua de TikTok, subtítulos quemados ni logos de canales de recopilación.
- Prefiere memes que se entienden en cualquier país de habla hispana. Si el meme depende del doblaje de un solo país, anótalo en `nota`.
- No uses memes con insultos, ni que se burlen de una persona real fuera de su contexto público, ni basados en una tragedia.

## Rolling gags

Un rolling gag es un meme, o un chiste propio, que vuelve en varios videos hasta que la audiencia lo espera y lo comenta. **No se decreta: se gana.** Un meme pasa a gag cuando los comentarios lo mencionan o lo piden.

| Gag | Qué es | Videos | Respuesta de la audiencia | Estado |
|---|---|---|---|---|
| (vacío) | | | | |

- **Candidato:** se usó 2 veces y hubo comentarios que lo citaron. Se marca con `"gag": true` en `memes.json` y se registra aquí.
- **Activo:** se repite en el mismo momento del video, por ejemplo siempre que sale una calificación baja. Máximo uno por video.
- **Retirado:** cuando deja de tener comentarios en 2 videos seguidos, se retira, para no cansar.

Al revisar los comentarios de cada video, anota aquí si alguien citó un meme.
