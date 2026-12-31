// Run after adding or renaming files: node tools/make-offline.js
const fs = require('fs'), path = require('path'), root = path.join(__dirname, '..');
const walk = d => fs.readdirSync(path.join(root, d), { withFileTypes: true }).flatMap(e => e.isDirectory() ? walk(d + e.name + '/') : [d + e.name]);
const files = ['index.html', 'day.html', 'plan.html', 'print.html', ...['css/', 'js/', 'data/', 'img/', 'fonts/'].flatMap(walk)].filter(f => !f.endsWith('.txt'));
fs.writeFileSync(path.join(root, 'sw.js'), `// Made by tools/make-offline.js. Uses the network first, and the saved copy when offline.
var CACHE = 'story-squad-1', FILES = ${JSON.stringify(['./', ...files])};
self.addEventListener('install', function (e) { self.skipWaiting(); e.waitUntil(caches.open(CACHE).then(function (c) { return c.addAll(FILES); })); });
self.addEventListener('fetch', function (e) {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(fetch(e.request).then(function (r) {
    if (r.ok) { var copy = r.clone(); caches.open(CACHE).then(function (c) { c.put(e.request.url.split('?')[0], copy); }); }
    return r;
  }).catch(function () { return caches.match(e.request, { ignoreSearch: true }); }));
});
`);
console.log(files.length + ' files saved for offline use');
