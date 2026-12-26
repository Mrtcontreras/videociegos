(function () {
  var EN = (document.documentElement.lang || "").indexOf("en") === 0;
  var BASE = document.currentScript ? new URL(".", document.currentScript.src).href : "";
  var form = document.getElementById("form-test");
  var zona = document.getElementById("resultado-test");
  if (!form || !zona) return;
  var T = EN ? {
    titulo: "Your recommendations", cargando: "Looking for games…", error: "The game list couldn’t be loaded. Please try again.",
    sinTema: "No game matches the themes you chose and everything else you need, but these ones do tick all your other boxes:",
    nada: "No game meets all of that at the moment. Try unticking an accessibility feature, adding a platform or allowing mods.",
    ver: "See full profile", otra: "Start the test again", uno: "We recommend 1 game:", varios: " games we recommend:", sig: "Next", ant: "Back", porque: "Why: "
  } : {
    titulo: "Tus recomendaciones", cargando: "Buscando juegos…", error: "No se ha podido cargar la lista de juegos. Inténtalo de nuevo.",
    sinTema: "Ningún juego encaja con las temáticas que has elegido y con todo lo demás que necesitas, pero estos cumplen todo lo demás:",
    nada: "Ahora mismo ningún juego cumple todo eso. Prueba a quitar alguna opción de accesibilidad, añadir una plataforma o aceptar mods.",
    ver: "Ver la ficha completa", otra: "Volver a hacer el test", uno: "Te recomendamos 1 juego:", varios: " juegos que te recomendamos:", sig: "Siguiente", ant: "Anterior", porque: "Por qué: "
  };
  var NOMBRES = EN ? {
    aventura: "adventure", accion: "action-adventure", lucha: "fighting", conduccion: "racing", rol: "role-playing", roguelike: "roguelike",
    estrategia: "strategy", simulacion: "simulation and building", cartas: "cards", terror: "horror", misterio: "mystery", musical: "musical", puzles: "puzzles",
    narrador: "reads menus and text", ad: "audio description", navegacion: "navigation help", sonidos: "sound cues",
    ps: "PlayStation", xbox: "Xbox", switch: "Switch", pc: "computer", movil: "phone", mod: "with a mod", original: "no mods needed", castellano: "Spanish voices"
  } : {
    aventura: "aventura", accion: "acción y aventura", lucha: "lucha", conduccion: "conducción", rol: "rol", roguelike: "roguelike",
    estrategia: "estrategia", simulacion: "simulación y construcción", cartas: "cartas", terror: "terror", misterio: "misterio", musical: "musical", puzles: "puzles",
    narrador: "lee menús y textos", ad: "audiodescripción", navegacion: "ayuda para moverte", sonidos: "sonidos de ayuda",
    ps: "PlayStation", xbox: "Xbox", switch: "Switch", pc: "ordenador", movil: "móvil", mod: "con mod", original: "sin mods", castellano: "voces en castellano"
  };
  var lista = function (arr) {
    if (arr.length < 2) return arr.join("");
    return arr.slice(0, -1).join(", ") + (EN ? " and " : " y ") + arr[arr.length - 1];
  };
  var pasos = Array.prototype.slice.call(form.querySelectorAll(".paso-test"));
  var enviar = form.querySelector('button[type="submit"]');
  var actual = 0;
  var mostrar = function (n, enfocar) {
    actual = n;
    pasos.forEach(function (f, i) { f.hidden = i !== n; });
    if (enfocar) { var primero = pasos[n].querySelector("input"); if (primero) primero.focus(); }
  };
  pasos.forEach(function (f, i) {
    var nav = document.createElement("div");
    nav.className = "nav-test";
    if (i > 0) {
      var a = document.createElement("button"); a.type = "button"; a.className = "boton-paso secundario"; a.textContent = T.ant;
      a.addEventListener("click", function () { mostrar(i - 1, true); }); nav.appendChild(a);
    }
    if (i < pasos.length - 1) {
      var b = document.createElement("button"); b.type = "button"; b.className = "boton-paso"; b.textContent = T.sig;
      b.addEventListener("click", function () { mostrar(i + 1, true); }); nav.appendChild(b);
    } else if (enviar) { nav.appendChild(enviar); }
    f.appendChild(nav);
  });
  mostrar(0, false);
  var marcados = function (nombre) {
    return Array.prototype.map.call(form.querySelectorAll('input[name="' + nombre + '"]:checked'), function (i) { return i.value; });
  };
  var juegos = null;
  var cargar = function () {
    if (juegos) return Promise.resolve(juegos);
    return fetch("juegos-recomendados.html").then(function (r) { return r.text(); }).then(function (html) {
      var doc = new DOMParser().parseFromString(html, "text/html");
      juegos = Array.prototype.map.call(doc.querySelectorAll("li.tarjeta[id]"), function (li) {
        var parrafos = li.querySelectorAll(":scope > p");
        var resumen = "";
        for (var i = 0; i < parrafos.length; i++) {
          if (!parrafos[i].className) { resumen = parrafos[i].textContent.trim(); break; }
        }
        var etq = li.querySelector(".etiquetas-juego"), plat = li.querySelector(".plataformas-juego");
        return {
          id: li.id, nombre: li.querySelector(".boton-desplegar").textContent.trim(),
          temas: (li.getAttribute("data-tema") || "").split(" "), acc: (li.getAttribute("data-acc") || "").split(" "),
          plat: (li.getAttribute("data-plat") || "").split(" "), modo: li.getAttribute("data-modo"),
          castellano: li.getAttribute("data-castellano") === "si",
          resumen: resumen, etiquetas: etq ? etq.textContent.trim() : "", plataformas: plat ? plat.textContent.trim() : ""
        };
      });
      return juegos;
    });
  };
  var tarjeta = function (j, temas, plats, acc, mods, cast) {
    var motivos = [];
    var t = temas.filter(function (x) { return j.temas.indexOf(x) > -1; }).map(function (x) { return NOMBRES[x]; });
    if (t.length) motivos.push(lista(t));
    var a = acc.map(function (x) { return NOMBRES[x]; });
    if (a.length) motivos.push(lista(a));
    var p = (plats.length ? plats.filter(function (x) { return j.plat.indexOf(x) > -1; }) : j.plat).map(function (x) { return NOMBRES[x] || x; });
    if (p.length) motivos.push((EN ? "on " : "en ") + lista(p));
    motivos.push(NOMBRES[j.modo]);
    if (cast) motivos.push(NOMBRES.castellano);
    var li = document.createElement("li");
    li.className = "tarjeta resultado-juego";
    li.innerHTML = '<img class="icono-juego" src="' + BASE + 'iconos/' + j.id + '.svg" alt="" width="48" height="48">' +
      '<h3><a href="juegos-recomendados.html#' + j.id + '"></a></h3><p class="resumen"></p><p class="porque"></p>';
    li.querySelector("h3 a").textContent = j.nombre;
    li.querySelector(".resumen").textContent = j.resumen;
    li.querySelector(".porque").textContent = T.porque + motivos.join("; ") + ".";
    return li;
  };
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var temas = marcados("tema"), plats = marcados("plat"), acc = marcados("acc");
    var mods = (form.querySelector('input[name="mods"]:checked') || {}).value;
    var cast = !!form.querySelector('input[name="castellano"]:checked');
    zona.hidden = false;
    zona.innerHTML = '<h2 id="titulo-resultado" tabindex="-1">' + T.titulo + '</h2><p>' + T.cargando + '</p>';
    cargar().then(function (lista) {
      var validos = lista.filter(function (j) {
        if (plats.length && !plats.some(function (p) { return j.plat.indexOf(p) > -1; })) return false;
        if (mods === "no" && j.modo === "mod") return false;
        if (cast && !j.castellano) return false;
        return acc.every(function (a) { return j.acc.indexOf(a) > -1; });
      });
      var puntua = function (j) { return temas.filter(function (t) { return j.temas.indexOf(t) > -1; }).length; };
      var elegidos = temas.length ? validos.filter(function (j) { return puntua(j) > 0; }) : validos.slice();
      elegidos.sort(function (a, b) { return puntua(b) - puntua(a); });
      var aviso = "";
      if (!elegidos.length && validos.length) { elegidos = validos; aviso = T.sinTema; }
      zona.innerHTML = '<h2 id="titulo-resultado" tabindex="-1">' + T.titulo + '</h2>';
      var p = document.createElement("p");
      if (!elegidos.length) p.textContent = T.nada;
      else p.textContent = aviso || (elegidos.length === 1 ? T.uno : elegidos.length + T.varios);
      zona.appendChild(p);
      if (elegidos.length) {
        var ul = document.createElement("ul");
        ul.className = "tarjetas resultados-test";
        elegidos.forEach(function (j) { ul.appendChild(tarjeta(j, temas, plats, acc, mods, cast)); });
        zona.appendChild(ul);
      }
      var otra = document.createElement("button");
      otra.type = "button"; otra.className = "boton boton-otra"; otra.textContent = T.otra;
      otra.addEventListener("click", function () {
        form.reset(); zona.hidden = true; zona.innerHTML = "";
        mostrar(0, true);
      });
      zona.appendChild(otra);
      document.getElementById("titulo-resultado").focus();
    }).catch(function () {
      zona.innerHTML = '<h2 id="titulo-resultado" tabindex="-1">' + T.titulo + '</h2><p>' + T.error + '</p>';
      document.getElementById("titulo-resultado").focus();
    });
  });
})();
