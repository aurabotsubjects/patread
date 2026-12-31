// Year 5–6 reading statements, paraphrased from English Phase 2 (Te Mātaiaho). Check the wording against the official page before sharing.
// year 0 = both years. Quiz links come from each question's own `strands` tag, and every question also counts toward TD1.
export const STATEMENTS = [
  ['TD1', 'Text demands', 0, 'Reads year-level texts with abstract, implied and competing information'],
  ['CS5.1', 'Comprehension', 5, 'Strengthens inferences using explicit and implicit evidence plus prior knowledge'],
  ['CS5.2', 'Comprehension', 5, 'Summarises by selecting key details and showing how they connect'],
  ['CS5.3', 'Comprehension', 5, 'Draws supported conclusions from key and implied details'],
  ['CS6.1', 'Comprehension', 6, 'Refines inferences by comparing them with others’ interpretations'],
  ['CS6.2', 'Comprehension', 6, 'Summarises how ideas develop across the whole text'],
  ['CS6.3', 'Comprehension', 6, 'Draws reasoned conclusions linked to broader ideas or the author’s intent'],
  ['TF5.1', 'Text form', 5, 'Identifies a text’s structure and how it communicates ideas'],
  ['TF5.2', 'Text form', 5, 'Explores literal and figurative language, mood and meaning'],
  ['TF5.3', 'Text form', 5, 'Explains how language and visual features affect the audience'],
  ['TF6.1', 'Text form', 6, 'Evaluates how well structure, language and visuals suit a purpose'],
  ['TF6.2', 'Text form', 6, 'Explains how language creates impact'],
  ['TF6.4', 'Text form', 6, 'Identifies persuasive techniques and their effect'],
  ['V5.1', 'Vocabulary', 5, 'Infers word meanings from context and morphemes, including multiple affixes'],
  ['V6.1', 'Vocabulary', 6, 'Works out challenging words independently from context and morphemes'],
  ['V6.2', 'Vocabulary', 6, 'Identifies idioms and expressions from own and others’ cultures'],
  ['CA5.1', 'Critical analysis', 5, 'Identifies how people, places or ideas are portrayed and how that shapes the view'],
  ['CA5.2', 'Critical analysis', 5, 'Considers messages in traditional stories, including pūrākau'],
  ['CA6.1', 'Critical analysis', 6, 'Compares how people, places or ideas are represented across texts'],
  ['CA6.2', 'Critical analysis', 6, 'Identifies bias, such as one-sided presentation or omitted information'],
  ['IC5.1', 'Interpretations', 5, 'Connects texts to own knowledge and discusses how others interpret them'],
  ['IC5.2', 'Interpretations', 5, 'Shares interpretations while acknowledging other views'],
  ['IC6.1', 'Interpretations', 6, 'Connects texts to knowledge, experiences and cultural understanding'],
  ['IC6.2', 'Interpretations', 6, 'Builds on others’ ideas in discussion'],
  ['IC6.3', 'Interpretations', 6, 'Gives evidence-based interpretations of how texts convey messages'],
].map(([id, strand, year, text]) => ({ id, strand, year, text }));

export const NOT_COVERED = 'Not covered by this programme, so never ticked: using vocabulary from other learning areas; media texts (images, sound, layout, who made them and whether to trust them); writing; oral language.';
export const DEFAULTS = { minQ: 6, secure: 70, developing: 50, weeks: 2 };
export const LABEL = { none: ['·', 'Not started'], building: ['○', 'Building'], developing: ['◐', 'Developing'], secure: ['✔', 'Secure'], confirmed: ['◉', 'Teacher-confirmed'] };
export const applies = (st, student) => st.year === 0 || st.year === student.year || student.year === 6;

// Quiz evidence for one student and statement, then the teacher's override if there is one.
export function statusOf(data, st, studentId) {
  const t = { ...DEFAULTS, ...data.app.thresholds }, evidence = [], weeks = new Set();
  let n = 0, ok = 0;
  for (const [week, all] of Object.entries(data.results)) for (const a of all[studentId]?.answers || []) {
    if (st.id !== 'TD1' && !a.strands?.includes(st.id)) continue;
    n++; ok += a.correct; weeks.add(week.slice(0, 3));   // practice tests belong to the same week as that week’s quiz evidence.push({ week, q: a.qId, correct: a.correct });
  }
  const pct = n ? Math.round(100 * ok / n) : 0, enough = n >= t.minQ;
  const quiz = !n ? 'none' : enough && pct >= t.secure && weeks.size >= t.weeks ? 'secure' : enough && pct >= t.developing ? 'developing' : 'building';
  const o = data.overrides?.[studentId]?.[st.id], base = { quiz, n, ok, pct, weeks: weeks.size, evidence };
  return o && !o.cleared ? { ...base, status: 'confirmed', source: 'teacher', note: o.note, at: o.at } : { ...base, status: quiz, source: n ? 'quiz' : 'none' };
}

export const snapshot = (data, student) => Object.fromEntries(STATEMENTS.filter(s => applies(s, student)).map(s => {
  const r = statusOf(data, s, student.id);
  return [s.id, { status: r.status, source: r.source, evidence: r.note ? [{ teacherNote: r.note, at: r.at }, ...r.evidence] : r.evidence }];
}));

// Saved results keep the tags a question had when it was marked. When a quiz is retagged, this brings them up to date.
// Returns true if anything changed, so the caller can rewrite the curriculum files.
export function refreshStrands(data, week, bank) {
  const now = new Map(bank.flatMap(t => t.questions).map(q => [q.id, q.strands]));
  let changed = false;
  for (const r of Object.values(data.results[week] || {})) for (const a of r.answers || []) {
    const s = now.get(a.qId);
    if (s && JSON.stringify(s) !== JSON.stringify(a.strands)) { a.strands = s; changed = true; }
  }
  return changed;
}
