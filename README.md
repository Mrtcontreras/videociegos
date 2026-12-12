# videociegos
## Novedades (diciembre 2026)

- **Vista previa al compartir:** al pegar el enlace en WhatsApp o en redes aparece la imagen `compartir.png` con el título y la descripción de cada página.
- **Página de error:** `404.html` («Game Over») sale cuando alguien entra en una dirección que no existe. Lleva `<base href="/videociegos/">`; si algún día usáis un dominio propio, cámbialo por `<base href="/">`.
- **Fotos oculta del menú:** la página `fotos.html` sigue existiendo, pero el enlace del menú está comentado en todas las páginas. Cuando subas las fotos, busca «Fotos: quita los signos de comentario» y borra `<!--` y `-->`.
- **Google:** `sitemap.xml` y `robots.txt` ayudan a que Google encuentre la web. Para darla de alta, entra en https://search.google.com/search-console, añade `https://mrtcontreras.github.io/videociegos/` como propiedad (opción «Prefijo de la URL»), verifícala con la opción de etiqueta HTML y envía `sitemap.xml` en «Sitemaps».
- **Miguel Ángel:** su ficha tiene un texto provisional sacado de la prensa. Cámbialo si quieres.

## Efectos

- **Títulos en 3D:** los títulos llevan un borde rojo y azul, como una imagen 3D vista sin gafas, que se separa al pasar el ratón por encima.
- **Logro secreto:** al teclear ↑ ↑ ↓ ↓ ← → ← → B A (el código Konami), o al pulsar el botón «Pulsa START» del pie de página, aparece un mensaje y el lector de pantalla lo lee. Para cambiar el mensaje, abre `efectos.js` y edita `MENSAJE` al principio del archivo.
