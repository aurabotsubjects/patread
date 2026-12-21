// Network first, so updates arrive; the saved copy is used when wifi drops.
const CACHE = 'lantern-v6';
const FILES = ['./','index.html','style.css','app.js','config.js','art/home-banner.webp','art/level-a.webp','art/level-b.webp','art/level-c.webp','art/logo.webp','art/pip-happy.webp','art/pip-think.webp','art/pip.webp','art/strand-comprehension.webp','art/strand-connections.webp','art/strand-critical.webp','art/strand-demands.webp','art/strand-text-form.webp','art/strand-vocabulary.webp','art/icon-180.png','content.js','lesson.js','content/w01-d1.json','review.html','manifest.webmanifest',
  'assets/fonts/outfit-800.woff2','assets/fonts/lexend-400.woff2','assets/fonts/lexend-700.woff2','assets/fonts/lexend-ext-400.woff2','assets/fonts/lexend-ext-700.woff2'];
self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES))));
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(fetch(e.request).then(res => {
    if (res.ok) { const copy = res.clone(); e.waitUntil(caches.open(CACHE).then(c => c.put(e.request, copy))); }
    return res;
  }).catch(() => caches.match(e.request)));
});
