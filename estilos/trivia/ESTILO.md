---
nombre: Trivia
voz: narrador-comics
ejemplo: preview/preview.mp4
---

# Trivia

Estilo vertical para Shorts de concurso «¿Cuánto sabes de X?», primero Marvel y reutilizable para DC y cine. Tres preguntas con opciones A/B/C, cinco segundos para responder, revelación CONFIRMADA y tabla final.

## Identidad visual

- Fondo tinta `#0E0E12` con trama Ben-Day al 6 %.
- Tarjetas papel `#F4EFE6`, contorno negro de 7 px y sombra dura desplazada.
- Amarillo `#FFD400` para temporizador y énfasis; rojo `#E3262E` para urgencia; verde `#1FC46B` para acierto; azul `#2D6BFF` para las letras.
- Anton para hooks, preguntas, números y puntajes. Archivo Black para opciones, etiquetas y datos.
- Fotos a color, en marco; la imagen de la pregunta nunca muestra ni identifica la respuesta. Solo cambia a la respuesta cuando se revela; `pos`/`pos_rev` controlan encuadres (por ejemplo, un primer plano facial).

## Composición y ritmo

El hook ocupa el cuadro 0 completo. Se deja libre la franja superior de 140 px para el crédito del canal. El progreso va debajo, con puntos grandes y el contador de pregunta. La composición de pregunta llena la zona segura entre y=150 y y=1600; las opciones son tarjetas de 130 px con tipografía de 60 px y letras de 96 px. La zona baja de 320 px y la derecha de 160 px se reservan para la interfaz de Shorts. Ningún texto baja de 28 px.

El reto deja el título, imagen y promesa de duración. La pregunta sostiene imagen en marco, enunciado, tres opciones, progreso y cuenta en un único plano. El anillo de 300 px dura exactamente cinco segundos; el contador baja de 5 a 1 y se vuelve rojo con temblor suave en los últimos dos. La respuesta correcta se ilumina en verde al revelar, las otras se apagan; el temporizador sale y lo sustituyen un sello CONFIRMADO estampado y un dato de una línea. La calificación muestra los resultados 0/3 a 3/3 y regresa al diseño del hook para cerrar el bucle.

Usar cortes secos para el hook y cortes con latigazo entre pregunta y puntuación; «crece» y «flash» están disponibles para acentos. Las opciones aparecen al nombrarlas, con escala y rebote. No hay movimiento idle.

## Sonido

Voz `narrador-comics`. La línea `[pausa 5]` reserva el silencio de la cuenta. SFX: tick por segundo, golpe y ding en la revelación, sello al mostrar CONFIRMADO y whoosh en transiciones. Música predeterminada: `audio-lib/musica/trivia-tension.wav`.
