import * as fx from './fx.js';
import { GROUPS, OK, ensureFont, savedKey, savedList, fetchList, forgetKey } from './fonts.js';
const esc = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const SAMPLE = 'Ka mau te wehi. The quick brown fox jumps over the lazy dog. 0123456789';
const FONT_ROWS = [
  ['fontUi', 'All page text', 'Menus, buttons, headings and everything else.', 'App font (Space Mono)'],
  ['fontRead', 'Reading text', 'What students read on the slides and in the quiz.', 'Same as page text'],
  ['fontPrint', 'Printables', 'The print pack, lesson plans and teacher guides when printed.', 'Same as page text'],
];

export function settings(root) {
  let status = '';
  const render = () => {
    const p = fx.get(), chk = (k, label, help) => `<p><label><input type="checkbox" data-k="${k}"${p[k] ? ' checked' : ''}> <b>${label}</b></label><br><small>${help}</small></p>`;
    const extra = [...new Set([...p.fontsCustom, ...savedList()])];
    const options = (cur, def) => `<option value="">${def}</option>` + [...GROUPS, ...(p.fontsCustom.length ? [['Fonts you added', p.fontsCustom]] : []), ...(savedList().length ? [['Popular on Google Fonts', savedList().filter(n => !GROUPS.some(g => g[1].includes(n)))]] : [])]
      .map(([label, names]) => `<optgroup label="${esc(label)}">${names.map(n => `<option${n === cur ? ' selected' : ''}>${esc(n)}</option>`).join('')}</optgroup>`).join('')
      + (cur && !extra.some(n => n === cur) && !GROUPS.some(g => g[1].includes(cur)) ? `<option selected>${esc(cur)}</option>` : '');
    root.innerHTML = `<div class="paper"><p><a href="#/">Back to all weeks</a></p><h2>Settings</h2><p><small>Saved on this device only.</small></p>
  ${chk('calm', 'Calm mode', 'Turns off all non-essential movement and sound.')}${chk('sound', 'Sound effects', 'Off by default. Stamps and chimes. Calm mode keeps them silent.')}
  <p><label><b>Text size</b> <select data-k="size">${[[100, 'Normal'], [115, 'Larger'], [130, 'Largest']].map(([v, t]) => `<option value="${v}"${p.size == v ? ' selected' : ''}>${t}</option>`).join('')}</select></label></p>
  ${chk('dys', 'Easier-to-read text', 'Wider letter and word spacing, and a clear plain font unless you pick one below.')}${chk('tint', 'Cream page tint', 'A softer background behind reading text.')}
  <section><h3>Fonts</h3>
  <p><small>Fonts come from Google Fonts. Your browser contacts Google only when you choose one of these fonts, and it is not used otherwise. Chosen fonts are saved for offline use after they load once. Choices are saved on this device and do not change students’ devices.</small></p>
  ${FONT_ROWS.map(([k, label, help, def]) => `<div class="fontbox"><p><label><b>${label}</b> <select data-font="${k}">${options(p[k], def)}</select></label><br><small>${help}</small></p>
    <p class="fp" style="font-family:${p[k] && OK.test(p[k]) ? `'${p[k]}',` : ''}inherit">${SAMPLE}</p></div>`).join('')}
  <p><label><b>Add any Google Font</b> <input id="gfname" size="22" placeholder="for example Lexend"></label> <button type="button" id="gfadd">Add</button><br><small>Type the name exactly as it appears at fonts.google.com. It will then appear in the lists above.</small></p>
  <details><summary>Browse the whole Google Fonts list (optional)</summary>
    <p><small>Google needs a free API key for this. Create one in the Google Cloud Console for the “Web Fonts Developer API”. The key stays on this computer. The 400 most popular families are listed.</small></p>
    <p><input id="gfkey" type="password" size="30" placeholder="API key" autocomplete="off" aria-label="Google Fonts API key" value="${esc(savedKey())}"> <button type="button" id="gfsave">Load list</button>${savedKey() ? ' <button type="button" id="gfforget">Forget key</button>' : ''}</p></details>
  <p><button type="button" id="gfreset">Reset all fonts</button></p>
  <p role="status" id="gfstatus"><b>${esc(status)}</b></p></section>
  <p><button type="button" id="test">Test sound</button> <a href="#/class">Class list, data folder and backup</a></p></div>`;
    root.querySelector('#test').onclick = () => fx.sfx('chime');
  };
  const say = t => { status = t; const el = root.querySelector('#gfstatus'); if (el) el.innerHTML = `<b>${esc(t)}</b>`; };

  root.onchange = async e => {
    const t = e.target, k = t.dataset.k, f = t.dataset.font;
    if (k) return void fx.set(k, t.type === 'checkbox' ? t.checked : Number(t.value));
    if (!f) return;
    if (t.value && !await ensureFont(t.value)) { status = `Could not load “${t.value}”. Check that you are online and that the name is right.`; return render(); }
    fx.set(f, t.value);
    status = t.value ? `${t.value} is ready.` : 'Back to the app font.';
    render();
  };
  root.onclick = async e => {
    const id = e.target.id;
    if (id === 'gfadd') {
      const name = root.querySelector('#gfname').value.trim().replace(/\s+/g, ' ');
      if (!OK.test(name)) return say('Use letters, numbers and spaces only.');
      say('Checking with Google Fonts…');
      if (!await ensureFont(name)) return say(`Google Fonts has no font called “${name}”, or you are offline.`);
      const p = fx.get();
      if (!p.fontsCustom.includes(name)) fx.set('fontsCustom', [...p.fontsCustom, name]);
      status = `${name} added. Choose it from any list above.`; render();
    }
    if (id === 'gfsave') {
      const key = root.querySelector('#gfkey').value.trim();
      if (!key) return say('Paste your API key first.');
      say('Loading the list…');
      try { const n = await fetchList(key); status = `Loaded ${n.length} fonts.`; } catch (err) { status = 'Could not load the list. ' + err.message; }
      render();
    }
    if (id === 'gfforget') { forgetKey(); status = 'Key removed.'; render(); }
    if (id === 'gfreset') { fx.setMany({ fontUi: '', fontRead: '', fontPrint: '' }); status = 'Fonts reset.'; render(); }
  };
  render();
  return () => { root.onchange = null; root.onclick = null; };
}
