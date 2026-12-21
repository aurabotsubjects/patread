import { loadTexts } from './content.js';
const PEER = 'https://cdn.jsdelivr.net/npm/peerjs@1.5.4/dist/peerjs.min.js', QR = 'https://cdn.jsdelivr.net/npm/qrcode-generator@1.4.4/qrcode.min.js';
const NAMES = { A: '● A Spark', B: '▲ B Torch', C: '■ C Beacon' }, ID = 'lantern-w01-';
const load = src => new Promise((ok, no) => { const s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = no; document.head.append(s); });
const esc = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const enc = o => btoa(unescape(encodeURIComponent(JSON.stringify(o))));
const dec = c => JSON.parse(decodeURIComponent(escape(atob(c.trim()))));
const get = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } };
const put = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} };

// Marks one student's answers. Saved under lr:w01:<name> (teacher's browser only).
function mark(bank, name, level, answers) {
  const qs = bank.flatMap(t => t.questions), byType = {};
  let score = 0;
  const list = qs.map(q => {
    const right = q.options.find(o => o.correct), pick = q.options.find(o => o.key === answers[q.id]);
    const ok = pick?.key === right.key; if (ok) score++;
    (byType[q.type] ??= [0, 0])[1]++; if (ok) byType[q.type][0]++;
    return { qId: q.id, chosen: pick?.key ?? null, correct: ok, trap: ok ? null : pick?.trap ?? null, type: q.type, strands: q.strands };
  });
  return { studentName: name, week: 1, level, score, outOf: qs.length, byType, answers: list, savedAt: new Date().toISOString() };
}

export async function host(root) {
  const bank = await loadTexts('w01-quiz'), code = Math.random().toString(36).slice(2, 8).toUpperCase();
  const roster = get('lr:roster', []), joined = {}, results = get('lr:results', {});
  let peer, wake;
  const save = r => { results[r.studentName] = r; put('lr:results', results); };
  root.innerHTML = `<div class="paper"><p class="noprint"><a href="#/week/1">Back</a></p><h2>Quiz 1: ${bank.flatMap(t => t.questions).length} questions</h2>
  <p>Roster, one first name per line, then a level: <code>Aroha B</code>.</p><textarea id="r" rows="6" cols="30">${roster.map(s => s.name + ' ' + s.level).join('\n')}</textarea>
  <p><button id="go" type="button">Start quiz</button></p><div id="live"></div>
  <h3>Result codes (offline students)</h3><textarea id="imp" rows="2" cols="40" placeholder="Paste a result code"></textarea> <button id="add" type="button">Import code</button>
  <p><button id="dl" type="button">Download all results (JSON)</button></p><div id="out"></div></div>`;
  const q = s => root.querySelector(s);
  const draw = () => {
    q('#out').innerHTML = '<ul>' + Object.values(results).map(r => `<li>${esc(r.studentName)} (${r.level}): ${r.score}/${r.outOf}</li>`).join('') + '</ul>';
    const live = q('#live'); if (!live || !peer) return;
    live.innerHTML = `<p>Join code <b>${code}</b></p><div id="qr" style="max-width:14rem"></div><p>Joined: ${Object.keys(joined).length} of ${roster.length}. Keep this tab open.</p><ul>${roster.map(s => { const j = joined[s.name]; return `<li>${esc(s.name)}: ${j ? `<progress max="${j.total}" value="${j.n}"></progress> ${j.n}/${j.total}` : 'not joined'}</li>`; }).join('')}</ul>`;
    const qr = qrcode(0, 'M'); qr.addData(`${location.origin}${location.pathname}#/join/${code}`); qr.make(); q('#qr').innerHTML = qr.createSvgTag(4);
  };
  q('#go').onclick = async () => {
    roster.splice(0, roster.length, ...q('#r').value.split('\n').map(l => l.trim()).filter(Boolean).map(l => { const m = l.match(/^(.*?)\s+([ABC])$/i); return { name: (m ? m[1] : l).trim(), level: m ? m[2].toUpperCase() : 'B' }; }));
    put('lr:roster', roster);
    await Promise.all([load(PEER), load(QR)]); wake = await navigator.wakeLock?.request('screen').catch(() => null);
    peer = new Peer(ID + code);
    peer.on('connection', c => {
      c.on('open', () => c.send({ t: 'roster', names: roster }));
      c.on('data', m => {
        if (m.t === 'pick') joined[m.name] = { n: 0, total: bank.flatMap(t => t.questions).length, answers: {}, level: m.level, c };
        const j = joined[m.name || c.meta]; if (m.t === 'pick') c.meta = m.name;
        const s = joined[c.meta]; if (!s) return;
        if (m.t === 'ans') { s.answers[m.q] = m.key; s.n = Object.keys(s.answers).length; }
        if (m.t === 'done') { save(mark(bank, c.meta, s.level, s.answers)); c.send({ t: 'saved' }); }
        draw();
      });
    });
    draw();
  };
  q('#add').onclick = () => { try { const d = dec(q('#imp').value); save(mark(bank, d.n, d.l, d.a)); q('#imp').value = ''; draw(); } catch { alert('That code did not work. Copy the whole code again.'); } };
  q('#dl').onclick = () => { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([JSON.stringify(Object.values(results), null, 1)], { type: 'application/json' })); a.download = 'w01-quiz-results.json'; a.click(); };
  draw();
  return () => { peer?.destroy(); wake?.release?.(); };
}

export async function join(root, code) {
  const bank = await loadTexts('w01-quiz'); let conn, names = [], name = '', level = 'B';
  const answers = {}, total = bank.flatMap(t => t.questions).length;
  root.innerHTML = '<div class="paper"><h2>Quiz 1</h2><p>Connecting to your teacher…</p></div>';
  const form = () => root.innerHTML = `<div class="paper"><h2>Who are you?</h2>${names.length ? names.map(s => `<p><button data-n="${esc(s.name)}" data-l="${s.level}" type="button">${esc(s.name)}</button></p>`).join('') : `<p>Could not reach the teacher’s computer. You can still do the quiz. At the end you will get a code to give your teacher.</p><p>Name: <input id="nm"> Level: ${['A', 'B', 'C'].map(l => `<button data-l2="${l}" type="button">${NAMES[l]}</button>`).join(' ')}</p>`}</div>`;
  const quiz = () => {
    root.innerHTML = `<div class="paper"><h2>Quiz 1</h2><p>Read, then choose. You can change answers.</p>${bank.map(t => `<section><h3>${esc(t.title)}</h3><p>${t.levels[level].flat().map(s => `<sup>${s.id.slice(1)}</sup>${esc(s.text)}`).join(' ')}</p>${t.questions.map((q, i) => `<fieldset><legend><b>${i + 1}. ${esc(q.stem)}</b></legend>${q.options.map(o => `<label><input type="radio" name="${q.id}" value="${o.key}"> ${o.key}. ${esc(o.text)}</label><br>`).join('')}</fieldset>`).join('')}</section>`).join('')}<p><button id="fin" type="button">Finish</button></p><p id="msg"></p></div>`;
    root.onchange = e => { if (e.target.type !== 'radio') return; answers[e.target.name] = e.target.value; conn?.open && conn.send({ t: 'ans', q: e.target.name, key: e.target.value }); };
    root.querySelector('#fin').onclick = () => {
      const left = total - Object.keys(answers).length;
      if (left && !confirm(`${left} questions have no answer. Finish anyway?`)) return;
      const end = () => root.innerHTML = `<div class="paper"><h2>Well read!</h2><p>Your answers are in. Tell your teacher you are done.</p><p>If your teacher asks for a code, copy this:</p><textarea readonly rows="3" cols="30">${enc({ n: name, l: level, a: answers })}</textarea></div>`;
      if (conn?.open) { conn.send({ t: 'done' }); setTimeout(end, 4000); conn.on('data', m => m.t === 'saved' && end()); } else end();
    };
  };
  root.onclick = e => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.n) { name = b.dataset.n; level = b.dataset.l; conn?.send({ t: 'pick', name, level }); quiz(); }
    if (b.dataset.l2) { level = b.dataset.l2; name = root.querySelector('#nm').value.trim() || 'Student'; quiz(); }
  };
  try {
    await load(PEER); const p = new Peer(); conn = await new Promise((ok, no) => { p.on('open', () => { const c = p.connect(ID + code.toUpperCase()); c.on('open', () => ok(c)); setTimeout(no, 7000); }); p.on('error', no); });
    conn.on('data', m => { if (m.t === 'roster') { names = m.names; form(); } });
  } catch { names = []; form(); }
  return () => { root.onclick = root.onchange = null; conn?.close(); };
}
