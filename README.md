# videociegos
## Novedades (diciembre 2026)

- **Vista previa al compartir:** al pegar el enlace en WhatsApp o en redes aparece la imagen `compartir.png` con el título y la descripción de cada página.
- **Página de error:** `404.html` («Game Over») sale cuando alguien entra en una dirección que no existe. Lleva `<base href="/videociegos/">`; si algún día usáis un dominio propio, cámbialo por `<base href="/">`.
- **Fotos:** hay 11 fotos en la carpeta `fotos`, cada una con su descripción para el lector de pantalla.
- **Google:** `sitemap.xml` y `robots.txt` ayudan a que Google encuentre la web. Para darla de alta, entra en https://search.google.com/search-console, añade `https://mrtcontreras.github.io/videociegos/` como propiedad (opción «Prefijo de la URL»), verifícala con la opción de etiqueta HTML y envía `sitemap.xml` en «Sitemaps».
- **Miguel Ángel:** su ficha tiene un texto provisional sacado de la prensa. Cámbialo si quieres.

## Efectos

- **Logro secreto:** al teclear ↑ ↑ ↓ ↓ ← → ← → B A (el código Konami), aparece un mensaje y el lector de pantalla lo lee. Para cambiar el mensaje, abre `efectos.js` y edita `MENSAJE` al principio del archivo.

## Formulario de asesoramiento (diciembre 2026)

FormSubmit se cae a menudo. Ahora el formulario se envía en segundo plano y, si el servicio no responde en 15 segundos, ofrece un botón para mandar el mensaje por correo con todo lo escrito.

Para usar Web3Forms, que es más fiable:
1. Entra en https://web3forms.com, escribe videociegos@gmail.com y pide la clave (Access Key). Llega por correo.
2. En `asesoramiento.html`, busca `data-web3forms=""` y pega la clave entre las comillas.
