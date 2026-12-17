# El Anónimo — opciones visuales

Las cuatro poses base se generaron con **OpenAI image_gen** con transparencia activada; después se ajustaron a 1024×1024 con Pillow. Cada pose 2 se obtuvo por modificación localizada de su pose 1 en Pillow, preservando así el encuadre y el resto de la ilustración.

## A. Mancha de tinta

**Prompt base (A-pose1):** Ilustración cuadrada PNG transparente, busto frontal centrado de informante anónimo de cultura pop, estilo impresión retro plana del canal: crema cálido #F5EBD8, negro tinta con grano sutil, rojo #E3261B, formas gráficas simples, sin degradados ni 3D. Capucha/cuello oscuro, máscara crema lisa con mancha negra simétrica abstracta inspirada en test de manchas. Margen circular amplio, sin sombrero, gabardina, texto ni fondo.

**A-pose2:** modificación Pillow de A-pose1: se limpió la tinta dentro de la zona facial y se añadió una mancha bilateral distinta, manteniendo el resto de píxeles y la posición.

## B. Signo de interrogación

**Prompt base (B-pose1):** PNG transparente cuadrado, busto frontal centrado de informante anónimo, capucha oscura, máscara crema lisa con un gran signo de interrogación negro centrado; impresión retro plana, negro con grano, crema #F5EBD8 y acento rojo #E3261B, silueta gráfica, margen circular generoso, sin degradados, 3D ni fondo.

**B-pose2:** modificación Pillow de B-pose1: se recoloreó el signo localizado en rojo #E3261B.

## C. Capucha con ojos

**Prompt base (C-pose1):** PNG transparente cuadrado, busto frontal centrado de informante anónimo, capucha oscura y máscara/sombra sin rasgos donde solo se ven dos ojos crema estrechos; estética de impresión retro plana con negro tinta granulado, crema #F5EBD8 y rojo #E3261B, formas gráficas, margen circular, sin degradados, 3D ni fondo.

**C-pose2:** modificación Pillow de C-pose1: se iluminaron en blanco cálido únicamente los ojos.

## D. Silueta a contraluz

**Prompt base (D-pose1):** PNG transparente cuadrado, busto frontal centrado de informante como silueta negra a contraluz, máscara sin rasgos y pequeño triángulo rojo de play en el pecho; impresión retro plana, grano sutil de tinta, crema #F5EBD8 y rojo #E3261B, formas gráficas simples, margen circular, sin degradados ni 3D.

**D-pose2:** modificación Pillow de D-pose1: el triángulo del pecho se aclaró y se añadió un halo rojo tenue localizado.

## Notas

La imagen original generada por la herramienta mide 1254×1254; se redujo a 1024×1024. Sus transparencias rodean un emblema circular crema/rojo que forma parte de la composición. La opción D quedó menos fiel al brief porque el generador incluyó un sombrero fedora en la silueta. A es reconocible, aunque su segunda mancha se sintetizó con edición raster sencilla y se ve más geométrica que una mancha orgánica. B también incluye un disco crema/rojo detrás del personaje, por lo que puede competir con la burbuja circular final.
