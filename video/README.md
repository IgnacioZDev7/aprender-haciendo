# Video publicitario

Video vertical de 56 s (1080 × 1920) para redes sociales. Las escenas están en `video.html`; `frames.js` captura 30 cuadros por segundo con Playwright y luego se unen con:

    ffmpeg -framerate 30 -i f/%05d.jpg -c:v libx264 -pix_fmt yuv420p -crf 20 AprenderHaciendo_video.mp4

Necesita `portada-libro1.png` y `portada-libro2.png` en la misma carpeta (copias de las portadas).
