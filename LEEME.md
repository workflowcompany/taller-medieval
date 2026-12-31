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

## Assets optimizados para la custom view
`scripts/optimizar_sprites.py` convierte cada tira de 30 cuadros de 512 × 512 en una cuadrícula WebP de 6 × 5 con cuadros de 256 × 256 (1536 × 1280), y convierte a WebP el fondo, la capa del escritorio y los pergaminos. También reescribe `assets/agentes/manifest.json` con la escala y el ancla ajustadas, la cuadrícula de cada animación (`columnas`, `filas`, `tamano_cuadro`) y la capa frontal del Maestro (`capa_frontal`). El manifiesto anterior queda en `assets/agentes/manifest_original.json` y es el que el script toma como entrada, así que se puede volver a correr sin acumular cambios.

Solo estos archivos van al build de Notion (≈3.7 MB):
- `assets/taller.webp`
- `assets/capas/escritorio_maestro.webp`
- `assets/objetos/*.webp`
- `assets/agentes/*/*.webp`
- `assets/agentes/manifest.json`

Quedan fuera del build: `assets/fuente`, `assets/fichas`, todos los GIF, las tiras PNG originales y `Taller-6.png`.

`Taller.html` ya usa los WebP. Para saber qué agente está bloqueado usa la propiedad `Bloqueado en` (por ejemplo `actualizarTaller([{id: 1, Status: 'Bloqueado', 'Bloqueado en': 'Voz'}])`), nunca `Motivo`.
