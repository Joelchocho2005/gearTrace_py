// Service worker de la PWA del cliente: SOLO cachea estáticos (CSS, JS, fuentes, iconos).
// Las páginas y los datos siempre van a la red (a la API), nunca se sirven desde la caché.
const CACHE = "geartrace-estaticos-v1";
const ESTATICOS = [
  "/static/css/geartrace.css",
  "/static/js/htmx.min.js",
  "/static/js/geartrace.js",
  "/static/fonts/inter-latin-400-normal.woff2",
  "/static/fonts/inter-latin-500-normal.woff2",
  "/static/fonts/inter-latin-600-normal.woff2",
  "/static/fonts/inter-latin-700-normal.woff2",
  "/pwa/iconos/icono-192.png",
  "/pwa/iconos/icono-512.png",
];

self.addEventListener("install", (evento) => {
  evento.waitUntil(caches.open(CACHE).then((cache) => cache.addAll(ESTATICOS)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", (evento) => {
  evento.waitUntil(
    caches.keys()
      .then((nombres) => Promise.all(nombres.filter((n) => n !== CACHE).map((n) => caches.delete(n))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (evento) => {
  const url = new URL(evento.request.url);
  const esEstatico = evento.request.method === "GET" && url.origin === self.location.origin &&
    (url.pathname.startsWith("/static/") || url.pathname.startsWith("/pwa/"));
  if (!esEstatico) return;  // todo lo demás: red directa (sin caché)
  evento.respondWith(
    caches.match(evento.request).then((guardada) => guardada || fetch(evento.request).then((respuesta) => {
      const copia = respuesta.clone();
      caches.open(CACHE).then((cache) => cache.put(evento.request, copia));
      return respuesta;
    }))
  );
});
