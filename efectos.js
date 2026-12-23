(function () {
  var EN = (document.documentElement.lang || "").indexOf("en") === 0;
  var BASE_WEB = document.currentScript ? new URL(".", document.currentScript.src).href : "";
  var TITULO = "¡Logro desbloqueado: nivel 40!";
  var MENSAJE = "¡Muchas felicidades, Sergio! Hoy llegas al nivel 40 y empiezas una nueva década. Este año te ha traído muchas alegrías y también una gran tristeza. Con él cierras un ciclo: en estos diez años has pasado de tu pisito de soltero a tu casa familiar. Nosotros te acompañaremos en la siguiente partida, hasta que te toque enfrentarte al siguiente jefe: la crisis de los 50. Te queremos mucho.";
  var FOTOS = [
    { src: "fotos/familia.jpg",
      descripcion: "Sergio, su mujer y sus dos hijos sentados en el suelo delante de una rana gigante de piedra, junto a un estanque con juncos y palmeras. Sergio, con jersey azul, lleva puesta una mochila portabebés y tiene su bastón blanco delante. El bebé está tumbado bocabajo sobre el césped artificial, sonriendo y dándole la mano a su hermano mayor, que está sentado en el regazo de su madre." },
    { src: "fotos/familia-gamer.jpg",
      descripcion: "Montaje de los cuatro disfrazados de personajes de videojuegos, al atardecer, con las Casas Colgadas de Cuenca iluminadas al fondo. Sergio es Kratos, de God of War: la franja roja pintada en la cara, armadura de cuero, una gran piel sobre los hombros y el hacha en la mano, y sonríe. Su mujer es Lara Croft, de Tomb Raider: camiseta de tirantes verde, trenza, un colgante de piedra verde y un arco con flechas a la espalda, mirando a lo lejos. El hijo mayor va de Cloud, de Final Fantasy VII, con el pelo rubio de punta, una hombrera metálica y la gran espada. El bebé va de pirata, con chaleco bordado y una espadita, y se ríe con la boca abierta." }
  ];

  var aviso = document.createElement("div");
  aviso.className = "logro";
  aviso.hidden = true;
  aviso.innerHTML =
    '<p class="logro-icono" aria-hidden="true">🏆</p>' +
    '<div><p class="logro-titulo"></p><div class="logro-fotos"></div><p class="logro-texto"></p></div>' +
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
    var caja = aviso.querySelector(".logro-fotos");
    caja.innerHTML = "";
    FOTOS.forEach(function (f) {
      var img = document.createElement("img");
      img.className = "logro-foto"; img.src = BASE_WEB + f.src; img.alt = f.descripcion;
      caja.appendChild(img);
    });
    aviso.hidden = false;
    aviso.classList.remove("entra"); void aviso.offsetWidth; aviso.classList.add("entra");
    anuncio.textContent = "";
    setTimeout(function () { anuncio.textContent = TITULO + " " + MENSAJE + " " + FOTOS.map(function (f, i) { return "Foto " + (i + 1) + ": " + f.descripcion; }).join(" "); }, 100);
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


  document.querySelectorAll(".boton-jugador, .boton-desplegar").forEach(function (b) {
    var objetivo = document.getElementById(b.getAttribute("aria-controls"));
    if (!objetivo) return;
    b.addEventListener("click", function () {
      var abierto = b.getAttribute("aria-expanded") === "true";
      b.setAttribute("aria-expanded", String(!abierto));
      objetivo.hidden = abierto;
    });
    var ficha = b.closest(".tarjeta");
    if (ficha) {
      ficha.classList.add("ficha-desplegable");
      ficha.addEventListener("click", function (e) {
        if (e.target.closest("a, button")) return;
        if (window.getSelection && String(window.getSelection())) return;
        b.click();
      });
    }
  });

  var VISIBLES = 4;
  document.querySelectorAll("ul.tarjetas").forEach(function (lista) {
    var items = Array.prototype.slice.call(lista.children);
    if (items.length <= VISIBLES + 1) return;
    var extra = items.slice(VISIBLES);
    extra.forEach(function (li) { li.hidden = true; });
    var boton = document.createElement("button");
    boton.type = "button";
    boton.className = "boton-seguir";
    boton.setAttribute("aria-expanded", "false");
    boton.textContent = EN ? "Read more (" + extra.length + " more)" : "Seguir leyendo (" + extra.length + " más)";
    lista.insertAdjacentElement("afterend", boton);
    boton.addEventListener("click", function () {
      var abierto = boton.getAttribute("aria-expanded") === "true";
      extra.forEach(function (li) { li.hidden = abierto; });
      boton.setAttribute("aria-expanded", String(!abierto));
      boton.textContent = abierto ? (EN ? "Read more (" + extra.length + " more)" : "Seguir leyendo (" + extra.length + " más)") : (EN ? "Show less" : "Ver menos");
      if (!abierto) { var a = extra[0].querySelector("a"); if (a) a.focus(); }
    });
  });

  var abrirDestino = function () {
    if (location.hash.length < 2) return;
    var destino = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    var b2 = destino && destino.querySelector(".boton-desplegar, .boton-jugador");
    if (!b2) return;
    if (b2.getAttribute("aria-expanded") === "false") b2.click();
    setTimeout(function () {
      destino.scrollIntoView({ block: "start" });
      b2.focus({ preventScroll: true });
    }, 50);
  };
  abrirDestino();
  window.addEventListener("hashchange", abrirDestino);

  var panel = document.getElementById("filtros-juegos");
  if (panel) {
    var juegos = Array.prototype.slice.call(document.querySelectorAll(".ranking > li"));
    var caja = document.getElementById("buscar-juego");
    var salida = document.getElementById("resultado-filtros");
    var quitarTildes = function (t) { return t.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase(); };
    var filtrar = function () {
      var texto = quitarTildes(caja.value.trim());
      var modo = (panel.querySelector('input[name="modo"]:checked') || {}).value || "";
      var pedidas = Array.prototype.map.call(panel.querySelectorAll('input[name="acc"]:checked'), function (c) { return c.value; });
      var plataformas = Array.prototype.map.call(panel.querySelectorAll('input[name="plat"]:checked'), function (c) { return c.value; });
      var castellano = panel.querySelector('input[name="castellano"]:checked');
      var visibles = 0;
      juegos.forEach(function (li) {
        var nombre = quitarTildes(li.querySelector(".boton-desplegar").textContent);
        var acc = (li.getAttribute("data-acc") || "").split(" ");
        var plat = (li.getAttribute("data-plat") || "").split(" ");
        var ok = (!texto || nombre.indexOf(texto) !== -1) &&
                 (!modo || li.getAttribute("data-modo") === modo) &&
                 pedidas.every(function (p) { return acc.indexOf(p) !== -1; }) &&
                 (!plataformas.length || plataformas.some(function (p) { return plat.indexOf(p) !== -1; })) &&
                 (!castellano || li.getAttribute("data-castellano") === "si");
        li.hidden = !ok;
        if (ok) visibles++;
      });
      var activos = (modo ? 1 : 0) + pedidas.length + plataformas.length + (castellano ? 1 : 0);
      if (botonFiltros) {
        botonFiltros.textContent = activos ? (EN ? "Filters (" + activos + " on)" : "Filtros (" + activos + (activos === 1 ? " activo)" : " activos)")) : (EN ? "Filters" : "Filtros");
      }
      if (quitar) quitar.hidden = !activos;
      var aviso = activos && texto ? (EN ? " Remember you also have filters on." : " Recuerda que también tienes filtros puestos.") : "";
      salida.textContent = visibles === juegos.length ? "" :
        (visibles === 0 ? (EN ? "No games match your search." : "Ningún juego coincide con la búsqueda.") + aviso :
         (visibles === 1 ? (EN ? "1 game found." : "1 juego encontrado.") : visibles + (EN ? " games found." : " juegos encontrados.")));
    };
    var botonFiltros = panel.querySelector(".boton-filtros");
    var quitar = document.getElementById("quitar-filtros");
    if (quitar) quitar.addEventListener("click", function () {
      panel.querySelectorAll('#panel-filtros input[type="checkbox"]').forEach(function (c) { c.checked = false; });
      var todos = panel.querySelector('input[name="modo"][value=""]'); if (todos) todos.checked = true;
      filtrar();
      if (botonFiltros) botonFiltros.focus();
    });
    caja.addEventListener("input", filtrar);
    caja.addEventListener("search", filtrar);
    panel.addEventListener("change", filtrar);
    filtrar();
  }

  var cuenta = document.getElementById("cuenta-atras");
  if (cuenta) {
    var inicio = Date.parse(cuenta.getAttribute("data-desde"));
    var fin = Date.parse(cuenta.getAttribute("data-hasta"));
    var dos = function (n) { return (n < 10 ? "0" : "") + n; };
    var pintar = function () {
      var ahora = Date.now();
      if (ahora >= fin) { cuenta.hidden = true; clearInterval(reloj); return; }
      cuenta.hidden = false;
      if (ahora >= inicio) {
        cuenta.textContent = EN ? "🎂 Today is Sergio’s birthday. Happy 40th!" : "🎂 ¡Hoy es el cumpleaños de Sergio! ¡Felices 40!";
        return;
      }
      var t = Math.floor((inicio - ahora) / 1000);
      var d = Math.floor(t / 86400), h = Math.floor(t % 86400 / 3600), m = Math.floor(t % 3600 / 60), sg = t % 60;
      var partes = (d ? d + (EN ? " d " : " d ") : "") + h + " h " + dos(m) + " min " + dos(sg) + " s";
      cuenta.textContent = EN ? "Countdown to Sergio’s birthday: " + partes : "Cuenta atrás para el cumpleaños de Sergio: " + partes;
    };
    var reloj = setInterval(pintar, 1000);
    pintar();
  }

  if (document.documentElement.classList.contains("antes")) {
    var apertura = Date.UTC(2026, 11, 23, 23);
    var pantalla = document.createElement("div");
    pantalla.className = "pantalla-cuenta";
    pantalla.innerHTML = '<img src="' + BASE_WEB + 'logo.png" alt="" width="160" height="160">' +
      '<h1>Videociegos</h1>' +
      '<p class="pantalla-sub">' + (EN ? "Coming very soon…" : "Muy pronto…") + '</p>' +
      '<p class="pantalla-reloj" role="timer"></p>';
    var idioma = document.querySelector(".cambio-idioma");
    if (idioma) {
      var copia = idioma.cloneNode(true);
      copia.classList.add("idioma-pantalla");
      pantalla.insertBefore(copia, pantalla.firstChild);
    }
    document.body.appendChild(pantalla);
    var relojP = pantalla.querySelector(".pantalla-reloj");
    var cero = function (n) { return (n < 10 ? "0" : "") + n; };
    var tic = function () {
      var t = Math.ceil((apertura - Date.now()) / 1000);
      if (t <= 0) {
        clearInterval(intervalo);
        pantalla.remove();
        document.documentElement.classList.remove("antes");
        var h1 = document.querySelector("main h1, h1");
        if (h1) { h1.setAttribute("tabindex", "-1"); h1.focus(); }
        return;
      }
      var h = Math.floor(t / 3600), m = Math.floor(t % 3600 / 60), sg = t % 60;
      var u = function (n, es1, esN, en1, enN) { return n + " " + (n === 1 ? (EN ? en1 : es1) : (EN ? enN : esN)); };
      var hablado = (EN ? "" : "Quedan ") + u(h, "hora", "horas", "hour", "hours") + " " + u(m, "minuto", "minutos", "minute", "minutes") + " " + u(sg, "segundo", "segundos", "second", "seconds") + (EN ? " to go" : "");
      relojP.innerHTML = '<span aria-hidden="true">' + h + ":" + cero(m) + ":" + cero(sg) + '</span><span class="solo-lector">' + hablado + '</span>';
    };
    var intervalo = setInterval(tic, 1000);
    tic();
  }
})();
