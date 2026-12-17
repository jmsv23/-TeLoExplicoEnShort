# Capas del personaje — opción B

- `base.png`: B-pose1 con el signo retirado y el fondo crema de la máscara reconstruido localmente.
- `signo.png`: signo negro aislado, transparente y colocado sobre el encuadre original.
- `signo-rojo.png`: la misma capa recoloreada al rojo del canal `#E3261B`.
- `prueba.gif`: vista de 2 s dentro de una burbuja circular; el signo alterna escala 1.0–1.12, rotación de ±4° y algunos picos rojos.

**Pivote del signo en el lienzo 1024×1024:** centro aproximado `(507, 475)` px, calculado desde la caja del glifo extraído `(405, 324)–(610, 627)`. Úsalo como pivote de transformación al escalar o rotar.

**Método:** separación por componentes conectados de la tinta oscura en la región de la máscara usando Pillow, NumPy y SciPy; se conservaron el glifo y sus bordes suavizados en alfa. La máscara de limpieza se dilató 7 px alrededor del glifo para retirar antialias y contorno. El hueco se rellenó con tono, sombreado sutil y grano de textura crema muestreado de zonas limpias de la propia máscara. Se compuso `base.png` + `signo.png` y se comparó píxel a píxel con `opciones/B-pose1.png`: error absoluto medio RGB 0.0 (reconstrucción exacta en esta comprobación).
