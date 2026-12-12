# videociegos
## Novedades (diciembre 2026)

- **Vista previa al compartir:** al pegar el enlace en WhatsApp o en redes aparece la imagen `compartir.png` con el título y la descripción de cada página.
- **Página de error:** `404.html` («Game Over») sale cuando alguien entra en una dirección que no existe. Lleva `<base href="/videociegos/">`; si algún día usáis un dominio propio, cámbialo por `<base href="/">`.
- **Fotos:** hay 11 fotos en la carpeta `fotos`, cada una con su descripción para el lector de pantalla.
- **Google:** `sitemap.xml` y `robots.txt` ayudan a que Google encuentre la web. Para darla de alta, entra en https://search.google.com/search-console, añade `https://mrtcontreras.github.io/videociegos/` como propiedad (opción «Prefijo de la URL»), verifícala con la opción de etiqueta HTML y envía `sitemap.xml` en «Sitemaps».
- **Miguel Ángel:** su ficha tiene un texto provisional sacado de la prensa. Cámbialo si quieres.

## Efectos

- **Logro secreto:** al teclear ↑ ↑ ↓ ↓ ← → ← → B A (el código Konami), aparece un mensaje y el lector de pantalla lo lee. Para cambiar el mensaje, abre `efectos.js` y edita `MENSAJE` al principio del archivo.
