import { art, weeks, pics, scenes } from './config.js';
import { lesson, printPack } from './lesson.js';
import { planPage } from './plans.js';
import { host, join, paper } from './quiz.js';
import { classPage } from './class.js';
import { results, map } from './results.js';
import { settings } from './settings.js';
import { WEEKS, OPEN_WEEKS } from './weeks.js';
import * as fx from './fx.js';
const app = document.getElementById('app');
const colours = ['#ff7a2f','#e8402a','#ffb23f','#c22f1f','#ff9457'];
const still = fx.still;
document.getElementById('calm').onclick = () => fx.set('calm', !fx.get().calm);
fx.apply();

// Big heading whose letters spring in one by one; screen readers get the plain text.
function title(text) {
  let i = 0;
  const words = text.split(' ').map(w =>
    `<span class="word">${[...w].map(c => `<span style="--i:${i++}">${c}</span>`).join('')}</span>`).join(' ');
  return `<h1 aria-label="${text}"><span aria-hidden="true">${words}</span></h1>`;
}

// The landing hero is a flipbook of 12 frames (art/hero-01.webp to hero-12.webp) that loops without end.
// Play order: frame 3 (eyelids half closed) comes just before the closed frames 5 and 6, so the blink is open, half, closed, closed, mostly open, open.
const HERO_FRAMES = 12, HERO_FPS = 4.5, HERO_PINGPONG = false, HERO_ORDER = [1, 2, 4, 3, 5, 6, 7, 8, 9, 10, 11, 12];
function startHero() {
  const box = app.querySelector('.hero-anim');
  if (!box) return null;
  const frames = [...box.querySelectorAll('img')];
  let i = 0, p = 0, dir = 1, timer = 0, ready = false, seen = true;
  const show = n => { frames[i].classList.remove('on'); i = n; frames[i].classList.add('on'); };
  const step = n => { p = n; show(HERO_ORDER[p] - 1); };
  const tick = () => {
    if (HERO_PINGPONG) { if (p + dir < 0 || p + dir >= HERO_ORDER.length) dir = -dir; step(p + dir); } else step((p + 1) % HERO_ORDER.length);
  };
  const stop = () => { clearInterval(timer); timer = 0; };
  const play = () => { if (!timer && ready && seen && !document.hidden && !fx.still()) timer = setInterval(tick, 1000 / HERO_FPS); };
  const sync = () => { if (fx.still()) { stop(); step(0); } else play(); };
  const watcher = new IntersectionObserver(([e]) => { seen = e.isIntersecting; seen ? play() : stop(); });
  watcher.observe(box);
  addEventListener('lr:prefs', sync); document.addEventListener('visibilitychange', sync);
  Promise.all(frames.map(f => f.decode().catch(() => {}))).then(() => { ready = true; sync(); });
  return () => { stop(); watcher.disconnect(); removeEventListener('lr:prefs', sync); document.removeEventListener('visibilitychange', sync); };
}
function home() {
  const frames = Array.from({ length: HERO_FRAMES }, (_, i) => `<img src="art/hero-${String(i + 1).padStart(2, '0')}.webp" width="1400" height="711" alt=""${i ? '' : ' class="on" fetchpriority="high"'}>`).join('');
  return `<h1 class="sr-only">Ten lanterns to light</h1>
  <div class="hero-anim" role="img" aria-label="10 Lanterns to Light. Bible adventure for Years 5 to 6. A young traveller in a red scarf and white headband looks up and smiles. Choose a lit lantern to continue.">${frames}</div>
  <ol class="lanterns">${weeks.map((name, n) => {
    const style = `--c:${colours[n % 5]};--d:${n}`;
    const top = art.weeks[n] ? `<span class="poster"><img src="${art.weeks[n]}" alt="" width="800" height="1200" loading="lazy"><b>${n + 1}</b></span>` : `<span class="lamp"><b>${n + 1}</b></span>`;
    const inner = `${top}<strong>Week ${n + 1}</strong>
      <span>${name}</span>${n >= OPEN_WEEKS ? '<em>Locked</em>' : '<em>Open now</em>'}`;
    return `<li style="${style}">${n >= OPEN_WEEKS ? `<div class="card locked">${inner}</div>` : `<a class="card" href="#/week/${n + 1}">${inner}</a>`}</li>`;
  }).join('')}</ol>`;
}

const fl = (n, x, y, sz) => `<img class="fl" src="art/sprite-${n}.webp" alt="" style="--x:${x};--y:${y};--s:${sz}">`;
function week(n) {
  const W = WEEKS[n];
  return `<section class="hero2"><div class="txt"><small>Lantern Readers</small>${title('Week ' + n)}<p>${weeks[n - 1]}</p></div>
    <img class="heroart" src="${pics['pip-happy']}" alt="Pip the owl laughing">${fl('01', '48%', '12%', '4rem')}${fl('02', '60%', '55%', '2.4rem')}${fl('04', '88%', '8%', '3.2rem')}${fl('14', '40%', '70%', '2rem')}</section>
  <h2 class="sec">This week’s stories</h2>
  <div class="stories">${W.stories.map(([k, name, alt]) => `<figure><img src="${scenes[k]}" width="800" height="1200" alt="${alt}"><figcaption>${name}</figcaption></figure>`).join('')}</div>
  <h2 class="sec">This week’s lessons</h2>
  <ol class="days">${W.days.map(([d, w, t]) => `<li><a href="#/lesson/${n}/${d}"><b>${w}</b>${t}</a></li>`).join('')}
    ${W.quiz === false ? '' : `<li><a class="quiz" href="#/quiz/${n}"><b>Quiz ${n}</b>Run the Friday quiz</a></li>`}</ol>
  <p class="actions"><a class="go" href="#/print/${n}">Print the week’s readings</a> <a class="go" href="#/plan/${n}">Lesson plans and teacher guides</a> ${W.quiz === false ? '' : `<a class="go" href="#/results/${n}">Quiz results</a>`} <a class="go" href="#/map">Curriculum map</a> <a href="#/">Back to all weeks</a></p>`;
}

let leave;
let routed;   // no wipe on the first load
async function route() {
  leave?.(); leave = null;
  let matched = false;
  document.getElementById('class').hidden = location.hash.startsWith('#/join');
  const hash = location.hash, num = x => x ? Number(x) : 1;
  const qid = x => /p/.test(x) ? x : num(x);
  const routes = [
    [/^#\/week\/(\d+)$/, m => { const n = Number(m[1]); app.innerHTML = WEEKS[n] && n <= OPEN_WEEKS ? week(n) : home(); }],
    [/^#\/lesson(?:\/(\d+))?(?:\/(d[1-5]))?$/, m => lesson(app, m[2] || 'd1', num(m[1]))],
    [/^#\/plan(?:\/(\d+))?(?:\/(d[1-5]))?$/, m => planPage(app, m[2] || 'd1', num(m[1]))],
    [/^#\/print(?:\/(\d+))?$/, m => printPack(app, num(m[1]))],
    [/^#\/quiz(?:\/(\d+(?:p\d)?))?$/, m => host(app, qid(m[1]))],
    [/^#\/results(?:\/(\d+(?:p\d)?))?$/, m => results(app, qid(m[1]))],
    [/^#\/join\/(?:(\d+(?:p\d)?)\/)?(\w+)$/, m => join(app, m[2], qid(m[1]))],
    [/^#\/paper\/(\d+(?:p\d)?)$/, m => paper(app, qid(m[1]))],
    [/^#\/class$/, () => classPage(app)], [/^#\/settings$/, () => settings(app)], [/^#\/map$/, () => map(app)],
  ];
  for (const [re, fn] of routes) { const m = hash.match(re); if (m) { const out = await fn(m); if (typeof out === 'function') leave = out; matched = true; break; } }
  if (!matched) app.innerHTML = home();
  if (!leave) leave = startHero();
  scrollTo(0, 0);
  const h = app.querySelector('h1,h2');
  document.title = (h?.getAttribute('aria-label') || h?.textContent || 'Lantern Readers') + ' · Lantern Readers';
  if (routed && !still() && !location.hash.startsWith('#/join')) inkWipe();
  routed = true;
  if (!still()) app.animate([{ opacity: 0, transform: 'translateY(14px)' }, { opacity: 1, transform: 'none' }], { duration: 320, easing: 'ease-out' });
}
addEventListener('hashchange', async () => { await route(); app.focus({ preventScroll: true }); });
route();

// A band of ink crosses the screen as the page changes. It never blocks clicks.
function inkWipe() {
  const d = document.createElement('div');
  d.className = 'wipe'; d.setAttribute('aria-hidden', 'true'); document.body.append(d);
  setTimeout(() => d.remove(), 500);
}
// Week and lesson title cards: the art, lanterns and backdrop move at different speeds with the pointer.
app.addEventListener('pointermove', e => {
  const hero = e.target.closest?.('.hero2,.titlecard');
  if (!hero || still() || e.pointerType === 'touch') return;
  const r = hero.getBoundingClientRect();
  hero.style.setProperty('--px', ((e.clientX - r.left) / r.width - .5).toFixed(3)); hero.style.setProperty('--py', ((e.clientY - r.top) / r.height - .5).toFixed(3));
});
// Buttons tilt up to 6 degrees, like the cards.
app.addEventListener('pointermove', e => {
  const b = e.target.closest?.('button,.go');
  if (!b || still() || e.pointerType === 'touch') return;
  const r = b.getBoundingClientRect();
  b.style.setProperty('--tilt', (((e.clientX - r.left) / r.width - .5) * 12).toFixed(1) + 'deg');
});
// Cards tilt toward the pointer, up to 6 degrees.
app.addEventListener('pointermove', e => {
  const card = e.target.closest('a.card');
  if (!card || still() || e.pointerType === 'touch') return;
  const r = card.getBoundingClientRect();
  card.style.setProperty('--ry', `${((e.clientX - r.left) / r.width - .5) * 12}deg`);
  card.style.setProperty('--rx', `${(.5 - (e.clientY - r.top) / r.height) * 12}deg`);
});

if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js');
