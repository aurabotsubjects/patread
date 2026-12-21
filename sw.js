// Network first, so updates arrive; the saved copy is used when wifi drops.
const CACHE = 'lantern-v5';
const FILES = ['./','index.html','style.css','app.js','config.js','art/home-banner.webp','content.js','lesson.js','content/w01-d1.json','review.html','manifest.webmanifest',
  'assets/fonts/outfit-800.woff2','assets/fonts/lexend-400.woff2','assets/fonts/lexend-700.woff2','assets/fonts/lexend-ext-400.woff2','assets/fonts/lexend-ext-700.woff2'];
self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES))));
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(fetch(e.request).then(res => {
    if (res.ok) { const copy = res.clone(); e.waitUntil(caches.open(CACHE).then(c => c.put(e.request, copy))); }
    return res;
  }).catch(() => caches.match(e.request)));
});
