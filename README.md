# videociegos
## Novedades (diciembre 2026)

- **Vista previa al compartir:** al pegar el enlace en WhatsApp o en redes aparece la imagen `compartir.png` con el título y la descripción de cada página.
- **Página de error:** `404.html` («Game Over») sale cuando alguien entra en una dirección que no existe. Lleva `<base href="/videociegos/">`; si algún día usáis un dominio propio, cámbialo por `<base href="/">`.
- **Fotos:** hay 11 fotos en la carpeta `fotos`, cada una con su descripción para el lector de pantalla.
- **Google:** `sitemap.xml` y `robots.txt` ayudan a que Google encuentre la web. Para darla de alta, entra en https://search.google.com/search-console, añade `https://videociegos.com/` como propiedad (opción «Prefijo de la URL»), verifícala con la opción de etiqueta HTML y envía `sitemap.xml` en «Sitemaps».
- **Miguel Ángel:** su ficha tiene un texto provisional sacado de la prensa. Cámbialo si quieres.

## Efectos

- **Logro secreto:** al teclear ↑ ↑ ↓ ↓ ← → ← → B A (el código Konami), aparece un mensaje y el lector de pantalla lo lee. Para cambiar el mensaje, abre `efectos.js` y edita `MENSAJE` al principio del archivo.

## Formulario de asesoramiento (diciembre 2026)

FormSubmit se cae a menudo. Ahora el formulario se envía en segundo plano y, si el servicio no responde en 15 segundos, ofrece un botón para mandar el mensaje por correo con todo lo escrito.

Para usar Web3Forms, que es más fiable:
1. Entra en https://web3forms.com, escribe videociegos@gmail.com y pide la clave (Access Key). Llega por correo.
2. En `contacto.html`, busca `data-web3forms=""` y pega la clave entre las comillas.

## Versión en inglés

Las páginas en inglés están en la carpeta `en/` y se generan solas a partir de las páginas en español:

1. Las traducciones están en `herramientas/en.json` (texto en español → texto en inglés).
2. Tras cambiar una página en español, ejecuta `python3 herramientas/traducir.py` para regenerar `en/`.
3. Si añades un texto nuevo, añade también su traducción a `en.json`; si no, saldrá en español en la versión inglesa.

Los titulares de prensa se dejan en español a propósito. El logro secreto (efectos.js) no se traduce.

## Iconos de los juegos

Los iconos de Juegos recomendados y VideocieGOTY son dibujos originales en pixel art (carpeta `iconos/`), generados con `python3 herramientas/iconos.py`. Son decorativos (`alt=""`), así que el lector de pantalla los salta. Para un juego nuevo, añade su dibujo en ese script con el mismo nombre que el `id` de su ficha.

## Test de juegos

La página test-juegos.html (con test.js) lee los juegos directamente de juegos-recomendados.html. Cada juego necesita su atributo `data-tema` (aventura, accion, lucha, rol, roguelike, conduccion, estrategia, simulacion, cartas, terror, misterio, musical, puzles) para que el test lo recomiende. La página se genera con `python3 herramientas/test-juegos.py`.
