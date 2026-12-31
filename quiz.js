import { loadTexts } from './content.js';
const PEER = 'https://cdn.jsdelivr.net/npm/peerjs@1.5.4/dist/peerjs.min.js', QR = 'https://cdn.jsdelivr.net/npm/qrcode-generator@1.4.4/qrcode.min.js';
import * as store from './store.js';
import * as fx from './fx.js';
import { pad, quizName, weekOf } from './weeks.js';
import { bold } from './content.js';
const NAMES = { A: '● A Spark', B: '▲ B Torch', C: '■ C Beacon' };
const load = src => new Promise((ok, no) => { const s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = no; document.head.append(s); });
const esc = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const enc = o => btoa(unescape(encodeURIComponent(JSON.stringify(o))));
const dec = c => JSON.parse(decodeURIComponent(escape(atob(c.trim()))));

// Marks one student's answers.
function mark(bank, name, level, answers) {
  const qs = bank.flatMap(t => t.questions), byType = {};
  let score = 0;
  const list = qs.map(q => {
    const right = q.options.find(o => o.correct), pick = q.options.find(o => o.key === answers[q.id]);
    const ok = pick?.key === right.key; if (ok) score++;
    (byType[q.type] ??= [0, 0])[1]++; if (ok) byType[q.type][0]++;
    return { qId: q.id, chosen: pick?.key ?? null, correct: ok, trap: ok ? null : pick?.trap ?? null, type: q.type, strands: q.strands };
  });
  return { studentName: name, week: bank[0].week, level, score, outOf: qs.length, byType, answers: list, savedAt: new Date().toISOString() };
}

export async function host(root, w = 1) {
  const WK = pad(w), ID = 'lantern-' + WK + '-';
  const route = () => dispatchEvent(new HashChangeEvent('hashchange'));
  const bank = await loadTexts(WK + '-quiz'), code = Math.random().toString(36).slice(2, 8).toUpperCase();
  await store.init();
  const roster = store.students().map(s => ({ name: s.displayName, level: s.level })), joined = {};
  const total = bank.flatMap(t => t.questions).length;
  let session;
  let peer, wake;
  root.innerHTML = `<div class="paper"><p class="noprint"><a href="#/week/${weekOf(w)}">Back</a></p><h2>${quizName(w)}: ${bank.flatMap(t => t.questions).length} questions</h2>
  <p>${roster.length} students on the roster. <a href="#/class">Edit the class and data folder</a></p><p id="folder" role="status"></p>
  <p><button id="go" type="button">Start quiz</button></p><div id="live"></div>
  <h3>Result codes (offline students)</h3><textarea id="imp" rows="2" cols="40" placeholder="Paste a result code"></textarea> <button id="add" type="button">Import code</button>
  <p><button id="dl" type="button">Download all results (JSON)</button></p><div id="out"></div></div>`;
  const q = s => root.querySelector(s);
  const draw = () => {
    q('#folder').innerHTML = store.dir ? `Saving to the folder <b>${esc(store.dir.name)}</b>. ${esc(store.problem)}` : store.canPickFolder ? '<b>No data folder is connected.</b> <button id="open" type="button">Connect folder</button>' : 'This browser cannot save to a folder. Save a backup from the Class page afterwards.';
    const open = q('#open'); if (open) open.onclick = async () => { try { await store.connect(); session ? draw() : route(); } catch (e) { if (e.name !== 'AbortError') alert(e.message); } };
    q('#out').innerHTML = '<ul>' + Object.values(store.data.results[WK] || {}).map(r => `<li>${esc(r.studentName)} (${r.level}): ${r.score}/${r.outOf}</li>`).join('') + '</ul>';
    const live = q('#live'); if (!live || !peer) return;
    live.innerHTML = `<p>Join code <b>${code}</b></p><div id="qr" style="max-width:14rem"></div><p>Joined: ${Object.keys(joined).length} of ${roster.length}. Keep this tab open.</p><ul>${roster.map(s => { const j = joined[s.name]; return `<li class="${j ? 'pop' : ''}">${esc(s.name)}: ${j ? `<progress max="${j.total}" value="${j.n}"></progress> ${j.n}/${j.total}` : 'not joined'}</li>`; }).join('')}</ul>`;
    const qr = qrcode(0, 'M'); qr.addData(`${location.origin}${location.pathname}#/join/${w}/${code}`); qr.make(); q('#qr').innerHTML = qr.createSvgTag(4);
  };
  q('#go').onclick = async () => {
    if (!roster.length) return alert('Add your students on the Class page first.');
    if (store.canPickFolder && !store.dir && !confirm('No data folder is connected, so results will stay in this browser until you connect one. Start anyway?')) return;
    q('#go').disabled = true;
    await Promise.all([load(PEER), load(QR)]); wake = await navigator.wakeLock?.request('screen').catch(() => null);
    const started = new Date().toISOString();
    session = { sessionId: WK + '-quiz-' + started.slice(0, 19).replaceAll(':', '-'), week: w, startedAt: started, finishedAt: null, joined: [] };
    store.saveSession(session);
    peer = new Peer(ID + code);
    peer.on('connection', c => {
      c.on('open', () => c.send({ t: 'roster', names: roster }));
      c.on('data', async m => {
        if (m.t === 'pick') { const old = joined[m.name]; joined[m.name] = { n: old?.n || 0, total: bank.flatMap(t => t.questions).length, answers: old?.answers || {}, level: m.level, c }; c.send({ t: 'resume', answers: joined[m.name].answers }); }
        const j = joined[m.name || c.meta]; if (m.t === 'pick') { c.meta = m.name; if (!session.joined.includes(m.name)) { session.joined.push(m.name); store.saveSession(session); } }
        const s = joined[c.meta]; if (!s) return;
        if (m.t === 'sync') { Object.assign(s.answers, m.answers); s.n = Object.keys(s.answers).length; }
        if (m.t === 'ans') { s.answers[m.q] = m.key; s.n = Object.keys(s.answers).length; }
        if (m.t === 'done') { if (await store.saveResult(mark(bank, c.meta, s.level, s.answers))) c.send({ t: 'saved' }); }
        draw();
      });
    });
    draw();
  };
  q('#add').onclick = async () => {
    let d; try { d = dec(q('#imp').value); } catch { return alert('That code did not work. Copy the whole code again.'); }
    if (d.w && String(d.w) !== String(w)) return alert(`That code is for ${quizName(d.w)}. Open that one and paste it there.`);
    if (!store.byName(d.n)) return alert(`No student called “${d.n}” is on the roster. Add them on the Class page, then paste the code again.`);
    const ok = await store.saveResult(mark(bank, d.n, d.l, d.a));
    if (ok) q('#imp').value = ''; else alert('The result is held in this browser but is not in your data folder yet. Connect the folder.');
    draw();
  };
  q('#dl').onclick = () => { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([JSON.stringify(Object.values(store.data.results[WK] || {}), null, 1)], { type: 'application/json' })); a.download = WK + '-quiz-results.json'; a.click(); };
  draw();
  return () => { if (session) store.saveSession({ ...session, finishedAt: new Date().toISOString() }); peer?.destroy(); wake?.release?.(); };
}

export async function join(root, code, w = 1) {
  const WK = pad(w), ID = 'lantern-' + WK + '-';
  const bank = await loadTexts(WK + '-quiz'); let conn, names = [], name = '', level = 'B';
  const answers = {}, total = bank.flatMap(t => t.questions).length, KEY = 'lr:join:' + code.toUpperCase();
  let onSaved, finished, gone;
  const persist = () => { try { localStorage.setItem(KEY, JSON.stringify({ name, level, answers })); } catch {} };
  const note = t => { const m = root.querySelector('#msg'); if (m) m.textContent = t; };
  root.innerHTML = `<div class="paper"><h2>${quizName(w)}</h2><p>Connecting to your teacher…</p></div>`;
  const form = () => root.innerHTML = `<div class="paper"><h2>Who are you?</h2>${names.length ? names.map(s => `<p><button data-n="${esc(s.name)}" data-l="${s.level}" type="button">${esc(s.name)}</button></p>`).join('') : `<p>Could not reach the teacher’s computer. You can still do the quiz. At the end you will get a code to give your teacher.</p><p><label>Name: <input id="nm" autocomplete="off"></label> Level: ${['A', 'B', 'C'].map(l => `<button data-l2="${l}" type="button">${NAMES[l]}</button>`).join(' ')}</p>`}</div>`;
  const quiz = () => {
    root.innerHTML = `<div class="paper"><h2>${quizName(w)}</h2><p>Read, then choose. You can change answers.</p>${bank.map(t => `<section><h3>${esc(t.title)}</h3>${t.levels[level].map(p => `<p${t.genre === 'poem' ? ' class="poem"' : ''}>${p.map(s => `<sup>${s.id.slice(1)}</sup>${bold(esc(s.text))}`).join(t.genre === 'poem' ? '<br>' : ' ')}</p>`).join('')}${t.questions.map((q, i) => `<fieldset><legend><b>${i + 1}. ${esc(q.stem)}</b></legend>${q.options.map(o => `<label><input type="radio" name="${q.id}" value="${o.key}"> ${o.key}. ${esc(o.text)}</label><br>`).join('')}</fieldset>`).join('')}</section>`).join('')}<p><button id="fin" type="button">Finish</button></p><p id="msg"></p></div>`;
    root.onchange = e => { if (e.target.type !== 'radio') return; answers[e.target.name] = e.target.value; persist(); conn?.open && conn.send({ t: 'ans', q: e.target.name, key: e.target.value }); };
    for (const [id, key] of Object.entries(answers)) { const r = root.querySelector(`input[name="${id}"][value="${key}"]`); if (r) r.checked = true; }
    const next = [...root.querySelectorAll('fieldset')].find(f => !f.querySelector('input:checked'));
    if (next && Object.keys(answers).length) { next.scrollIntoView({ block: 'center' }); next.querySelector('input').focus(); }
    root.querySelector('#fin').onclick = () => {
      const left = total - Object.keys(answers).length;
      if (left && !confirm(`${left} questions have no answer. Finish anyway?`)) return;
      let ended; const end = ok => ended ||= (finished = true, localStorage.removeItem(KEY), fx.confetti(), fx.sfx('chime'), root.innerHTML = `<div class="paper"><h2>Well read!</h2><p>${ok === true ? 'Your answers are saved. Tell your teacher you are done.' : '<b>Show your teacher this code before you close the page.</b>'}</p><p>Your result code:</p><textarea readonly rows="3" cols="30">${enc({ w, n: name, l: level, a: answers })}</textarea></div>`);
      if (conn?.open) { conn.send({ t: 'done' }); setTimeout(end, 6000); onSaved = () => end(true); } else end();
    };
  };
  root.onclick = e => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.n) { name = b.dataset.n; level = b.dataset.l; persist(); conn?.send({ t: 'pick', name, level }); quiz(); }
    if (b.dataset.l2) { level = b.dataset.l2; name = root.querySelector('#nm').value.trim() || 'Student'; quiz(); }
  };
  let peer;
  const link = () => new Promise((ok, no) => { peer = new Peer(); peer.on('open', () => { const c = peer.connect(ID + code.toUpperCase()); c.on('open', () => ok(c)); setTimeout(no, 7000); }); peer.on('error', no); });
  const bind = c => {
    conn = c;
    c.on('data', m => {
      if (m.t === 'roster') { names = m.names; if (!name) form(); }
      if (m.t === 'saved') onSaved?.();
      if (m.t === 'resume' && Object.keys(m.answers).some(k => !(k in answers))) { Object.assign(answers, { ...m.answers, ...answers }); persist(); quiz(); }
    });
    c.on('close', retry);
  };
  const retry = async () => {
    if (gone || finished) return;
    note('Connection lost. Your answers are safe. Reconnecting…');
    try { bind(await link()); if (name) { conn.send({ t: 'pick', name, level }); conn.send({ t: 'sync', answers }); } note(''); } catch { setTimeout(retry, 3000); }
  };
  try {
    await load(PEER); bind(await link());
    let back; try { back = JSON.parse(localStorage.getItem(KEY)); } catch {}
    if (back?.name) { ({ name, level } = back); Object.assign(answers, back.answers); conn.send({ t: 'pick', name, level }); conn.send({ t: 'sync', answers }); quiz(); }
  } catch {
    names = [];
    let back; try { back = JSON.parse(localStorage.getItem(KEY)); } catch {}
    if (back?.name) { ({ name, level } = back); Object.assign(answers, back.answers); quiz(); retry(); } else form();
  }
  return () => { gone = true; root.onclick = root.onchange = null; conn?.close(); peer?.destroy(); };
}
