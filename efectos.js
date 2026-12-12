/* Efectos de Videociegos: logro secreto con el código Konami
   (↑ ↑ ↓ ↓ ← → ← → B A). */
(function () {
  /* ====== MENSAJE SECRETO: cámbialo por el tuyo ====== */
  var TITULO = "¡Logro desbloqueado: nivel 40!";
  var MENSAJE = "Feliz cumpleaños, Sergio. Hoy subes al nivel 40, y qué partida llevas: volviste a jugar cuando parecía imposible y has abierto el camino para que otros jugadores ciegos también puedan hacerlo. Esta web es mi regalo, para que todo lo que has construido con Videociegos esté en un solo sitio. Estoy muy orgullosa de ti. Te quiero. ¡A por el siguiente nivel!";
  var FOTO = "fotos/familia.jpg";
  var FOTO_DESCRIPCION = "Sergio, su mujer y sus dos hijos sentados en el suelo delante de una rana gigante de piedra, junto a un estanque con juncos y palmeras. Sergio, con jersey azul, lleva puesta una mochila portabebés y tiene su bastón blanco delante. El bebé está tumbado bocabajo sobre el césped artificial, sonriendo y dándole la mano a su hermano mayor, que está sentado en el regazo de su madre.";
  /* =================================================== */

  var aviso = document.createElement("div");
  aviso.className = "logro";
  aviso.hidden = true;
  aviso.innerHTML =
    '<p class="logro-icono" aria-hidden="true">🏆</p>' +
    '<div><p class="logro-titulo"></p><img class="logro-foto" alt=""><p class="logro-texto"></p></div>' +
    '<button type="button" class="logro-cerrar">Cerrar</button>';
  var anuncio = document.createElement("div");
  anuncio.className = "solo-lector";
  anuncio.setAttribute("role", "status");
  document.body.appendChild(aviso);
  document.body.appendChild(anuncio);

  var cerrar = aviso.querySelector(".logro-cerrar");
  var origen = null;

  function desbloquear(desdeBoton) {
    aviso.querySelector(".logro-titulo").textContent = TITULO;
    aviso.querySelector(".logro-texto").textContent = MENSAJE;
    var foto = aviso.querySelector(".logro-foto");
    foto.src = FOTO; foto.alt = FOTO_DESCRIPCION;
    aviso.hidden = false;
    aviso.classList.remove("entra"); void aviso.offsetWidth; aviso.classList.add("entra");
    anuncio.textContent = "";
    setTimeout(function () { anuncio.textContent = TITULO + " " + MENSAJE + " Foto: " + FOTO_DESCRIPCION; }, 100);
    origen = desdeBoton || null;
    if (desdeBoton) cerrar.focus();
  }
  cerrar.addEventListener("click", function () {
    aviso.hidden = true;
    if (origen) origen.focus();
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && !aviso.hidden) cerrar.click();
  });

  var codigo = ["arrowup","arrowup","arrowdown","arrowdown","arrowleft","arrowright","arrowleft","arrowright","b","a"];
  var pos = 0;
  document.addEventListener("keydown", function (e) {
    var t = e.target;
    if (t && (t.tagName === "INPUT" || t.tagName === "TEXTAREA")) return;
    var k = (e.key || "").toLowerCase();
    if (k === codigo[pos]) { pos++; if (pos === codigo.length) { pos = 0; desbloquear(); } }
    else pos = (k === codigo[0]) ? 1 : 0;
  });


  /* Botón «Jugador 1»: despliega la foto de Sergio */
  document.querySelectorAll(".boton-jugador").forEach(function (b) {
    var objetivo = document.getElementById(b.getAttribute("aria-controls"));
    if (!objetivo) return;
    b.addEventListener("click", function () {
      var abierto = b.getAttribute("aria-expanded") === "true";
      b.setAttribute("aria-expanded", String(!abierto));
      objetivo.hidden = abierto;
    });
    /* También se despliega al pulsar en cualquier parte de la ficha */
    var ficha = b.closest(".tarjeta");
    if (ficha) {
      ficha.classList.add("ficha-desplegable");
      ficha.addEventListener("click", function (e) {
        if (e.target.closest("a, button")) return;
        if (window.getSelection && String(window.getSelection())) return;
        b.click();
      });
    }
    /* También se despliega al pulsar en cualquier parte de la ficha */
    var ficha = b.closest(".tarjeta");
    if (ficha) {
      ficha.classList.add("ficha-desplegable");
      ficha.addEventListener("click", function (e) {
        if (e.target.closest(".boton-jugador, a")) return;
        b.click();
      });
    }
  });
})();
