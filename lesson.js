import { loadTexts } from './content.js';
import { pics, scenes, lineArt } from './config.js';
const storyArt = (id, cls) => `<img class="${cls}" src="${id.includes('jericho') ? scenes.jericho : scenes.goliath}" alt="" width="800" height="1200">`;
const DAYS = {
  d1: { file: 'w01-d1', head: 'Show what you can do', sub: 'Week 1, Monday. We are showing what we can already do as readers.', how: '<p>Read the story. Answer 5 questions. Check the proof.<br>Then do it again with a report.</p><p><b>I can</b> read a text carefully.<br><b>I can</b> answer questions and show where I found my answer.</p>', read: 'Read aloud once, then give silent reading time. Students read their own level on paper. Do not explain the text, as this is a baseline.' },
  d2: { file: 'w01-d2', head: 'Find what the text says', sub: 'Week 1, Tuesday. We are learning to find information that the text states directly.', how: '<p>Underline the key words in the question. Scan the text. Compare close options.</p><p><b>I can</b> find the words that match the question.<br><b>I can</b> check close options and name the line that proves my answer.</p>', read: 'Read aloud once. Model underlining the question’s key words, then scanning. Show the word-match trap on purpose: an option can echo the question and still be wrong.' },
  d3: { file: 'w01-d3', head: 'Facts from headings and captions', sub: 'Week 1, Wednesday. We are learning to use text features to find facts quickly.', how: '<p>Use the headings to choose where to look. Use the caption and diagram to find a fact.</p><p><b>I can</b> use headings to decide where to look.<br><b>I can</b> use a caption and a diagram to find a fact.</p>', read: 'Read the headings aloud first and ask where the answer to a question would be. Point to the diagram and read its caption before reading the text.' },
  d5: { file: 'w01-d5', head: 'Prove it with a line', sub: 'Week 1, Friday. We are learning to prove every answer with words from the text.', how: '<p>Read the recount. Answer 3 questions. Write the line that proves each answer. Then it is quiz time.</p><p><b>I can</b> write the line that proves my answer.<br><b>I can</b> show someone else where my evidence is.</p>', read: 'Ten-minute mini-lesson. After each answer, students write the proof sentence number on their page, then compare with a partner. Then start Quiz 1.' },
  d4: { file: 'w01-d4', head: 'Word parts', sub: 'Week 1, Thursday. We are learning to work out words by looking at their parts.', how: '<p>Split a word into prefix, root and suffix. Check your guess against the sentence.</p><p><b>I can</b> split a word into its parts.<br><b>I can</b> use the sentence to check my guess.</p>', read: 'Read aloud once. Pause at each word-part question: split the word on the board, then read the sentence to check the meaning.' }
};
let day = 'd1';
const img = (name, cls = 'pip') => `<img class="${cls}" src="${pics[name]}" alt="">`;
let texts, level = 'A', at = 0, step = 0, evidence = true, notes = false, size = 1.6;
const NAMES = { A: '● A Spark', B: '▲ B Torch', C: '■ C Beacon' };
const TRAPS = { 'word-match': 'Matches a word, not the meaning', 'one-fact': 'Only one small fact', opposite: 'The opposite', 'not-in-text': 'Not in the text', 'true-but-irrelevant': 'In the text, but not the answer' };
const TYPES = { R: 'Retrieval', LI: 'Local inference', CI: 'Complex inference', 'I&I': 'Interpret and integrate' };
const STOP = /^(that|their|with|from|only|about|went|have|much|some|goliath)$/i;

const slides = () => [{ kind: 'title' }, { kind: 'how' },
  ...texts.flatMap(t => [{ kind: 'read', t }, ...t.questions.map((q, i) => ({ kind: 'q', t, q, n: i + 1 }))]), { kind: 'end' }];

// The passage, with numbered sentences and optional highlights for one question.
function passage(t, lv, q, shown = 0) {
  const ev = q && shown >= 4 && evidence ? q.evidence[lv] : null;
  const traps = q && shown >= 5 ? q.options.filter(o => !o.correct).flatMap(o => o.text.match(/\w+/g)).filter(w => w.length > 3 && !STOP.test(w)) : [];
  return t.levels[lv].map((p, i) => (t.headings?.[i] ? `<h3>${t.headings[i]}</h3>` : '') + '<p>' + p.map(s => {
    let x = s.text;
    const hit = ev?.spans.some(sp => sp.sentence === s.id);
    const marks = [...(hit ? ev.clues.map(w => [w, 'clue']) : []), ...traps.map(w => [w, 'trap'])];
    if (marks.length) x = x.replace(new RegExp(`\\b(${marks.map(m => m[0]).join('|')})\\b`, 'gi'),
      w => `<span class="${marks.find(m => m[0].toLowerCase() === w.toLowerCase())[1]}">${w}</span>`);
    return `<sup>${s.id.slice(1)}</sup>${hit ? `<mark>${x}</mark>` : x}`;
  }).join(' ') + '</p>').join('') + (t.diagram ? `<figure>${t.diagram}<figcaption>${t.caption}</figcaption></figure>` : '');
}

function body(s) {
  if (s.kind === 'title') return `<div class="big titlecard"><div class="txt"><small>${DAYS[day].sub.split('.')[0]}</small><h1>${DAYS[day].head}</h1><p>${DAYS[day].sub.split('. ').slice(1).join('. ')}</p></div>${storyArt(texts[0].id, 'cover')}<img class="fl" src="art/sprite-01.webp" alt="" style="--x:54%;--y:3%;--s:3.6rem"><img class="fl" src="art/sprite-02.webp" alt="" style="--x:58%;--y:60%;--s:2.4rem"><img class="fl" src="art/sprite-04.webp" alt="" style="--x:90%;--y:6%;--s:3rem"></div>`;
  if (s.kind === 'how') return `<div class="big"><h2>How today works</h2>${DAYS[day].how}</div>`;
  if (s.kind === 'end') return `<div class="big">${img('pip-happy')}<h2>Well read!</h2><p>Which question made you think hardest? Show your partner the line that helped.</p><p><a href="#/week/1">Back to Week 1</a></p>${day === 'd5' ? '<p><a class="go" href="#/quiz">Start Quiz 1</a></p>' : ''}</div>`;
  const tabs = `<nav class="tabs">${Object.keys(NAMES).map(l => `<button data-level="${l}" aria-pressed="${l === level}">${img('level-' + l.toLowerCase(), 'level')}${NAMES[l]}</button>`).join('')}</nav>`;
  const text = `<article class="reading">${tabs}${s.kind === 'read' ? storyArt(s.t.id, 'storyart') : ''}<h2>${s.t.title}</h2><small>${s.t.scripture.join('; ')}</small>${passage(s.t, level, s.q, step)}</article>`;
  if (s.kind === 'read') return text;
  const q = s.q;
  const options = step < 1 ? '' : '<ul>' + q.options.map(o => `<li class="${step >= 3 ? (o.correct ? 'right' : 'wrong') : ''}">${o.key}. ${o.text}${step >= 3 && o.correct ? ' ✔' : ''}${step >= 5 && !o.correct ? `<em>${TRAPS[o.trap]}</em>` : ''}</li>`).join('') + '</ul>';
  return `<div class="split">${text}<aside class="question"><small>Question ${s.n} of ${s.t.questions.length}</small><h2>${q.stem}</h2>${options}${step === 2 ? `<p>${img('pip-think', 'pip small')}<b>Talk:</b> Which answer, and which sentence proves it?</p>` : ''}</aside></div>`;
}

function note(s) {
  if (s.kind === 'read') return DAYS[day].read;
  if (s.kind !== 'q') return day === 'd1' ? 'Baseline day: students answer on paper before you reveal anything.' : 'Pairs answer first; then reveal.';
  const right = s.q.options.find(o => o.correct);
  return `${TYPES[s.q.type]}. Answer: ${right.key}. ${right.text}. Proof (Level ${level}): sentence ${s.q.evidence[level].spans.map(x => x.sentence.slice(1)).join(', ')}.`;
}

function draw(root) {
  const all = slides(), s = all[at];
  root.innerHTML = `<div class="player" style="--size:${size}rem">${body(s)}${notes ? `<p class="note"><b>Teacher:</b> ${note(s)}</p>` : ''}
    <div class="controls"><button data-do="back">Back</button><span>Slide ${at + 1} of ${all.length}</span><button data-do="next">Next</button>
    <button data-do="e">Proof (E)</button><button data-do="n">Notes (N)</button><button data-do="small">A−</button><button data-do="large">A+</button><button data-do="f">Full screen (F)</button></div></div>`;
}

function act(key) {
  const all = slides(), last = all[at].kind === 'q' ? 5 : 0;
  if (key === 'next') { if (step < last) step++; else if (at < all.length - 1) { at++; step = 0; } }
  else if (key === 'back') { if (step > 0) step--; else if (at > 0) { at--; step = 0; } }
  else if (key === 'e') evidence = !evidence;
  else if (key === 'n') notes = !notes;
  else if (key === 'small') size = Math.max(1, size - .2);
  else if (key === 'large') size = Math.min(2.4, size + .2);
  else if (key === 'f') document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen?.();
  else if ('ABC'.includes(key)) level = key;
}

export async function lesson(root, d = 'd1') {
  day = DAYS[d] ? d : 'd1';
  texts = await loadTexts(DAYS[day].file);
  at = step = 0;
  draw(root);
  const press = k => { if (k) { act(k); draw(root); } };
  const keys = e => {
    if (e.ctrlKey || e.metaKey || (e.target.closest?.('button,a') && [' ', 'Enter'].includes(e.key))) return;
    const k = { ArrowRight: 'next', ' ': 'next', ArrowLeft: 'back', 1: 'A', 2: 'B', 3: 'C' }[e.key] || (['e', 'n', 'f'].includes(e.key.toLowerCase()) && e.key.toLowerCase());
    if (k) { e.preventDefault(); press(k); }
  };
  const click = e => { const b = e.target.closest('button'); if (b && root.contains(b)) press(b.dataset.level || b.dataset.do); };
  addEventListener('keydown', keys); root.addEventListener('click', click);
  return () => { removeEventListener('keydown', keys); root.removeEventListener('click', click); };
}

export async function printPack(root) {
  texts = (await Promise.all(Object.values(DAYS).map(d => loadTexts(d.file)))).flat();
  root.innerHTML = `<div class="paper"><p class="noprint"><a href="#/week/1">Back</a> Print: ${['A', 'B', 'C'].map(l => `<button data-print="${l}">Level ${NAMES[l]}</button>`).join(' ')}</p>` +
    ['A', 'B', 'C'].map(l => `<div class="set" data-set="${l}">` + texts.map(t => `<section><h4>${img('level-' + l.toLowerCase(), 'level')}${NAMES[l]} · Week 1</h4><img class="lineart" src="${lineArt[t.id.includes('jericho') ? 'jericho' : 'goliath']}" alt="" width="800" height="1200"><h2>${t.title}</h2><small>${t.scripture.join('; ')}</small>${passage(t, l)}</section>
      <section><h4>${NAMES[l]} · Name: ____________</h4><h2>Questions: ${t.title}</h2>${t.questions.map((q, i) => `<div><p><b>${i + 1}. ${q.stem}</b><br>${q.options.map(o => `○ ${o.key}. ${o.text}`).join('<br>')}</p><p>Proof sentence: ______</p></div>`).join('')}</section>`).join('') + '</div>').join('') + '</div>';
  const click = e => {
    const b = e.target.closest('[data-print]');
    if (!b) return;
    root.querySelectorAll('.set').forEach(s => s.classList.toggle('skip', s.dataset.set !== b.dataset.print));
    print();
  };
  root.addEventListener('click', click);
  return () => root.removeEventListener('click', click);
}

export async function plan(root) {
  texts = await loadTexts('w01-d1');
  const rows = [['Curriculum link', 'English Phase 2, Years 5 and 6. TD1: reads year-level texts with implied and competing information.'],
    ['Learning intention', 'We are showing what we can already do as readers.'],
    ['Success criteria', 'I can read a text carefully. I can answer questions. I can show where I found my answer.'],
    ['Prior learning', 'None assumed: this is the baseline.'],
    ['Texts', texts.map(t => `${t.title} (${t.genre}, Levels A, B, C)`).join('; ')],
    ['Sequence (45 min)', '0–5 introduce the day. 5–12 read the story. 12–20 answer on paper. 20–27 read the report. 27–35 answer on paper. 35–45 check answers and proof on the slides.'],
    ['Differentiation', 'Each student reads Level A, B or C. ELL: read aloud and allow home-language talk after answering. Early finishers: mark a proof line for each answer.'],
    ['Assessment for learning', 'Watch who rereads, who points to proof and who picks answers by matching words.'],
    ['Evidence of progress', 'Marked question sheets: score out of 10 and by question type.'],
    ['Whānau and culture', 'Invite students to share stories of courage from their own families and cultures.'], ['Reflection', '']];
  root.innerHTML = `<div class="paper"><p class="noprint"><a href="#/week/1">Back</a> Use your browser’s Print command.</p><section>${img('strand-demands', 'badge')}<h2>Lesson plan: Week 1, Monday</h2><p>Date: ______ Class: ______</p><table>${rows.map(r => `<tr><th>${r[0]}</th><td>${r[1]}</td></tr>`).join('')}</table></section>
  <section><h2>Teacher guide</h2><p><b>Skill:</b> finding and using proof. This shows your starting point, so reveal nothing until answers are written.</p>${texts.map(t => `<h3>${t.title}</h3><ol>${t.questions.map(q => { const r = q.options.find(o => o.correct); return `<li>${q.stem} <b>${r.key}. ${r.text}</b> (${TYPES[q.type]}). Proof sentences: ${'ABC'.split('').map(l => `${l}: ${q.evidence[l].spans.map(s => s.sentence.slice(1)).join(', ')}`).join(' | ')}</li>`; }).join('')}</ol><p><b>Beyond the text:</b> ${t.ledger.join(' ')}</p>`).join('')}
  <p><b>Common error:</b> choosing an option because its word appears in the text. Say: “Find the sentence. Does it answer this question?”</p><p><b>Level guide (a starting point only):</b> if a student scores 0–4, try the level below; 5–8, stay; 9–10, try the level above.</p></section></div>`;
}
