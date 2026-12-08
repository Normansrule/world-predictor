// World Predictor service worker: the app works offline after one visit.
// App files are served cache-first; the data file is network-first so new forecasts show up.
const CACHE = "world-predictor-v51";
const SHELL = ["./", "index.html", "manifest.webmanifest", "assets/icon.svg", "assets/banner-light.svg", "assets/banner-dark.svg",
  "app/", "app/index.html", "app/embed.html", "app/css/app.css", "app/vendor/anime.umd.min.js", "app/js/motion.js", "app/js/charts.js", "app/js/trace.js", "app/js/lab.js", "app/js/studio.js", "app/js/advice.js", "app/js/series.js", "app/js/markets.js", "app/js/stocks.js", "app/js/monitor.js", "app/js/terminal.js", "app/js/year.js", "app/js/events.js", "app/js/calendar.js", "app/js/compare.js", "app/js/hype.js", "app/js/spikes.js", "app/js/city.js", "app/js/three.js", "app/js/record.js", "app/js/race.js", "app/js/fastlane.js", "app/js/share.js", "app/js/today.js", "app/vendor/zzfx.js", "app/js/arcade.js", "app/js/play.js", "app/js/app.js", "app/js/offline.js",
  "app/data/data.js", "app/data/pipeline.js"];

self.addEventListener("install", (e) => e.waitUntil(caches.open(CACHE).then((c) => c.addAll(SHELL)).then(() => self.skipWaiting())));
self.addEventListener("activate", (e) => e.waitUntil(
  caches.keys().then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener("fetch", (e) => {
  const url = new URL(e.request.url);
  if (e.request.method !== "GET" || url.origin !== location.origin) return;
  if (url.pathname.endsWith("/data/data.js") || url.pathname.includes("/data/lazy/")) {  // data: network first, so new forecasts show up
    e.respondWith(fetch(e.request).then((r) => { const copy = r.clone(); caches.open(CACHE).then((c) => c.put(e.request, copy)); return r; })
      .catch(() => caches.match(e.request)));
    return;
  }
  e.respondWith(caches.match(e.request).then((hit) => hit || fetch(e.request)));
});
