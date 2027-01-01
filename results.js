import * as store from './store.js';
import * as fx from './fx.js';
import { pad, quizName, weekOf } from './weeks.js';
import { bold } from './content.js';
import { loadTexts } from './content.js';
import { STATEMENTS, LABEL, NOT_COVERED, applies, statusOf, refreshStrands } from './curriculum.js';
const esc = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const TYPES = ['R', 'LI', 'CI', 'I&I', 'C&E'];
const TRAPS = { 'word-match': 'matches a word, not the meaning', 'one-fact': 'only one small fact', opposite: 'the opposite', 'not-in-text': 'not in the text', 'true-but-irrelevant': 'in the text, but not the answer' , 'wrong-tone': 'the wrong tone', 'too-extreme': 'too extreme' };
const cell = ([ok, n] = [0, 0]) => n ? `${ok}/${n}` : '–';
const tests = w => weekOf(w) !== 10 ? '' : `<p class="noprint">${['10p1', '10p2', 10].map(t => String(t) === String(w) ? `<b>${quizName(t)}</b>` : `<a href="#/results/${t}">${quizName(t)}</a>`).join(' · ')}</p>`;
const nav = (on, w = 1) => `<p class="noprint"><a href="#/week/${weekOf(w)}">Back to Week ${weekOf(w)}</a> · ${[['results/' + w, 'Quiz results', 'results'], ['map', 'Curriculum map', 'map']].map(([h, t, k]) => k === on ? `<b>${t}</b>` : `<a href="#/${h}">${t}</a>`).join(' · ')}</p>`;

// A starting suggestion only: move up after 85% or more, down below 45%.
const suggest = r => { const i = 'ABC'.indexOf(r.level), p = r.score / r.outOf; return 'ABC'[Math.max(0, Math.min(2, i + (p >= .85 ? 1 : p < .45 ? -1 : 0)))]; };
export async function results(root, w = 1) {
  await store.init();
  const WK = pad(w), bank = await loadTexts(WK + '-quiz'), qs = bank.flatMap(t => t.questions.map(q => ({ q, t })));
  const rs = store.students().map(s => ({ s, r: store.data.results[WK]?.[s.id] })).filter(x => x.r);
  if (!rs.length) { root.innerHTML = `<div class="paper">${nav('results', w)}${tests(w)}<h2>${quizName(w)} results</h2><p>No results yet. Run it from Week ${weekOf(w)}, and they will appear here.</p></div>`; return; }
  const sum = (f, k) => rs.reduce((a, { r }) => { const v = f(r)[k]; return v ? [a[0] + v[0], a[1] + v[1]] : a; }, [0, 0]);
  const missed = qs.map(({ q, t }) => {
    const ans = rs.map(({ r }) => r.answers.find(a => a.qId === q.id)).filter(Boolean), wrong = ans.filter(a => !a.correct);
    const traps = wrong.map(a => a.trap).filter(Boolean), top = [...new Set(traps)].sort((a, b) => traps.filter(x => x === b).length - traps.filter(x => x === a).length)[0];
    return { q, t, n: ans.length, wrong: wrong.length, top };
  }).filter(m => m.wrong).sort((a, b) => b.wrong / b.n - a.wrong / a.n).slice(0, 3);
  const proof = (t, q, l) => q.evidence[l].spans.map(sp => t.levels[l].flat().find(s => s.id === sp.sentence)).filter(Boolean).map(s => `<sup>${s.id.slice(1)}</sup>${bold(esc(s.text))}`).join(' ');
  root.innerHTML = `<div class="paper">${nav('results', w)}${tests(w)}<h2>${quizName(w)} results</h2><p>Practice, not a PAT score. ${rs.length} students finished.</p>
  <section><h3>By student</h3><table><tr><th>Name</th><th>Level</th><th>Score</th>${w === 1 ? '<th>Suggested level</th>' : ''}${TYPES.map(t => `<th>${esc(t)}</th>`).join('')}</tr>
  ${rs.map(({ s, r }) => `<tr><td>${esc(s.displayName)}</td><td>${r.level}</td><td><b>${r.score}/${r.outOf}</b></td>${w === 1 ? `<td>${suggest(r)}</td>` : ''}${TYPES.map(t => `<td>${cell(r.byType[t])}</td>`).join('')}</tr>`).join('')}
  <tr><th colspan="2">Class</th><th>${cell(rs.reduce((a, { r }) => [a[0] + r.score, a[1] + r.outOf], [0, 0]))}</th>${w === 1 ? '<th></th>' : ''}${TYPES.map(t => `<th>${cell(sum(r => r.byType, t))}</th>`).join('')}</tr></table></section>
  <section><h3>Review: the three most-missed questions</h3>${missed.length ? missed.map(({ q, t, n, wrong, top }, i) => `<div class="missed"><p><b>${i + 1}. ${esc(q.stem)}</b><br>${wrong} of ${n} got it wrong. <small>${esc(t.title)}</small></p>
    <p>Answer: <b>${q.options.find(o => o.correct).key}. ${esc(q.options.find(o => o.correct).text)}</b>${top ? `<br>Most common trap: ${TRAPS[top] || top}.` : ''}</p>
    ${['A', 'B', 'C'].map(l => `<p class="proofline"><mark>${l === 'A' ? '● A' : l === 'B' ? '▲ B' : '■ C'}</mark> ${proof(t, q, l)}</p>`).join('')}</div>`).join('') : '<p>Everyone answered every question correctly.</p>'}</section></div>`;
}

let picked = null;
export async function map(root) {
  await store.init();
  const d = store.data, list = store.students();
  let updated = false;
  for (const wk of Object.keys(d.results)) { try { updated = refreshStrands(d, wk, await loadTexts(wk + '-quiz')) || updated; } catch {} }
  if (updated) store.saveRoster();
  if (!list.length) { root.innerHTML = `<div class="paper">${nav('map')}<h2>Curriculum map</h2><p>Add students on the <a href="#/class">Class page</a> first.</p></div>`; return; }
  const draw = (stamped) => {
    const th = { minQ: 6, secure: 70, developing: 50, weeks: 2, ...d.app.thresholds }, st = list.find(s => s.id === picked);
    const key = Object.values(LABEL).map(([sym, t]) => `<b>${sym}</b> ${t}`).join(' &nbsp; ');
    const detail = st ? `<section class="student"><h3>${esc(st.displayName)}: Year ${st.year}</h3>${STATEMENTS.filter(s => applies(s, st)).map(s => {
      const r = statusOf(d, s, st.id), [sym, lab] = LABEL[r.status];
      return `<div class="stmt" data-st="${s.id}"><p><b>${s.id}</b> ${esc(s.text)}<br><span class="st ${r.status}">${sym} ${lab}</span>${stamped === s.id ? '<img class="stamp" src="art/stamp.webp" alt="">' : ''}
      ${r.n ? ` ${r.ok} of ${r.n} linked questions correct (${r.pct}%) across ${r.weeks} week${r.weeks > 1 ? 's' : ''}.` : ' No quiz evidence yet.'}${r.note ? `<br>Teacher note: ${esc(r.note)}` : ''}
      <span class="noprint"><br><input aria-label="One-line note for ${s.id}" placeholder="One-line note" size="26" data-note="${s.id}"> <button data-do="confirm" data-st="${s.id}">Confirm</button>${r.source === 'teacher' ? ` <button data-do="clear" data-st="${s.id}">Clear</button>` : ''}</span></p></div>`;
    }).join('')}<p><small>Evidence from this practice programme. Not an official curriculum judgement.</small></p><p class="noprint"><button data-do="print">Print this summary</button></p></section>` : '<p>Choose a student’s name to see the evidence behind each tick.</p>';
    root.innerHTML = `<div class="paper">${nav('map')}<h2>Curriculum map</h2><p>Evidence from this practice programme. Not an official curriculum judgement.</p><p class="noprint">${key}</p>
    <div class="noprint heat"><table><tr><th></th>${STATEMENTS.map(s => `<th title="${esc(s.text)}">${s.id}</th>`).join('')}</tr>${list.map(s => `<tr><th><button data-pick="${s.id}" aria-pressed="${s.id === picked}">${esc(s.displayName)}</button></th>${STATEMENTS.map(x => {
      if (!applies(x, s)) return '<td class="na"></td>';
      const r = statusOf(d, x, s.id);
      return `<td class="st ${r.status}" title="${x.id}: ${LABEL[r.status][1]}">${LABEL[r.status][0]}</td>`; }).join('')}</tr>`).join('')}</table></div>
    <p class="noprint"><small>${NOT_COVERED}</small></p>${detail}
    <section class="noprint"><h3>Tick rules</h3><p>Secure needs <input data-t="secure" type="number" value="${th.secure}" min="1" max="100" size="3">% correct over at least <input data-t="minQ" type="number" value="${th.minQ}" min="1" size="2"> linked questions, in at least <input data-t="weeks" type="number" value="${th.weeks}" min="1" size="2"> weeks. Developing needs <input data-t="developing" type="number" value="${th.developing}" min="1" max="100" size="3">%. Years 5 students see Year 5 statements; Year 6 students see both years.</p>
    <p><button data-do="csv">Download CSV</button></p></section></div>`;
  };
  root.onclick = async e => {
    const b = e.target.closest('button');
    if (!b) return;
    if (b.dataset.pick) { picked = b.dataset.pick; draw(); }
    const id = b.dataset.st;
    if (b.dataset.do === 'confirm') {
      const note = root.querySelector(`[data-note="${id}"]`).value.trim();
      if (!note) return void root.querySelector(`[data-note="${id}"]`).focus();
      await store.setOverride(picked, id, note); draw(id); fx.sfx('stamp');
    }
    if (b.dataset.do === 'clear') { await store.setOverride(picked, id, null); draw(); }
    if (b.dataset.do === 'print') print();
    if (b.dataset.do === 'csv') {
      const rows = [['Student', ...STATEMENTS.map(s => s.id)], ...list.map(s => [s.displayName, ...STATEMENTS.map(x => applies(x, s) ? LABEL[statusOf(d, x, s.id).status][1] : 'n/a')])];
      const a = document.createElement('a');
      a.href = URL.createObjectURL(new Blob([rows.map(r => r.map(c => `"${String(c).replaceAll('"', '""')}"`).join(',')).join('\n')], { type: 'text/csv' }));
      a.download = 'curriculum-map.csv'; a.click();
    }
  };
  root.onchange = e => { const k = e.target.dataset.t; if (k) { store.setThreshold(k, Math.max(1, Number(e.target.value) || 1)); draw(); } };
  draw();
  return () => { root.onclick = root.onchange = null; };
}
