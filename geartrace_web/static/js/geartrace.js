// GearTrace · comportamiento mínimo de la página (sin frameworks; HTMX hace las llamadas).
// - Menú desplegable en pantallas angostas: «Menú» lo abre; «Cerrar menú» o Escape lo cierran y el
//   foco vuelve al botón que lo abrió (estándar v1.2, sección 6).
// - Resalta en la tabla la fila de la orden elegida (VistaEmitirFacturaInterna).
(function () {
  "use strict";

  function lateral() { return document.getElementById("barraLateral"); }
  function abrir() { return document.getElementById("abrirMenu"); }

  function abrirMenu() {
    var barra = lateral();
    if (!barra) return;
    barra.setAttribute("data-abierta", "true");
    abrir().setAttribute("aria-expanded", "true");
    var cerrar = document.getElementById("cerrarMenu");
    if (cerrar) cerrar.focus();
  }

  function cerrarMenu() {
    var barra = lateral();
    if (!barra || barra.getAttribute("data-abierta") !== "true") return;
    barra.setAttribute("data-abierta", "false");
    abrir().setAttribute("aria-expanded", "false");
    abrir().focus();
  }

  function marcarFilaSeleccionada() {
    var campo = document.getElementById("txtCodigoOrdenSeleccionada");
    var codigo = campo ? campo.value.trim().toUpperCase() : "";
    document.querySelectorAll("#tablaOrdenesPendientes tr[data-codigo]").forEach(function (fila) {
      fila.setAttribute("aria-selected", String(codigo !== "" && fila.getAttribute("data-codigo") === codigo));
    });
  }

  document.addEventListener("click", function (evento) {
    if (evento.target.closest("#abrirMenu")) abrirMenu();
    else if (evento.target.closest("#cerrarMenu")) cerrarMenu();
  });
  document.addEventListener("keydown", function (evento) {
    if (evento.key === "Escape") cerrarMenu();
  });
  document.addEventListener("htmx:afterSettle", marcarFilaSeleccionada);
  document.addEventListener("DOMContentLoaded", marcarFilaSeleccionada);

  // PWA (geartrace_movil): el service worker solo cachea estáticos
  if (document.documentElement.hasAttribute("data-pwa") && "serviceWorker" in navigator) {
    window.addEventListener("load", function () { navigator.serviceWorker.register("/sw.js"); });
  }
})();
