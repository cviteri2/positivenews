(function () {
  "use strict";

  var map = L.map("map", { worldCopyJump: true, minZoom: 2 }).setView([15, -60], 3);

  L.tileLayer("https://{s}.basemaps.cartocdn.com/light_nolabels/{z}/{x}/{y}{r}.png", {
    attribution:
      '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors ' +
      '&copy; <a href="https://carto.com/attributions">CARTO</a>',
    subdomains: "abcd",
    maxZoom: 19,
  }).addTo(map);

  var countriesData = {};
  var curiosidadesData = {};
  var noticiasData = { paises: {} };
  var geoLayer = null;
  var isTouchDevice = window.matchMedia("(pointer: coarse)").matches;
  var pendingTapIso = null;

  var splitView = document.getElementById("split-view");
  var splitBackdrop = document.getElementById("split-view-backdrop");
  var splitClose = document.getElementById("split-view-close");

  function numberFormatEs(n) {
    if (typeof n !== "number") return "—";
    return n.toLocaleString("es-ES");
  }

  function tooltipHtml(iso2) {
    var info = countriesData[iso2];
    if (!info) {
      return '<div class="c-tooltip"><strong>Sin datos disponibles</strong></div>';
    }
    return (
      '<div class="c-tooltip">' +
      '<img class="c-tooltip__flag" src="' + info.bandera + '" alt="">' +
      '<div class="c-tooltip__text">' +
      "<strong>" + info.nombre + "</strong>" +
      '<span>Población: ' + numberFormatEs(info.poblacion) + "</span>" +
      (isTouchDevice ? '<span class="c-tooltip__hint">Toca de nuevo para ver más</span>' : "") +
      "</div></div>"
    );
  }

  function isCovered(iso2) {
    return Object.prototype.hasOwnProperty.call(curiosidadesData, iso2);
  }

  function renderCuriosidades(iso2) {
    var container = document.getElementById("content-curiosidades");
    if (!isCovered(iso2)) {
      container.innerHTML = comingSoonHtml();
      return;
    }
    var c = curiosidadesData[iso2];
    container.innerHTML =
      '<dl class="fact-list">' +
      '<dt>Capital</dt><dd>' + escapeHtml(c.capital) + "</dd>" +
      '<dt>Idioma</dt><dd>' + escapeHtml(c.idioma) + "</dd>" +
      '<dt>Moneda</dt><dd>' + escapeHtml(c.moneda) + "</dd>" +
      "</dl>" +
      '<p class="fun-fact">' + escapeHtml(c.dato_curioso) + "</p>";
  }

  function renderNoticias(iso2) {
    var container = document.getElementById("content-noticias");
    if (!isCovered(iso2)) {
      container.innerHTML = comingSoonHtml();
      return;
    }
    var entry = noticiasData.paises && noticiasData.paises[iso2];
    var noticias = entry && entry.noticias ? entry.noticias : [];
    if (!noticias.length) {
      container.innerHTML =
        '<p class="empty-state">Todavía no hay noticias cargadas para este país esta semana. Vuelve pronto.</p>';
      return;
    }
    var semanaTxt = noticiasData.semana_inicio
      ? '<p class="week-label">Semana del ' + escapeHtml(noticiasData.semana_inicio) + "</p>"
      : "";
    var items = noticias
      .map(function (n) {
        return (
          '<article class="news-card">' +
          "<h4>" + escapeHtml(n.titulo) + "</h4>" +
          "<p>" + escapeHtml(n.resumen) + "</p>" +
          '<div class="news-card__meta">' +
          "<span>" + escapeHtml(n.fuente) + "</span>" +
          '<a href="' + escapeAttr(n.url) + '" target="_blank" rel="noopener noreferrer">Leer más →</a>' +
          "</div></article>"
        );
      })
      .join("");
    container.innerHTML = semanaTxt + items;
  }

  function comingSoonHtml() {
    return (
      '<div class="empty-state empty-state--soon">' +
      '<span class="empty-state__emoji">🌱</span>' +
      "<p><strong>Próximamente</strong></p>" +
      "<p>Este país todavía no está cubierto. El MVP arranca con los países de América " +
      "y se irá expandiendo.</p></div>"
    );
  }

  function escapeHtml(s) {
    if (s == null) return "";
    return String(s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function escapeAttr(s) {
    return escapeHtml(s).replace(/'/g, "&#39;");
  }

  function openSplitView(iso2) {
    var info = countriesData[iso2] || { nombre: iso2, bandera: "" };
    document.getElementById("split-view-flag").src = info.bandera || "";
    document.getElementById("split-view-flag").alt = info.nombre || "";
    document.getElementById("split-view-country-name").textContent = info.nombre || iso2;
    document.getElementById("split-view-country-sub").textContent = info.poblacion
      ? "Población: " + numberFormatEs(info.poblacion)
      : "";

    renderCuriosidades(iso2);
    renderNoticias(iso2);

    splitView.hidden = false;
    splitView.setAttribute("aria-hidden", "false");
    requestAnimationFrame(function () {
      splitView.classList.add("split-view--open");
    });
  }

  function closeSplitView() {
    splitView.classList.remove("split-view--open");
    splitView.setAttribute("aria-hidden", "true");
    pendingTapIso = null;
    setTimeout(function () {
      splitView.hidden = true;
    }, 200);
  }

  splitClose.addEventListener("click", closeSplitView);
  splitBackdrop.addEventListener("click", closeSplitView);
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && !splitView.hidden) closeSplitView();
  });

  function styleFor(iso2) {
    var covered = isCovered(iso2);
    return {
      color: "#2f6f4f",
      weight: 0.8,
      fillColor: covered ? "#7cc98f" : "#c9d6cf",
      fillOpacity: covered ? 0.55 : 0.35,
    };
  }

  function highlightStyle() {
    return { weight: 2, color: "#1f4d34", fillOpacity: 0.75 };
  }

  function onEachFeature(feature, layer) {
    var iso2 = feature.properties.iso2;

    layer.bindTooltip(tooltipHtml(iso2), { sticky: true, direction: "top", opacity: 0.95 });

    layer.on("mouseover", function () {
      if (!isTouchDevice) layer.setStyle(highlightStyle());
    });
    layer.on("mouseout", function () {
      if (!isTouchDevice) geoLayer.resetStyle(layer);
    });

    layer.on("click", function (e) {
      if (map._container) L.DomEvent.stopPropagation(e);

      if (isTouchDevice) {
        if (pendingTapIso !== iso2) {
          pendingTapIso = iso2;
          layer.openTooltip();
          return;
        }
      }
      openSplitView(iso2);
    });
  }

  function loadAll() {
    return Promise.all([
      fetch("/static/world.geojson").then(function (r) { return r.json(); }),
      fetch("/api/countries").then(function (r) { return r.json(); }),
      fetch("/api/curiosidades").then(function (r) { return r.json(); }),
      fetch("/api/noticias").then(function (r) { return r.json(); }),
    ]);
  }

  loadAll()
    .then(function (results) {
      var geojson = results[0];
      countriesData = results[1];
      curiosidadesData = results[2];
      noticiasData = results[3];

      geoLayer = L.geoJSON(geojson, {
        style: function (feature) {
          return styleFor(feature.properties.iso2);
        },
        onEachFeature: onEachFeature,
      }).addTo(map);
    })
    .catch(function (err) {
      console.error("Error cargando datos del mapa:", err);
    });
})();
