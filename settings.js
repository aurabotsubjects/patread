import * as fx from './fx.js';
export function settings(root) {
  const p = fx.get(), chk = (k, label, help) => `<p><label><input type="checkbox" data-k="${k}"${p[k] ? ' checked' : ''}> <b>${label}</b></label><br><small>${help}</small></p>`;
  root.innerHTML = `<div class="paper"><p><a href="#/">Back to all weeks</a></p><h2>Settings</h2><p><small>Saved on this device only.</small></p>
  ${chk('calm', 'Calm mode', 'Turns off all non-essential movement and sound.')}${chk('sound', 'Sound effects', 'Off by default. Stamps and chimes. Calm mode keeps them silent.')}
  <p><label><b>Text size</b> <select data-k="size">${[[100, 'Normal'], [115, 'Larger'], [130, 'Largest']].map(([v, t]) => `<option value="${v}"${p.size == v ? ' selected' : ''}>${t}</option>`).join('')}</select></label></p>
  ${chk('dys', 'Easier-to-read text', 'Clear plain font with wider letter and word spacing.')}${chk('tint', 'Cream page tint', 'A softer background behind reading text.')}
  <p><button type="button" id="test">Test sound</button> <a href="#/class">Class list, data folder and backup</a></p></div>`;
  root.onchange = e => { const k = e.target.dataset.k; if (k) fx.set(k, e.target.type === 'checkbox' ? e.target.checked : Number(e.target.value)); };
  root.querySelector('#test').onclick = () => fx.sfx('chime');
  return () => { root.onchange = null; };
}
