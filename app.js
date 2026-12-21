import { art, weeks, pics } from './config.js';
import { lesson, printPack, plan } from './lesson.js';
const app = document.getElementById('app');
const calm = document.getElementById('calm');
const colours = ['#ff7a2f','#e8402a','#ffb23f','#c22f1f','#ff9457'];
const still = () => document.body.classList.contains('calm') || matchMedia('(prefers-reduced-motion: reduce)').matches;

function setCalm(on) {
  document.body.classList.toggle('calm', on);
  calm.setAttribute('aria-pressed', on);
  try { localStorage.setItem('calm', on ? '1' : ''); } catch {}
}
calm.onclick = () => setCalm(calm.getAttribute('aria-pressed') !== 'true');
try { setCalm(localStorage.getItem('calm') === '1'); } catch {}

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
    const style = `--c:${colours[n % 5]};--d:${n}` + (art.weeks[n] ? `;--art:url('${art.weeks[n]}')` : '');
    const inner = `<span class="lamp"><b>${n + 1}</b></span><strong>Week ${n + 1}</strong>
      <span>${name}</span>${n ? '<em>Locked</em>' : '<em>Open now</em>'}`;
    return `<li style="${style}">${n ? `<div class="card locked">${inner}</div>` : `<a class="card" href="#/week/1">${inner}</a>`}</li>`;
  }).join('')}</ol>`;
}

function week() {
  return `<section class="hero">${title('Week 1')}<p>${weeks[0]}</p></section>
  <div class="panel"><img class="pip" src="${pics.pip}" alt=""><h2>This week’s lessons</h2><p><a class="go" href="#/lesson/d1">Mon: Show what you can do</a> <a class="go" href="#/lesson/d2">Tue: Find what the text says</a> <a class="go" href="#/lesson/d3">Wed: Headings and captions</a> <a class="go" href="#/lesson/d4">Thu: Word parts</a></p><p>Fri: proof-line habit and Quiz 1 are coming next.</p><p><a class="go" href="#/print">Print the week’s readings</a> <a class="go" href="#/plan">Monday lesson plan and guide</a></p><p><a href="#/">Back to all weeks</a></p></div>`;
}

let leave;
async function route() {
  leave?.(); leave = null;
  const m = location.hash.match(/^#\/lesson(?:\/(d[1-4]))?$/);
  const view = m ? r => lesson(r, m[1] || 'd1') : { '#/print': printPack, '#/plan': plan }[location.hash];
  if (view) leave = await view(app);
  else app.innerHTML = location.hash === '#/week/1' ? week() : home();
  scrollTo(0, 0);
}
addEventListener('hashchange', () => { route(); app.focus(); });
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
