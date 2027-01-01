export const loadTexts = async id => (await fetch('content/' + id + '.json')).json();

// Key words are written **like this** in the content files and shown in bold.
export const bold = s => s.replace(/\*\*(.+?)\*\*/g, '<b>$1</b>');

// Sentence numbers in the left margin: each is placed beside the line on which its sentence starts.
// Measured from the page, so it is redone whenever the text re-wraps.
function place(p) {
  if (!p.clientWidth) return;                       // hidden: keep the last layout
  const top = p.getBoundingClientRect().top, half = parseFloat(getComputedStyle(p).fontSize) * .7, lines = [];
  for (const s of p.querySelectorAll('.sn')) {
    const y = s.getBoundingClientRect().top - top, last = lines.at(-1);
    if (last && y - last.y < half) last.ns.push(s.textContent); else lines.push({ y, ns: [s.textContent] });
  }
  p.querySelectorAll('.gl').forEach(x => x.remove());
  for (const { y, ns } of lines) {
    const g = document.createElement('span');
    g.className = 'gl'; g.style.top = y + 'px'; g.setAttribute('aria-hidden', 'true');
    g.textContent = ns.length > 2 ? ns[0] + '–' + ns.at(-1) : ns.join(' ');
    p.append(g);
  }
}
const resized = typeof ResizeObserver === 'function' ? new ResizeObserver(es => es.forEach(e => place(e.target))) : null;
export function gutter(root) {
  root.querySelectorAll('.gut').forEach(p => { place(p); resized?.observe(p); });
  document.fonts?.ready.then(() => root.querySelectorAll('.gut').forEach(place));
}
