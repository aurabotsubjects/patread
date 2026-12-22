import { art, weeks, pics, scenes } from './config.js';
import { lesson, printPack } from './lesson.js';
import { planPage } from './plans.js';
import { host, join } from './quiz.js';
import { classPage } from './class.js';
import { results, map } from './results.js';
import { settings } from './settings.js';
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

function home() {
  const banner = art.homeBanner ? `<img src="${art.homeBanner}" width="1672" height="941" alt="A young traveller on a hill road watches ten glowing lanterns rise into a sunset sky.">` : '';
  return `<section class="hero banner"><div>${title('Ten lanterns to light')}
    <p>Bible adventures for Years 5 and 6. Choose a lit lantern to begin.</p></div>${banner}</section>
  <ol class="lanterns">${weeks.map((name, n) => {
    const style = `--c:${colours[n % 5]};--d:${n}`;
    const top = art.weeks[n] ? `<span class="poster"><img src="${art.weeks[n]}" alt="" width="800" height="1200" loading="lazy"><b>${n + 1}</b></span>` : `<span class="lamp"><b>${n + 1}</b></span>`;
    const inner = `${top}<strong>Week ${n + 1}</strong>
      <span>${name}</span>${n ? '<em>Locked</em>' : '<em>Open now</em>'}`;
    return `<li style="${style}">${n ? `<div class="card locked">${inner}</div>` : `<a class="card" href="#/week/1">${inner}</a>`}</li>`;
  }).join('')}</ol>`;
}

const fl = (n, x, y, sz) => `<img class="fl" src="art/sprite-${n}.webp" alt="" style="--x:${x};--y:${y};--s:${sz}">`;
const DAYLIST = [['d1', 'Mon', 'Show what you can do'], ['d2', 'Tue', 'Find what the text says'], ['d3', 'Wed', 'Headings and captions'], ['d4', 'Thu', 'Word parts'], ['d5', 'Fri', 'Prove it, then Quiz 1']];
function week() {
  return `<section class="hero2"><div class="txt"><small>Lantern Readers</small>${title('Week 1')}<p>${weeks[0]}</p></div>
    <img class="heroart" src="${pics['pip-happy']}" alt="Pip the owl laughing">${fl('01', '48%', '12%', '4rem')}${fl('02', '60%', '55%', '2.4rem')}${fl('04', '88%', '8%', '3.2rem')}${fl('14', '40%', '70%', '2rem')}</section>
  <h2 class="sec">This week’s stories</h2>
  <div class="stories">
    <figure><img src="${scenes.goliath}" width="800" height="1200" alt="David stands with his sling while Goliath towers behind him."><figcaption>David and Goliath</figcaption></figure>
    <figure><img src="${scenes.jericho}" width="800" height="1200" alt="Priests blow rams’ horns beside the walls of Jericho."><figcaption>The Fall of Jericho</figcaption></figure>
  </div>
  <h2 class="sec">This week’s lessons</h2>
  <ol class="days">${DAYLIST.map(([d, w, t]) => `<li><a href="#/lesson/${d}"><b>${w}</b>${t}</a></li>`).join('')}
    <li><a class="quiz" href="#/quiz"><b>Quiz 1</b>Run the Friday quiz</a></li></ol>
  <p class="actions"><a class="go" href="#/print">Print the week’s readings</a> <a class="go" href="#/plan">Lesson plans and teacher guides</a> <a class="go" href="#/results">Quiz results</a> <a class="go" href="#/map">Curriculum map</a> <a href="#/">Back to all weeks</a></p>`;
}

let leave;
async function route() {
  leave?.(); leave = null;
  document.getElementById('class').hidden = location.hash.startsWith('#/join');
  const m = location.hash.match(/^#\/lesson(?:\/(d[1-5]))?$/);
  const pl = location.hash.match(/^#\/plan(?:\/(d[1-5]))?$/);
  const j = location.hash.match(/^#\/join\/(\w+)$/);
  const view = j ? r => join(r, j[1]) : pl ? r => planPage(r, pl[1] || 'd1') : m ? r => lesson(r, m[1] || 'd1') : { '#/print': printPack, '#/quiz': host, '#/class': classPage, '#/settings': settings, '#/results': results, '#/map': map }[location.hash];
  if (view) leave = await view(app);
  else app.innerHTML = location.hash === '#/week/1' ? week() : home();
  scrollTo(0, 0);
  const h = app.querySelector('h1,h2');
  document.title = (h?.getAttribute('aria-label') || h?.textContent || 'Lantern Readers') + ' · Lantern Readers';
  if (!still()) app.animate([{ opacity: 0, transform: 'translateY(14px)' }, { opacity: 1, transform: 'none' }], { duration: 320, easing: 'ease-out' });
}
addEventListener('hashchange', async () => { await route(); app.focus({ preventScroll: true }); });
route();

// Cards tilt toward the pointer, up to 6 degrees.
app.addEventListener('pointermove', e => {
  const card = e.target.closest('a.card');
  if (!card || still() || e.pointerType === 'touch') return;
  const r = card.getBoundingClientRect();
  card.style.setProperty('--ry', `${((e.clientX - r.left) / r.width - .5) * 12}deg`);
  card.style.setProperty('--rx', `${(.5 - (e.clientY - r.top) / r.height) * 12}deg`);
});

if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js');
