// Google Fonts support. Nothing is requested from Google until someone chooses a Google font.
export const GROUPS = [
  ['Easy to read', ['Lexend', 'Lexend Deca', 'Atkinson Hyperlegible', 'Andika', 'Comic Neue', 'Nunito']],
  ['Friendly and rounded', ['Fredoka', 'Baloo 2', 'Quicksand', 'Varela Round', 'Patrick Hand']],
  ['Clean sans-serif', ['Open Sans', 'Roboto', 'Lato', 'Source Sans 3', 'Noto Sans', 'Work Sans', 'Inter', 'Poppins', 'Montserrat']],
  ['Serif', ['Merriweather', 'Lora', 'Literata', 'Source Serif 4', 'Libre Baskerville', 'Crimson Pro', 'Noto Serif', 'PT Serif']],
];
export const OK = /^[A-Za-z0-9][A-Za-z0-9 ]{0,59}$/;   // a Google Fonts family name, safe to put in a URL and in CSS

const loaded = new Map();
const addLink = href => new Promise(done => {
  const l = document.createElement('link');
  l.rel = 'stylesheet'; l.href = href;
  l.onload = () => done(true);
  l.onerror = () => { l.remove(); done(false); };
  document.head.append(l);
});

// Loads one family. Tries regular, bold and italics first, then fewer styles, because Google refuses the whole request if a font lacks one.
export function ensureFont(name) {
  if (!name || !OK.test(name)) return Promise.resolve(false);
  if (loaded.has(name)) return loaded.get(name);
  const fam = encodeURIComponent(name).replace(/%20/g, '+'), base = 'https://fonts.googleapis.com/css2?family=' + fam;
  const tries = [':ital,wght@0,400;0,700;1,400;1,700', ':wght@400;700', ''].map(s => base + s + '&display=swap');
  const p = tries.reduce((chain, href) => chain.then(ok => ok || addLink(href)), Promise.resolve(false))
    .then(ok => ok ? document.fonts.load(`16px "${name}"`).then(() => true, () => true) : false);
  loaded.set(name, p);
  p.then(ok => { if (!ok) loaded.delete(name); });
  return p;
}

// Optional: with a free Google Fonts API key, the 400 most popular families can be listed.
export const savedKey = () => localStorage.getItem('lr:gfkey') || '';
export const savedList = () => { try { return JSON.parse(localStorage.getItem('lr:gflist')) || []; } catch { return []; } };
export async function fetchList(key) {
  const r = await fetch('https://www.googleapis.com/webfonts/v1/webfonts?sort=popularity&key=' + encodeURIComponent(key));
  if (!r.ok) throw new Error('Google did not accept that key (error ' + r.status + ').');
  const names = (await r.json()).items.map(f => f.family).filter(n => OK.test(n)).slice(0, 400);
  localStorage.setItem('lr:gfkey', key); localStorage.setItem('lr:gflist', JSON.stringify(names));
  return names;
}
export function forgetKey() { localStorage.removeItem('lr:gfkey'); localStorage.removeItem('lr:gflist'); }
