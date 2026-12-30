# Videociegos

Web de Videociegos (Sergio Vera Valencia y Miguel Ángel Sequí Ramón): https://videociegos.com

Es una web estática (HTML, CSS y JavaScript, sin servidor) publicada con GitHub Pages desde la rama `main`. Cada cambio que se sube a `main` se publica solo en uno o dos minutos.

## Normas para quien edite la web

Léelas antes de tocar nada. Valen para personas y para asistentes de IA.

### Lo que no se toca

1. **El logro secreto no se cambia.** Está en `efectos.js` (`TITULO`, `MENSAJE` y `FOTOS`, con las fotos `fotos/familia.jpg` y `fotos/familia-gamer.jpg`). No se cambia su texto, sus fotos ni sus descripciones, y no se traduce: sale en español también en la versión inglesa. Se abre tecleando ↑ ↑ ↓ ↓ ← → ← → B A.
2. **No se nombra a la persona dueña del repositorio** en ningún texto de la web, del código ni de los mensajes de cambios.
3. **No se pone a ninguna IA como coautora.** Los mensajes de los cambios (commits) van sin líneas `Co-Authored-By` ni firmas de asistentes.
4. **Nada mínimamente ilegal.** No se enlazan parches con material con derechos de autor (por ejemplo, doblajes extraídos de ediciones comerciales), ni descargas no oficiales, ni carátulas, logotipos o imágenes de juegos. Los mods se enlazan solo desde la página de su autor.
5. **En las fichas de juegos no se menciona a Sergio.**

### Cómo trabajar

1. **Descarga siempre la última versión antes de empezar** (`git pull --rebase`). Puede haber más gente editando.
2. **Se edita solo la versión en español.** La carpeta `en/` se genera sola; nunca se edita a mano (ver «Versión en inglés»).
3. **Antes de subir, comprueba** que las páginas se ven bien y que funcionan los desplegables, el buscador, los filtros, el test y el logro.
4. **Mensajes de cambios en español**, cortos y claros: «Juegos recomendados: añade X».
5. **Sin comentarios en el código** (ni `<!-- -->` en HTML ni `/* */` o `//` en CSS y JavaScript).
6. **Si cambias `estilos.css`, `efectos.js` o `test.js`**, sube el número de versión en todas las páginas (`estilos.css?v=9` → `?v=10`) para que los navegadores no usen la copia vieja.
7. **Si cambias el nombre de una página**, deja en la dirección antigua una página que redirija a la nueva (como `juegos-favoritos.html` o `asesoramiento.html`) y actualiza `sitemap.xml`.
8. **Si añades o quitas una página**, actualiza el menú de todas las páginas, `sitemap.xml` y la lista `PAGINAS` de `herramientas/traducir.py`.

### Accesibilidad: la web la usa gente ciega con JAWS y NVDA

- Toda imagen con información lleva `alt` descriptivo. Las decorativas (iconos) llevan `alt=""`.
- Los títulos van en orden (h1, h2, h3) y cada juego es un título, para saltar con la tecla H.
- Los desplegables son botones con `aria-expanded` y `aria-controls`.
- Los emojis decorativos llevan `aria-hidden="true"`.
- Un texto en otro idioma se marca con `lang` (por ejemplo, `lang="en"` en el botón English y `lang="es"` en los titulares que se quedan en español en la versión inglesa).
- Los mensajes que cambian (resultados de filtros) usan `role="status"`. No se anuncian cosas que cambian cada segundo.
- No se esconde contenido que el lector no pueda alcanzar, y el foco se mueve a donde está el contenido nuevo (por ejemplo, a los resultados del test).
- Estilo: botones verdes (`var(--acento)`), letra grande y buen contraste. No se usan efectos que dificulten la lectura.

## Páginas

| Página | Qué es |
|---|---|
| `index.html` | Portada: qué es Videociegos, Novedades y Quiénes somos (fichas desplegables de Sergio, `#sergio`, y Miguel Ángel) |
| `articulos.html` | Artículos escritos por Videociegos |
| `medios.html` | Apariciones en prensa, radio, podcasts y vídeos |
| `eventos.html` | Charlas y eventos |
| `colaboraciones.html` | Juegos en los que han colaborado, con enlace a su ficha |
| `juegos-recomendados.html` | Lista de juegos accesibles, con buscador y filtros |
| `test-juegos.html` + `test.js` | Test que recomienda juegos según género, plataforma y accesibilidad |
| `videociegoty.html` | Premios VideocieGOTY de años anteriores |
| `preguntas-frecuentes.html` | Empezar a jugar sin ver, qué es un mod, cómo se instala… |
| `contacto.html` | Formulario de contacto (Web3Forms) |
| `gracias.html` | Página tras enviar el formulario (no se indexa) |
| `404.html` | Página de error «Game Over» |
| `juegos-favoritos.html`, `top10.html`, `asesoramiento.html` | Redirecciones de direcciones antiguas (no se indexan) |

Otros archivos: `estilos.css` (estilos comunes), `efectos.js` (desplegables, filtros, «Seguir leyendo», enlaces a fichas, logro secreto, cambio de idioma), `iconos/` (iconos de los juegos), `fotos/`, `CNAME` (dominio), `sitemap.xml` y `robots.txt` (para Google).

## Añadir un juego a Juegos recomendados

Copia la ficha de un juego parecido en `juegos-recomendados.html` y cambia:

- `id`: nombre corto en minúsculas y con guiones (`the-witcher-3`). Se usa en los enlaces (`juegos-recomendados.html#the-witcher-3`) y para el icono.
- `data-modo`: `original` (la accesibilidad viene en el juego) o `mod`.
- `data-tema`: sus géneros, separados por espacios: `aventura accion lucha rol roguelike conduccion estrategia simulacion cartas terror misterio musical puzles`. Un juego puede tener varios. El test de juegos los usa.
- `data-acc`: `narrador ad navegacion sonidos audio` (las que tenga).
- `data-plat`: `ps xbox switch pc movil`. **Solo las plataformas donde de verdad se puede jugar sin ver**, aunque el juego esté en más.
- `data-castellano`: `si` solo si tiene voces dobladas al castellano.
- La línea de etiquetas (`etiquetas-juego`), la de plataformas, una frase de resumen, la descripción y la lista de opciones de accesibilidad. Si es con mod, nombra el mod con enlace a la página de su autor y di quién lo ha creado.

Después:

1. Dibuja su icono en `herramientas/iconos.py` (12×12, con el mismo nombre que el `id`) y ejecuta `python3 herramientas/iconos.py`. Son dibujos originales: nada que copie carátulas ni logotipos.
2. Añade las traducciones a `herramientas/en.json` y regenera el inglés.

## Versión en inglés

Las páginas de `en/` se generan a partir de las páginas en español:

1. Las traducciones están en `herramientas/en.json` (texto en español → texto en inglés, frase a frase).
2. Tras cualquier cambio en español, ejecuta `python3 herramientas/traducir.py`.
3. Si un texto nuevo no tiene traducción en `en.json`, sale en español en la versión inglesa. Revísalo siempre.

Los titulares de prensa se quedan en español a propósito y el script los marca con `lang="es"`. El logro no se traduce.

## Páginas que se generan con scripts

- `preguntas-frecuentes.html`: se edita en `herramientas/preguntas-frecuentes.py` (cada pregunta con su texto en español e inglés) y se genera con `python3 herramientas/preguntas-frecuentes.py`.
- `test-juegos.html`: se edita en `herramientas/test-juegos.py` y se genera con `python3 herramientas/test-juegos.py`. Los textos del resultado están en `test.js`.
- Después de cualquiera de las dos, ejecuta también `python3 herramientas/traducir.py`.

## Servicios externos

- **Dominio:** videociegos.com, en Cloudflare (pagado hasta diciembre de 2029). Los registros DNS apuntan a GitHub Pages con la nube en gris («Solo DNS»). No hay correo en el dominio.
- **Formulario:** Web3Forms. La clave está en `data-web3forms` en `contacto.html`; es pública por diseño. Si el servicio falla, el formulario ofrece enviar el mensaje por correo.
- **Estadísticas:** Cloudflare Web Analytics, con su código al final de cada página. No usa cookies.
- **Google:** Search Console, con `sitemap.xml` enviado.

## Restos que se pueden ignorar

- `efectos.js` tiene una cuenta atrás que ocultaba la web hasta el 24 de diciembre de 2026 y un aviso de cumpleaños hasta el 25. Ya no se activan.
