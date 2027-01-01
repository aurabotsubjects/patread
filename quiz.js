import { loadTexts } from './content.js';
const PEER = 'vendor/peerjs.min.js', QR = 'vendor/qrcode.js', SCAN = 'vendor/jsQR.js';
import * as store from './store.js';
import * as fx from './fx.js';
import { pad, quizName, weekOf } from './weeks.js';
import { bold, gutter } from './content.js';
const NAMES = { A: '● A Spark', B: '▲ B Torch', C: '■ C Beacon' };
const load = src => new Promise((ok, no) => { const s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = no; document.head.append(s); });
const esc = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const dec = c => JSON.parse(decodeURIComponent(escape(atob(c.trim()))));
// Result code, kept short so its QR code is easy to scan: LR2.week.level.answers-in-question-order.name
const packCode = (w, n, l, a, qs) => `LR2.${w}.${l}.${qs.map(q => a[q.id] || '-').join('')}.${n}`;
// Also reads the longer codes made by the earlier version.
function readCode(text, qs) {
  const c = text.trim();
  if (!c.startsWith('LR2.')) return dec(c);
  const [, w, l, marks, n] = c.match(/^LR2\.(\d+(?:p\d)?)\.([ABC])\.([A-D-]+)\.(.+)$/);
  const a = {}; if (marks.length === qs.length) qs.forEach((q, i) => { if (marks[i] !== '-') a[q.id] = marks[i]; });
  return { w, l, n, a, short: marks.length !== qs.length };
}
function qrSvg(text) {
  qrcode.stringToBytes = qrcode.stringToBytesFuncs['UTF-8'];   // keeps macrons in names
  const qr = qrcode(0, 'M'); qr.addData(text); qr.make();
  return qr.createSvgTag({ cellSize: 4, margin: 16, scalable: true });
}

// Each student sees the options in their own order (stable if they reconnect). Saved answers keep the original keys.
const hash = s => { let h = 2166136261; for (const c of s) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return h >>> 0; };
const mixed = (q, who) => [...q.options].sort((a, b) => hash(who + q.id + a.key) - hash(who + q.id + b.key));
const SKILL = { R: 'Finding facts', LI: 'Inference', CI: 'Linking clues', 'I&I': 'Big ideas', 'C&E': 'The writer’s choices' };
const TIP = { R: 'Go back to the line and check every word of the option.', LI: 'Ask what the sentences around it tell you.', CI: 'Find at least two clues before you choose.', 'I&I': 'Test your answer against the beginning, middle and end.', 'C&E': 'Ask why the writer put it that way.' };
// Skill stars for the finish screen. No score and no ranking.
function stars(result) {
  const rows = Object.entries(result.byType).map(([t, [ok, n]]) => [t, ok / n]);
  const next = [...rows].sort((a, b) => a[1] - b[1])[0];
  return `<ul class="stars">${rows.map(([t, p]) => { const n = Math.round(p * 4); return `<li>${SKILL[t]} <span class="starrow" aria-label="${n} of 4 stars">${[0, 1, 2, 3].map(i => `<span style="--i:${i}">${i < n ? '★' : '☆'}</span>`).join('')}</span></li>`; }).join('')}</ul><p><b>Next step:</b> ${next[1] < 1 ? TIP[next[0]] : 'Try explaining your proof to someone else.'}</p>`;
}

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
  const roster = store.students().map(s => ({ name: s.displayName, level: s.level })), joined = {}, seen = new Set();
  const total = bank.flatMap(t => t.questions).length;
  let session;
  let peer, wake;
  root.innerHTML = `<div class="paper"><p class="noprint"><a href="#/week/${weekOf(w)}">Back</a></p><h2>${quizName(w)}: ${bank.flatMap(t => t.questions).length} questions</h2>
  <p>${roster.length} students on the roster. <a href="#/class">Edit the class and data folder</a></p><p id="folder" role="status"></p>
  <p><button id="go" type="button">Start quiz</button></p><p><small>Allow about 30 to 35 minutes. No one is locked out.</small></p><p id="net" role="status"></p><div id="live"></div>
  <h3>If devices cannot connect</h3><p><a href="#/paper/${w}">Print a paper copy and enter the answers</a></p>
  <h3>Result codes (offline students)</h3><textarea id="imp" rows="2" cols="40" placeholder="Paste a result code"></textarea> <button id="add" type="button">Import code</button>
  <p><button id="scan" type="button">Scan a student’s result QR with the camera</button></p><div id="cam" hidden><video playsinline muted style="width:100%;max-width:22rem"></video><p><button id="stop" type="button">Stop camera</button></p></div><p id="imported" role="status"></p>
  <p><button id="dl" type="button">Download all results (JSON)</button></p><div id="out"></div></div>`;
  const q = s => root.querySelector(s);
  const draw = () => {
    q('#folder').innerHTML = store.dir ? `Saving to the folder <b>${esc(store.dir.name)}</b>. ${esc(store.problem)}` : store.canPickFolder ? '<b>No data folder is connected.</b> <button id="open" type="button">Connect folder</button>' : 'This browser cannot save to a folder. Save a backup from the Class page afterwards.';
    const open = q('#open'); if (open) open.onclick = async () => { try { await store.connect(); session ? draw() : route(); } catch (e) { if (e.name !== 'AbortError') alert(e.message); } };
    q('#out').innerHTML = '<ul>' + Object.values(store.data.results[WK] || {}).map(r => `<li>${esc(r.studentName)} (${r.level}): ${r.score}/${r.outOf}</li>`).join('') + '</ul>';
    const live = q('#live'); if (!live || !peer) return;
    live.innerHTML = `<p>Join code <b>${code}</b></p><div id="qr" class="qrframe"></div><p>Joined: ${Object.keys(joined).length} of ${roster.length}. Keep this tab open.</p><ul>${roster.map(s => { const j = joined[s.name]; const fresh = j && !seen.has(s.name); if (j) seen.add(s.name); return `<li class="${fresh ? 'pop' : ''}">${j ? '<img class="boat" src="art/lantern.webp" alt="">' : ''}${esc(s.name)}: ${j ? `<progress max="${j.total}" value="${j.n}"></progress> ${j.n}/${j.total} <button type="button" data-remove="${esc(s.name)}">Remove device</button>` : 'not joined'}</li>`; }).join('')}</ul>`;
    live.querySelectorAll('[data-remove]').forEach(b => b.onclick = () => { const j = joined[b.dataset.remove]; j?.c?.send({ t: 'removed' }); setTimeout(() => j?.c?.close(), 300); delete joined[b.dataset.remove]; draw(); });
    q('#qr').innerHTML = qrSvg(`${location.origin}${location.pathname}#/join/${w}/${code}`);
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
    peer.on('error', () => { q('#net').textContent = 'The live link is not working (no internet, or the network blocks it). Students can still scan the QR code and do the quiz. Then scan each student’s result QR below.'; });
    peer.on('connection', c => {
      c.on('open', () => c.send({ t: 'roster', names: roster }));
      c.on('data', async m => {
        if (m.t === 'pick') { const old = joined[m.name]; joined[m.name] = { n: old?.n || 0, total: bank.flatMap(t => t.questions).length, answers: old?.answers || {}, level: m.level, c }; c.send({ t: 'resume', answers: joined[m.name].answers }); }
        const j = joined[m.name || c.meta]; if (m.t === 'pick') { c.meta = m.name; if (!session.joined.includes(m.name)) { session.joined.push(m.name); store.saveSession(session); } }
        const s = joined[c.meta]; if (!s || s.c !== c) return;
        if (m.t === 'sync') { Object.assign(s.answers, m.answers); s.n = Object.keys(s.answers).length; }
        if (m.t === 'ans') { s.answers[m.q] = m.key; s.n = Object.keys(s.answers).length; }
        if (m.t === 'done') { if (await store.saveResult(mark(bank, c.meta, s.level, s.answers))) c.send({ t: 'saved' }); }
        draw();
      });
    });
    draw();
  };
  const importCode = async text => {
    const qs = bank.flatMap(t => t.questions);
    let d; try { d = readCode(text, qs); } catch { return { msg: 'That code did not work. Copy or scan the whole code again.' }; }
    if (d.w && String(d.w) !== String(w)) return { msg: `That code is for ${quizName(d.w)}. Open that one and try again there.` };
    if (d.short) return { msg: 'That code has a different number of questions. Refresh both devices and try again.' };
    if (!store.byName(d.n)) return { msg: `No student called “${d.n}” is on the roster. Add them on the Class page, then try again.` };
    const r = mark(bank, d.n, d.l, d.a), ok = await store.saveResult(r);
    draw();
    return { ok, msg: `${d.n}: ${r.score}/${r.outOf}. ${ok ? 'Saved.' : 'Held in this browser, but not in your data folder yet. Connect the folder.'}` };
  };
  const say = t => { const o = q('#imported'); if (o) o.textContent = t; };
  q('#add').onclick = async () => { const r = await importCode(q('#imp').value); say(r.msg); if (r.ok) q('#imp').value = ''; else alert(r.msg); };
  let stream, frame, last;
  const stop = () => { cancelAnimationFrame(frame); stream?.getTracks().forEach(t => t.stop()); stream = null; const c = q('#cam'); if (c) c.hidden = true; };
  q('#stop').onclick = stop;
  q('#scan').onclick = async () => {
    if (stream) return;
    try { await load(SCAN); stream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: 'environment', width: { ideal: 1280 } } }); }
    catch { return say('The camera could not start. Allow camera access in the browser, or paste the code instead.'); }
    const video = q('#cam video'), canvas = document.createElement('canvas'), pen = canvas.getContext('2d', { willReadFrequently: true });
    q('#cam').hidden = false; video.srcObject = stream; await video.play(); last = '';
    say('Hold the student’s screen up to the camera.');
    const look = async () => {
      if (!stream) return;
      if (video.videoWidth) {
        canvas.width = video.videoWidth; canvas.height = video.videoHeight; pen.drawImage(video, 0, 0);
        const found = jsQR(pen.getImageData(0, 0, canvas.width, canvas.height).data, canvas.width, canvas.height);
        if (found?.data && found.data !== last) { last = found.data; const r = await importCode(found.data); say(r.msg); if (r.ok) fx.sfx('chime'); }
      }
      frame = requestAnimationFrame(look);
    };
    look();
  };
  q('#dl').onclick = () => { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([JSON.stringify(Object.values(store.data.results[WK] || {}), null, 1)], { type: 'application/json' })); a.download = WK + '-quiz-results.json'; a.click(); };
  draw();
  return () => { stop(); if (session) store.saveSession({ ...session, finishedAt: new Date().toISOString() }); peer?.destroy(); wake?.release?.(); };
}

export async function join(root, code, w = 1) {
  const WK = pad(w), ID = 'lantern-' + WK + '-';
  const bank = await loadTexts(WK + '-quiz'); let conn, names = [], name = '', level = 'B';
  await load(QR).catch(() => {});   // loaded now so the result QR still draws if the connection drops
  const answers = {}, total = bank.flatMap(t => t.questions).length, KEY = 'lr:join:' + code.toUpperCase();
  let onSaved, finished, gone;
  const persist = () => { try { localStorage.setItem(KEY, JSON.stringify({ name, level, answers })); } catch {} };
  const note = t => { const m = root.querySelector('#msg'); if (m) m.textContent = t; };
  root.innerHTML = `<div class="paper"><h2>${quizName(w)}</h2><p>Connecting to your teacher…</p></div>`;
  const form = () => root.innerHTML = `<div class="paper"><h2>Who are you?</h2>${names.length ? names.map(s => `<p><button data-n="${esc(s.name)}" data-l="${s.level}" type="button">${esc(s.name)}</button></p>`).join('') : `<p>Could not reach the teacher’s computer. You can still do the quiz. At the end you will get a code to give your teacher.</p><p><label>Name: <input id="nm" autocomplete="off"></label> Level: ${['A', 'B', 'C'].map(l => `<button data-l2="${l}" type="button">${NAMES[l]}</button>`).join(' ')}</p>`}</div>`;
  const quiz = () => {
    root.innerHTML = `<div class="paper"><h2>${quizName(w)}</h2><p>Read, then choose. You can change answers.</p>${bank.map(t => `<section><h3>${esc(t.title)}</h3>${t.levels[level].map(p => `<p class="gut${t.genre === 'poem' ? ' poem' : ''}">${p.map(s => `<sup class="sn">${s.id.slice(1)}</sup>${bold(esc(s.text))}`).join(t.genre === 'poem' ? '<br>' : ' ')}</p>`).join('')}${t.questions.map((q, i) => `<fieldset><legend><b>${i + 1}. ${esc(q.stem)}</b></legend>${mixed(q, name).map((o, k) => `<label><input type="radio" name="${q.id}" value="${o.key}"> ${'ABCD'[k]}. ${esc(o.text)}</label><br>`).join('')}</fieldset>`).join('')}</section>`).join('')}<p><button id="fin" type="button">Finish</button></p><p id="msg"></p></div>`;
    gutter(root);
    root.onchange = e => { if (e.target.type !== 'radio') return; e.target.closest('fieldset').classList.remove('gap'); answers[e.target.name] = e.target.value; persist(); conn?.open && conn.send({ t: 'ans', q: e.target.name, key: e.target.value }); };
    for (const [id, key] of Object.entries(answers)) { const r = root.querySelector(`input[name="${id}"][value="${key}"]`); if (r) r.checked = true; }
    const next = [...root.querySelectorAll('fieldset')].find(f => !f.querySelector('input:checked'));
    if (next && Object.keys(answers).length) { next.scrollIntoView({ block: 'center' }); next.querySelector('input').focus(); }
    root.querySelector('#fin').onclick = () => {
      const left = total - Object.keys(answers).length;
      const gaps = [...root.querySelectorAll('fieldset')].filter(f => !f.querySelector('input:checked'));
      root.querySelectorAll('fieldset').forEach(f => f.classList.toggle('gap', gaps.includes(f)));
      if (left && !confirm(`${left} questions have no answer. They are outlined in red. Finish anyway?`)) return void gaps[0].scrollIntoView({ block: 'center' });
      let ended; const end = ok => ended ||= (finished = true, localStorage.removeItem(KEY), fx.confetti(), fx.sfx('chime'), root.innerHTML = `<div class="paper"><h2>Well read!</h2>${stars(mark(bank, name, level, answers))}<p>${ok === true ? 'Your answers are saved. Tell your teacher you are done.' : '<b>Show your teacher this code before you close the page.</b>'}</p><div class="resultqr">${window.qrcode ? qrSvg(packCode(w, name, level, answers, bank.flatMap(t => t.questions))) : ''}</div><p>Your result code:</p><textarea readonly rows="3" cols="30">${packCode(w, name, level, answers, bank.flatMap(t => t.questions))}</textarea></div>`);
      if (conn?.open) { conn.send({ t: 'done' }); setTimeout(end, 6000); onSaved = () => end(true); } else end();
    };
  };
  root.onclick = e => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.n) { name = b.dataset.n; level = b.dataset.l; persist(); conn?.send({ t: 'pick', name, level }); quiz(); }
    if (b.dataset.l2) { level = b.dataset.l2; name = root.querySelector('#nm').value.trim() || 'Student'; quiz(); }
  };
  let peer;
  const link = () => new Promise((ok, no) => { peer = new Peer(); peer.on('open', () => { const c = peer.connect(ID + code.toUpperCase()); c.on('open', () => ok(c)); setTimeout(no, 7000); }); peer.on('error', no); setTimeout(no, 9000); });
  const bind = c => {
    conn = c;
    c.on('data', m => {
      if (m.t === 'roster') { names = m.names; if (!name) form(); }
      if (m.t === 'saved') onSaved?.();
      if (m.t === 'removed') { gone = true; localStorage.removeItem(KEY); root.innerHTML = '<div class="paper"><h2>Your teacher removed this device</h2><p>Scan the code again if you need to rejoin.</p></div>'; }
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

// Fallback when devices cannot connect: a printable copy of the quiz and a fast mark-entry grid for the teacher.
export async function paper(root, w = 1) {
  const bank = await loadTexts(pad(w) + '-quiz'), qs = bank.flatMap(t => t.questions);
  await store.init();
  const list = store.students(), picks = {};
  const copy = l => `<div class="set skip" data-set="${l}">${bank.map(t => `<section><h4>${NAMES[l]} · ${quizName(w)} · Name: ____________</h4><h2>${esc(t.title)}</h2>${t.levels[l].map(p => `<p class="gut${t.genre === 'poem' ? ' poem' : ''}">${p.map(s => `<sup class="sn">${s.id.slice(1)}</sup>${bold(esc(s.text))}`).join(t.genre === 'poem' ? '<br>' : ' ')}</p>`).join('')}${t.questions.map(q => `<div><p><b>${qs.indexOf(q) + 1}. ${esc(q.stem)}</b><br>${q.options.map(o => `○ ${o.key}. ${esc(o.text)}`).join('<br>')}</p></div>`).join('')}</section>`).join('')}</div>`;
  root.innerHTML = `<div class="paper pack"><div class="noprint"><p><a href="#/quiz/${w}">Back</a></p><h2>${quizName(w)} on paper</h2><p>Print: ${['A', 'B', 'C'].map(l => `<button type="button" data-print="${l}">${NAMES[l]}</button>`).join(' ')}</p>
    <h3>Enter answers</h3><p>Choose a student, then tap their letters. Leave blanks blank.</p><p><select id="who" aria-label="Student"><option value="">Choose a student</option>${list.map(s => `<option value="${s.id}">${esc(s.displayName)} (${s.level})</option>`).join('')}</select></p>
    <table class="markgrid">${qs.map((q, i) => `<tr><th>${i + 1}</th>${q.options.map(o => `<td><button type="button" data-q="${q.id}" data-k="${o.key}" aria-pressed="false">${o.key}</button></td>`).join('')}</tr>`).join('')}</table>
    <p><button type="button" id="save">Save this student</button></p><p id="said" role="status"></p></div>${['A', 'B', 'C'].map(copy).join('')}</div>`;
  gutter(root);
  const show = () => root.querySelectorAll('[data-q]').forEach(b => b.setAttribute('aria-pressed', picks[b.dataset.q] === b.dataset.k));
  root.onclick = async e => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.print) { root.querySelectorAll('.set').forEach(s => s.classList.toggle('skip', s.dataset.set !== b.dataset.print)); print(); }
    if (b.dataset.q) { picks[b.dataset.q] = picks[b.dataset.q] === b.dataset.k ? undefined : b.dataset.k; show(); }
    if (b.id === 'save') {
      const s = list.find(x => x.id === root.querySelector('#who').value), said = root.querySelector('#said');
      if (!s) return void (said.textContent = 'Choose a student first.');
      if (store.data.results[pad(w)]?.[s.id] && !confirm(`${s.displayName} already has a result for this quiz. Replace it?`)) return;
      const r = mark(bank, s.displayName, s.level, picks), ok = await store.saveResult(r);
      said.textContent = `${s.displayName}: ${r.score}/${r.outOf}. ${ok ? 'Saved.' : 'Held in this browser. Connect your data folder to write it to disk.'}`;
      Object.keys(picks).forEach(k => delete picks[k]); show(); root.querySelector('#who').value = '';
    }
  };
  root.onchange = e => { if (e.target.id !== 'who') return; Object.keys(picks).forEach(k => delete picks[k]); for (const a of store.data.results[pad(w)]?.[e.target.value]?.answers || []) if (a.chosen) picks[a.qId] = a.chosen; show(); };
  return () => { root.onclick = root.onchange = null; };
}
