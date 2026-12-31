# Taller medieval
Abre Taller.html en el navegador para probar los estados con datos de ejemplo.

assets/fuente contiene las poses base y los 19 MP4 sin audio.
assets/agentes contiene las tiras PNG transparentes de 30 cuadros de 512 × 512, los GIF y manifest.json.
assets/objetos contiene los dos pergaminos.
assets/capas contiene el recorte del escritorio del Maestro.
assets/fichas conserva las referencias.

Las animaciones duran tres segundos a 10 fps en los sprites. Las tomas de Muse de cuatro segundos se han acelerado. Se ajustó el encuadre de las tomas del Cronista y del Escriba para aproximarlas a sus poses base.
Las poses y coordenadas son una primera integración visual. Los bucles, manos y objetos generados pueden presentar variaciones. La toma de Escriba trabajando añade un pequeño apoyo al pergamino.
La demo usa datos de ejemplo. Para alimentar estados desde otra aplicación existe window.actualizarTaller([{id, Status, Motivo}]). La conexión real con Notion y el desplazamiento animado de los pergaminos siguen pendientes.
