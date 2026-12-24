// Display and sound settings, kept on this device only. Calm mode switches off all non-essential motion and sound.
import { ensureFont, OK } from './fonts.js';
const KEY = 'lr:prefs', DEFAULT = { calm: false, sound: false, size: 100, dys: false, tint: false, fontUi: '', fontRead: '', fontPrint: '', fontsCustom: [] };
const APP_FONT = '"Space Mono",ui-monospace,monospace';
let prefs = { ...DEFAULT };
try { prefs = { ...DEFAULT, ...JSON.parse(localStorage.getItem(KEY)), ...(localStorage.getItem('calm') === '1' && { calm: true }) }; } catch {}

export const get = () => ({ ...prefs });
export const still = () => prefs.calm || matchMedia('(prefers-reduced-motion: reduce)').matches;

export function apply() {
  const b = document.body;
  b.classList.toggle('calm', prefs.calm); b.classList.toggle('dys', prefs.dys); b.classList.toggle('tint', prefs.tint);
  const root = document.documentElement.style, good = n => n && OK.test(n);
  root.fontSize = prefs.size + '%';
  // Page text, then the text students read on slides and in the quiz, then printables. The last two follow the one before unless chosen.
  const setVar = (name, value) => value ? root.setProperty(name, value) : root.removeProperty(name);
  setVar('--font-ui', good(prefs.fontUi) ? `"${prefs.fontUi}",${APP_FONT}` : prefs.dys ? 'Verdana,Tahoma,Arial,sans-serif' : '');
  setVar('--font-read', good(prefs.fontRead) ? `"${prefs.fontRead}",var(--font-ui)` : '');
  setVar('--font-print', good(prefs.fontPrint) ? `"${prefs.fontPrint}",var(--font-ui)` : '');
  for (const n of new Set([prefs.fontUi, prefs.fontRead, prefs.fontPrint])) if (good(n)) ensureFont(n);
  document.getElementById('calm')?.setAttribute('aria-pressed', prefs.calm);
  dispatchEvent(new Event('lr:prefs'));
}
export function setMany(changes) {
  Object.assign(prefs, changes); apply();
  try { localStorage.setItem(KEY, JSON.stringify(prefs)); localStorage.removeItem('calm'); } catch {}
}
export const set = (key, value) => setMany({ [key]: value });

let ctx;
const note = (f, t0, len, type = 'sine', vol = .2, to = f) => {
  const o = ctx.createOscillator(), g = ctx.createGain();
  o.type = type; o.frequency.setValueAtTime(f, ctx.currentTime + t0); o.frequency.exponentialRampToValueAtTime(to, ctx.currentTime + t0 + len);
  g.gain.setValueAtTime(vol, ctx.currentTime + t0); g.gain.exponentialRampToValueAtTime(.001, ctx.currentTime + t0 + len);
  o.connect(g).connect(ctx.destination); o.start(ctx.currentTime + t0); o.stop(ctx.currentTime + t0 + len);
};
// Off unless the person turned sound on, and always off in calm mode.
export function sfx(name) {
  if (!prefs.sound || prefs.calm) return;
  try {
    ctx ??= new AudioContext();
    if (name === 'stamp') { note(140, 0, .18, 'sine', .35, 45); note(900, 0, .05, 'square', .05, 300); }
    if (name === 'chime') [523, 659, 784].forEach((f, i) => note(f, i * .12, .5, 'triangle', .15));
  } catch {}
}

// Paper lanterns and ink petals fall once. Only transform and opacity change.
export function confetti() {
  if (still()) return;
  const box = document.createElement('div');
  box.className = 'confetti'; box.setAttribute('aria-hidden', 'true');
  box.innerHTML = Array.from({ length: 28 }, (_, i) => `<i class="${i % 3 ? 'lan' : 'pet'}" style="--x:${(i * 37) % 100}vw;--d:${(i % 7) * .18}s;--r:${(i * 53) % 360}deg"></i>`).join('');
  document.body.append(box);
  setTimeout(() => box.remove(), 3500);
}
