// Offline support: the app shell and the reading plan are cached on install; code is network-first
// (updates land on the next visit), images/audio are cache-first. Only same-origin files and web fonts are touched.
const CACHE = "fba365-v2";
const V = "?v=2";
const CORE = ["./", "./index.html", "./manifest.webmanifest", "./css/app.css" + V,
  ...["main", "content", "storage", "context", "progress", "badges", "backup", "audio", "fx", "ui", "views", "views-day", "views-journal", "views-more", "views-quiz", "quiz"].map(m => `./js/${m}.js${V}`),
  "./data/year-plan.json", "./data/weeks.json", "./data/quizzes.json",
  "./assets/img/hero-family.webp", "./assets/img/title-art.webp", "./assets/img/realm-1.webp", "./assets/img/icon-192.png"];

self.addEventListener("install", e => {
  self.skipWaiting();
  e.waitUntil(caches.open(CACHE).then(c => Promise.all(CORE.map(u => c.add(u).catch(() => {})))));
});
self.addEventListener("activate", e => e.waitUntil(
  caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));

self.addEventListener("fetch", e => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  const fonts = /fonts\.(googleapis|gstatic)\.com$/.test(url.host);
  if (url.origin !== location.origin && !fonts) return;
  const isAsset = fonts || /\/assets\//.test(url.pathname);
  const put = res => { if (res.ok || res.type === "opaque") { const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); } return res; };
  if (isAsset) {
    e.respondWith(caches.match(req).then(hit => hit || fetch(req).then(put)));
  } else {
    e.respondWith(fetch(req).then(put).catch(() => caches.match(req, { ignoreSearch: url.pathname.endsWith(".json") })
      .then(hit => hit || (req.mode === "navigate" ? caches.match("./index.html") : Response.error()))));
  }
});
