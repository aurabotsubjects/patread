// Teacher's data: kept in this browser as a cache and written to a folder the teacher chooses.
// Nothing here is ever sent anywhere.
import { snapshot } from './curriculum.js';
export const canPickFolder = 'showDirectoryPicker' in window;
const KEY = 'lr:data';
const now = () => new Date().toISOString();
const newId = () => 'stu_' + crypto.randomUUID().slice(0, 8);
const blank = () => ({ app: { version: 1, createdAt: now(), className: '', year: new Date().getFullYear(), term: 1 }, students: [], results: {}, overrides: {}, lessons: {} });
const read = k => { try { return JSON.parse(localStorage.getItem(k)); } catch { return null; } };

export let data, dir = null, saved = null, problem = '';
let ready, queue = Promise.resolve();

const cache = () => { try { localStorage.setItem(KEY, JSON.stringify(data)); return true; } catch { return false; } };

function idb(mode, run) {
  return new Promise((ok, no) => {
    const open = indexedDB.open('lantern', 1);
    open.onupgradeneeded = () => open.result.createObjectStore('kv');
    open.onerror = () => no(open.error);
    open.onsuccess = () => {
      const tx = open.result.transaction('kv', mode), req = run(tx.objectStore('kv'));
      tx.oncomplete = () => { open.result.close(); ok(req.result); };
      tx.onerror = () => no(tx.error);
    };
  });
}

// Loads the cache (bringing over the first quiz screen's roster and results) and the remembered folder.
export function init() {
  return ready ??= (async () => {
    data = read(KEY);
    if (!data) {
      data = blank();
      for (const s of read('lr:roster') || []) addStudent({ displayName: s.name, level: s.level }, false);
      for (const r of Object.values(read('lr:results') || {})) keep(r);
      cache();
    }
    data.overrides ??= {};
    data.lessons ??= {};
    if (canPickFolder) saved = await idb('readonly', s => s.get('dir')).catch(() => null) || null;
  })();
}

export const students = () => data.students.filter(s => !s.removed);
export const byName = name => students().find(s => s.displayName.toLowerCase() === String(name).trim().toLowerCase());

export function addStudent({ displayName, level = 'B', year = 5, avatar = 'pip' }, write = true) {
  displayName = String(displayName).trim();
  if (!displayName || byName(displayName)) return null;
  const s = { id: newId(), displayName, level, year, avatar, notes: '', levelHistory: [{ level, at: now() }], updatedAt: now() };
  data.students.push(s);
  if (write) saveRoster();
  return s;
}

// Returns false if the change would give two students the same name.
export function updateStudent(id, changes) {
  const s = data.students.find(x => x.id === id);
  if (!s) return false;
  if ('displayName' in changes) {
    changes.displayName = changes.displayName.trim();
    const other = byName(changes.displayName);
    if (!changes.displayName || (other && other !== s)) return false;
  }
  if (changes.level && changes.level !== s.level) s.levelHistory.push({ level: changes.level, at: now() });
  Object.assign(s, changes, { updatedAt: now() });
  saveRoster();
  return true;
}

function keep(r) {
  const s = byName(r.studentName);
  if (!s) return null;
  const week = 'w' + String(r.week).padStart(2, '0');
  return (data.results[week] ??= {})[s.id] = { ...r, studentId: s.id };
}

async function writeFile(path, value) {
  const parts = path.split('/'), name = parts.pop();
  let at = dir;
  for (const p of parts) at = await at.getDirectoryHandle(p, { create: true });
  const out = await (await at.getFileHandle(name, { create: true })).createWritable();
  await out.write(JSON.stringify(value, null, 1));
  await out.close();
}

// Writes are queued so two students finishing together cannot collide. Resolves false if the folder write failed.
function write(files) {
  if (!dir) return Promise.resolve(false);
  return queue = queue.then(async () => {
    try { for (const [p, v] of files) await writeFile(p, v); problem = ''; return true; }
    catch (e) { problem = 'Could not write to the data folder (' + e.name + '). Reconnect it on the Class page.'; return false; }
  });
}

const rosterFiles = () => [['app.json', data.app], ['roster.json', data.students],
  ...data.students.flatMap(s => [[`students/${s.id}/profile.json`, s], [`students/${s.id}/curriculum.json`, snapshot(data, s)]])];
const resultFiles = () => Object.entries(data.results).flatMap(([w, all]) => Object.entries(all).map(([id, r]) => [`results/${w}/${id}.json`, r]));

const lessonFiles = () => Object.entries(data.lessons).map(([k, v]) => [`lessons/${k}.json`, v]);

// The teacher's own notes on one lesson. Resolves 'folder', 'browser' or 'failed'.
export async function saveLesson(key, fields) {
  data.lessons[key] = { ...fields, updatedAt: now() };
  const cached = cache();
  if (!dir) return cached ? 'browser' : 'failed';
  return await write([[`lessons/${key}.json`, data.lessons[key]]]) ? 'folder' : 'failed';
}

export function saveRoster() { cache(); return write(rosterFiles()); }

// True only when the result is safely on this computer: in the folder, or in the browser where folders are unsupported.
export async function saveResult(result) {
  const r = keep(result);
  if (!r) return false;
  const cached = cache();
  if (!canPickFolder) return cached;
  return write([[`results/w${String(r.week).padStart(2, '0')}/${r.studentId}.json`, r], curriculumFile(r.studentId)]);
}
const curriculumFile = id => [`students/${id}/curriculum.json`, snapshot(data, data.students.find(s => s.id === id))];

// note = text to confirm a statement, or null to clear the teacher's confirmation.
export function setOverride(studentId, statementId, note) {
  ((data.overrides ??= {})[studentId] ??= {})[statementId] = { note, cleared: note === null, at: now() };
  cache();
  return write([curriculumFile(studentId)]);
}
export function setThreshold(key, value) { data.app.thresholds = { ...data.app.thresholds, [key]: value }; cache(); return write([['app.json', data.app]]); }
export const saveSession = s => write([[`sessions/${s.sessionId}.json`, s]]);

// Newest copy of each student, result and lesson note wins, so nothing is lost when folder and cache differ.
export function merge(other) {
  const ids = {};
  for (const s of other.students || []) {
    const mine = data.students.find(x => x.id === s.id) || (!s.removed && byName(s.displayName));
    if (!mine) data.students.push(s);
    else {
      ids[s.id] = mine.id;
      if (s.updatedAt > mine.updatedAt) Object.assign(mine, s, { id: mine.id });
    }
  }
  for (const [id, byStatement] of Object.entries(other.overrides || {})) for (const [sid, o] of Object.entries(byStatement)) {
    const mine = ((data.overrides ??= {})[ids[id] || id] ??= {});
    if (!mine[sid] || o.at > mine[sid].at) mine[sid] = o;
  }
  for (const [k, v] of Object.entries(other.lessons || {})) if (v && (!data.lessons[k] || v.updatedAt > data.lessons[k].updatedAt)) data.lessons[k] = v;
  for (const [week, all] of Object.entries(other.results || {})) for (const [id, r] of Object.entries(all)) {
    const sid = ids[id] || id, mine = (data.results[week] ??= {})[sid];
    if (!mine || r.savedAt > mine.savedAt) data.results[week][sid] = { ...r, studentId: sid };
  }
}

const missing = e => e.name === 'NotFoundError';
async function readJson(at, name) {
  try { return JSON.parse(await (await (await at.getFileHandle(name)).getFile()).text()); }
  catch (e) { if (missing(e)) return null; throw e; }  // a damaged file stops the connect; it is never overwritten
}

async function readFolder(handle) {
  const found = { app: await readJson(handle, 'app.json'), students: await readJson(handle, 'roster.json') || [], results: {}, overrides: {}, lessons: {} };
  try { for await (const [name] of (await handle.getDirectoryHandle('lessons')).entries()) if (name.endsWith('.json')) found.lessons[name.slice(0, -5)] = await readJson(await handle.getDirectoryHandle('lessons'), name); } catch (e) { if (!missing(e)) throw e; }
  for (const st of found.students) {
    try { const c = await readJson(await (await handle.getDirectoryHandle('students')).getDirectoryHandle(st.id), 'curriculum.json'); const o = {}; for (const [k, v] of Object.entries(c || {})) { const n = (v.evidence || []).find(x => x.teacherNote); if (v.source === 'teacher' && n) o[k] = { note: n.teacherNote, at: n.at }; } found.overrides[st.id] = o; } catch (e) { if (!missing(e)) throw e; }
  }
  let results;
  try { results = await handle.getDirectoryHandle('results'); } catch (e) { if (!missing(e)) throw e; return found; }
  for await (const [week, sub] of results.entries()) {
    if (sub.kind !== 'directory') continue;
    for await (const [name] of sub.entries()) {
      if (name.endsWith('.json')) (found.results[week] ??= {})[name.slice(0, -5)] = await readJson(sub, name);
    }
  }
  return found;
}

// Must be called from a click: browsers only grant folder access after one.
export async function connect(pickNew = false) {
  await init();
  const handle = !pickNew && saved ? saved : await window.showDirectoryPicker({ mode: 'readwrite' });
  if (await handle.requestPermission?.({ mode: 'readwrite' }) === 'denied') throw new Error('Permission was not given.');
  const found = await readFolder(handle);
  // A different class folder replaces what this browser holds, so two classes never mix.
  const otherClass = found.app && found.app.createdAt !== data.app.createdAt && students().length
    && !confirm('This folder holds another class. Press Cancel to open it on its own, or OK to combine it with the class in this browser.');
  if (otherClass) data = blank();
  if (found.app) data.app = found.app;
  merge(found);
  dir = saved = handle;
  await idb('readwrite', s => s.put(handle, 'dir')).catch(() => {});
  cache();
  const day = now().slice(0, 10);
  if (!await write([...rosterFiles(), ...resultFiles(), ...lessonFiles(), [`backups/${day}.json`, data]])) throw new Error(problem);
}

export async function restore(text) {
  await init();
  const backup = JSON.parse(text);
  if (!Array.isArray(backup.students) || !backup.results) throw new Error('This is not a Lantern Readers backup.');
  if (!students().length && backup.app) data.app = backup.app;
  merge(backup);
  cache();
  await write([...rosterFiles(), ...resultFiles(), ...lessonFiles()]);
}
