// Network first, so updates arrive; the saved copy is used when wifi drops.
const CACHE = 'lantern-v10';
const FILES = ['./','index.html','style.css','app.js','config.js','art/home-banner.webp','art/level-a.webp','art/level-b.webp','art/level-c.webp','art/logo.webp','art/pip-happy.webp','art/pip-think.webp','art/pip.webp','art/strand-comprehension.webp','art/strand-connections.webp','art/strand-critical.webp','art/strand-demands.webp','art/strand-text-form.webp','art/strand-vocabulary.webp','art/icon-180.png','art/frame.webp','art/lantern.webp','art/parchment.webp','art/quiz-backdrop.webp','art/scroll-charcoal.webp','art/scroll-cream.webp','art/scroll-gold.webp','art/scroll-orange.webp','art/scroll-red.webp','art/scroll-teal.webp','art/slide-calm.webp','art/slide-dawn.webp','art/slide-tense.webp','art/splat-1.webp','art/splat-2.webp','art/splat-3.webp','art/splat-4.webp','art/splat-5.webp','art/splat-6.webp','art/sprite-01.webp','art/sprite-02.webp','art/sprite-03.webp','art/sprite-04.webp','art/sprite-05.webp','art/sprite-06.webp','art/sprite-07.webp','art/sprite-08.webp','art/sprite-09.webp','art/sprite-10.webp','art/sprite-11.webp','art/sprite-12.webp','art/sprite-13.webp','art/sprite-14.webp','art/sprite-15.webp','art/sprite-16.webp','art/sprite-17.webp','art/sprite-18.webp','art/sprite-19.webp','art/sprite-20.webp','art/sprite-21.webp','art/sprite-22.webp','art/sprite-23.webp','art/sprite-24.webp','art/sprite-25.webp','art/sprite-26.webp','art/sprite-27.webp','art/sprite-28.webp','art/sprite-29.webp','art/sprite-30.webp','art/sprite-31.webp','art/sprite-32.webp','art/sprite-33.webp','art/sprite-34.webp','art/sprite-35.webp','art/sprite-36.webp','art/sprite-37.webp','art/sprite-38.webp','art/stamp.webp','content.js','lesson.js','quiz.js','content/w01-d1.json','content/w01-d2.json','content/w01-d3.json','content/w01-d5.json','content/w01-quiz.json','content/w01-d4.json','review.html','manifest.webmanifest',
  'assets/fonts/spacemono-regular.ttf',
  'assets/fonts/spacemono-bold.ttf',
  'assets/fonts/spacemono-italic.ttf',
  'assets/fonts/spacemono-bolditalic.ttf'];
self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES))));
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(fetch(e.request).then(res => {
    if (res.ok) { const copy = res.clone(); e.waitUntil(caches.open(CACHE).then(c => c.put(e.request, copy))); }
    return res;
  }).catch(() => caches.match(e.request)));
});
