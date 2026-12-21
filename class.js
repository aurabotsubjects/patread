import * as store from './store.js';
import { pics } from './config.js';
const esc = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const AVATARS = { pip: 'Pip', 'pip-happy': 'Happy Pip', 'pip-think': 'Thinking Pip', 'strand-comprehension': 'Scroll', 'strand-vocabulary': 'Word tree', 'strand-text-form': 'Brush', 'strand-critical': 'Scales', 'strand-connections': 'Speech', 'strand-demands': 'Mountain' };
const pick = (field, value, options, label) => `<select data-f="${field}" aria-label="${label}">${options.map(([v, t]) => `<option value="${v}"${String(v) === String(value) ? ' selected' : ''}>${t}</option>`).join('')}</select>`;

export async function classPage(root) {
  await store.init();
  let message = '';
  const draw = () => {
    const list = store.students();
    const folder = !store.canPickFolder
      ? '<p>This browser cannot save to a folder. Use Chrome or Edge on the teacher’s computer, or keep a backup file after each session.</p>'
      : store.dir ? `<p>Saving to the folder <b>${esc(store.dir.name)}</b>.</p><p><button data-do="pick">Choose another folder</button></p>`
      : store.saved ? `<p>Your folder <b>${esc(store.saved.name)}</b> needs permission again.</p><p><button data-do="open">Reconnect folder</button> <button data-do="pick">Choose another folder</button></p>`
      : '<p>Choose an empty folder for the class data, for example <b>PAT-Prep-Data</b>.</p><p><button data-do="pick">Choose data folder</button></p>';
    root.innerHTML = `<div class="paper"><p><a href="#/week/1">Back to Week 1</a></p><h2>Your class</h2>
    <p role="status"><b>${esc(message || store.problem)}</b></p>
    <section><h3>Data folder</h3>${folder}<p>Student names stay on this computer. Use first names or nicknames only, and check your school’s privacy policy before using this with students. Never put this folder on GitHub.</p></section>
    <section><h3>Students (${list.length})</h3>${list.length ? `<table class="roster"><tr><th></th><th>First name</th><th>Level</th><th>Year</th><th>Avatar</th><th></th></tr>${list.map(s => `<tr data-id="${s.id}">
      <td><img src="${pics[s.avatar] || pics.pip}" alt=""></td><td><input data-f="displayName" value="${esc(s.displayName)}" aria-label="Name" size="12"></td>
      <td>${pick('level', s.level, [['A', '● A'], ['B', '▲ B'], ['C', '■ C']], 'Level')}</td><td>${pick('year', s.year, [[5, '5'], [6, '6']], 'Year')}</td>
      <td>${pick('avatar', s.avatar, Object.entries(AVATARS), 'Avatar')}</td><td><button data-do="remove">Remove</button></td></tr>`).join('')}</table>` : '<p>No students yet. Add your class below.</p>'}
    <h3>Add students</h3><p>One per line: a name, and a level if you know it, such as <code>Aroha A</code>. Without one they start at B.</p>
    <textarea id="names" rows="5" cols="28" aria-label="New students"></textarea><p><button data-do="add">Add students</button></p></section>
    <section><h3>Backup</h3><p><button data-do="export">Save backup file</button> <label>Restore from a backup <input type="file" id="file" accept=".json"></label></p></section></div>`;
  };
  const attempt = async (job, done = '') => {
    try { await job(); message = done; } catch (e) { if (e.name !== 'AbortError') message = 'That did not work. ' + e.message; }
    draw();
  };
  root.onclick = e => {
    const action = e.target.closest('button')?.dataset.do;
    if (!action) return;
    const id = e.target.closest('tr')?.dataset.id;
    if (action === 'pick' || action === 'open') attempt(() => store.connect(action === 'pick'), 'Folder connected.');
    if (action === 'remove' && confirm('Remove this student from the class? Their saved results are kept.')) attempt(() => store.updateStudent(id, { removed: true }));
    if (action === 'add') {
      const lines = root.querySelector('#names').value.split('\n').map(l => l.trim()).filter(Boolean);
      const skipped = lines.filter(l => { const m = l.match(/^(.*?)\s+([ABC])$/i); return !store.addStudent({ displayName: m ? m[1] : l, level: m ? m[2].toUpperCase() : 'B' }); });
      message = skipped.length ? `Already on the roster, so not added again: ${skipped.join(', ')}. Add a last initial to tell two students apart.` : '';
      draw();
    }
    if (action === 'export') {
      const a = document.createElement('a');
      a.href = URL.createObjectURL(new Blob([JSON.stringify(store.data, null, 1)], { type: 'application/json' }));
      a.download = `lantern-backup-${new Date().toISOString().slice(0, 10)}.json`; a.click();
    }
  };
  root.onchange = e => {
    if (e.target.id === 'file') return void attempt(async () => store.restore(await e.target.files[0].text()), 'Backup restored.');
    const field = e.target.dataset.f, id = e.target.closest('tr')?.dataset.id;
    if (!field || !id) return;
    const value = field === 'year' ? Number(e.target.value) : e.target.value;
    message = store.updateStudent(id, { [field]: value }) ? '' : 'Each student needs a different name.';
    draw();
  };
  draw();
  return () => { root.onclick = root.onchange = null; };
}
