import { loadTexts } from './content.js';
import { pics, scenes, lineArt } from './config.js';
import { sceneKey } from './weeks.js';
import { bold } from './content.js';
const storyArt = (id, cls) => `<img class="${cls}" src="${scenes[sceneKey(id)]}" alt="" width="800" height="1200">`;
const DAYS1 = {
  d1: { file: 'w01-d1', head: 'Show what you can do', sub: 'Week 1, Monday. We are showing what we can already do as readers.', how: '<p>Read the story. Answer 5 questions. Check the proof.<br>Then do it again with a report.</p><p><b>I can</b> read a text carefully.<br><b>I can</b> answer questions and show where I found my answer.</p>', read: 'Read aloud once, then give silent reading time. Students read their own level on paper. Do not explain the text, as this is a baseline.' },
  d2: { file: 'w01-d2', head: 'Find what the text says', sub: 'Week 1, Tuesday. We are learning to find information that the text states directly.', how: '<p>Underline the key words in the question. Scan the text. Compare close options.</p><p><b>I can</b> find the words that match the question.<br><b>I can</b> check close options and name the line that proves my answer.</p>', read: 'Read aloud once. Model underlining the question’s key words, then scanning. Show the word-match trap on purpose: an option can echo the question and still be wrong.' },
  d3: { file: 'w01-d3', head: 'Facts from headings and captions', sub: 'Week 1, Wednesday. We are learning to use text features to find facts quickly.', how: '<p>Use the headings to choose where to look. Use the caption and diagram to find a fact.</p><p><b>I can</b> use headings to decide where to look.<br><b>I can</b> use a caption and a diagram to find a fact.</p>', read: 'Read the headings aloud first and ask where the answer to a question would be. Point to the diagram and read its caption before reading the text.' },
  d5: { file: 'w01-d5', head: 'Prove it with a line', sub: 'Week 1, Friday. We are learning to prove every answer with words from the text.', how: '<p>Read the recount. Answer 3 questions. Write the line that proves each answer. Then it is quiz time.</p><p><b>I can</b> write the line that proves my answer.<br><b>I can</b> show someone else where my evidence is.</p>', read: 'Ten-minute mini-lesson. After each answer, students write the proof sentence number on their page, then compare with a partner. Then start Quiz 1.' },
  d4: { file: 'w01-d4', head: 'Word parts', sub: 'Week 1, Thursday. We are learning to work out words by looking at their parts.', how: '<p>Split a word into prefix, root and suffix. Check your guess against the sentence.</p><p><b>I can</b> split a word into its parts.<br><b>I can</b> use the sentence to check my guess.</p>', read: 'Read aloud once. Pause at each word-part question: split the word on the board, then read the sentence to check the meaning.' }
};
const DAYS2 = {
  d1: { file: 'w02-d1', head: 'Says, I know, so', sub: 'Week 2, Monday. We are learning to make inferences by joining what the text says with what we know.', how: '<p>Find what the text <b>says</b>. Add what you <b>know</b>. Put them together to get <b>so</b>.</p><p><b>I can</b> find a clue in the text.<br><b>I can</b> add what I know to work out what the text does not say.</p>', read: 'Read aloud once. Model one inference in three columns on the board: Says, I know, So. Ask for the sentence number that holds the clue.' },
  d2: { file: 'w02-d2', head: 'Feelings from actions and speech', sub: 'Week 2, Tuesday. We are learning to work out how characters feel from what they do and say.', how: '<p>Look at what the character does and says. Ask: what would make someone act like this?</p><p><b>I can</b> use actions and words as clues.<br><b>I can</b> check that the text gives a clue for the feeling I choose.</p>', read: 'Read aloud once. Pause when a character acts or speaks and ask for the feeling, then ask for the line that shows it. Remind students that the text often never names the feeling.' },
  d3: { file: 'w02-d3', head: 'Who is “he”, “they”, “it”?', sub: 'Week 2, Wednesday. We are learning to track who or what a small word points to.', how: '<p>Circle the small word. Look back for the person or thing it points to. Read your choice in place of the small word to check.</p><p><b>I can</b> say who or what “he”, “they” and “it” mean.<br><b>I can</b> check my answer by swapping it into the sentence.</p>', read: 'Read aloud once. Show the swap check on the board: replace the word with your choice and read the sentence again. Point out that the nearest noun is not always the right one.' },
  d4: { file: 'w02-d4', head: 'Why did they do that?', sub: 'Week 2, Thursday. We are learning to work out reasons the text does not state.', how: '<p>Ask “why?”. Find what the character did. Find what the text tells you about the situation. Choose the reason that fits both.</p><p><b>I can</b> give a reason and show the clue.<br><b>I can</b> reject a reason the text does not support.</p>', read: 'Read aloud once. Stop at each “why” question and ask for two clues before any answer is chosen. Show that a reason can be sensible and still unsupported.' },
  d5: { file: 'w02-d5', head: 'Whose inference is better supported?', sub: 'Week 2, Friday. We are learning to compare two ideas and choose the one with better evidence.', how: '<p>Read two ideas. Find the proof for each. Choose the idea with more proof in the text. Then it is quiz time.</p><p><b>I can</b> find proof for an idea.<br><b>I can</b> explain why one idea is better supported than another.</p>', read: 'Ten-minute mini-lesson. Pairs find proof for each idea, then decide. Remind students that the better idea has more proof, not a louder voice. Then start Quiz 2.' },
};
const DAYS3 = {
  d1: { file: 'w03-d1', head: 'Context clues', sub: 'Week 3, Monday. We are learning to use clues in a sentence to work out a hard word.', how: '<p>Look around the word. Is there a <b>definition</b>, an <b>example</b>, a <b>contrast</b> or a <b>cause</b>? Use the clue, then check the meaning in the sentence.</p><p><b>I can</b> find the clue near a hard word.<br><b>I can</b> say what kind of clue it is.</p>', read: 'Read aloud once. Pause at each underlined word. Ask for the clue before the meaning, and name the clue type: definition, example, contrast or cause.' },
  d2: { file: 'w03-d2', head: 'Roots and affix chains', sub: 'Week 3, Tuesday. We are learning to take long words apart, one part at a time.', how: '<p>Find the root. Take off the end. Take off the start. Say what each part means. Put the parts back and check the sentence.</p><p><b>I can</b> split a word into prefix, root and suffix.<br><b>I can</b> use the parts and the sentence together.</p>', read: 'Read aloud once. Build each target word on the board from the root outward, one affix at a time, then read the word in its sentence to check.' },
  d3: { file: 'w03-d3', head: 'Idioms and expressions', sub: 'Week 3, Wednesday. We are learning what idioms mean and how to spot them.', how: '<p>An idiom does not mean what its words say. Ask: does this make sense word for word? If not, use the story to work out what it means.</p><p><b>I can</b> spot an idiom.<br><b>I can</b> explain what it means in plain words.</p>', read: 'Read aloud once. Stop at “halt between two opinions” and ask what the words say, then what Elijah means. Invite idioms from students’ own languages and families.' },
  d4: { file: 'w03-d4', head: 'Similes, metaphors and personification', sub: 'Week 3, Thursday. We are learning to name figurative language in a poem and say what it shows.', how: '<p>A <b>simile</b> says one thing is <i>like</i> another. A <b>metaphor</b> says it <i>is</i> another. <b>Personification</b> gives a thing human or animal actions. Then ask: what does it show, and what is the mood?</p><p><b>I can</b> name the technique.<br><b>I can</b> explain what it shows.</p>', read: 'Read the poem aloud twice, once for the story and once for the pictures. Then take the three figures of speech one at a time: name it, say what it shows, say what mood it adds.' },
  d5: { file: 'w03-d5', head: 'Poetry questions', sub: 'Week 3, Friday. We are learning how to answer questions about a poem.', how: '<p>Read the poem twice. Find the lines for the question. Say what the poet’s picture shows. Check every option against the lines. Then it is quiz time.</p><p><b>I can</b> find the lines that answer a question.<br><b>I can</b> explain what a poem’s picture shows.</p>', read: 'Ten-minute mini-lesson. Read the poem twice. Model one question: find the lines, say what the picture shows, then rule out each option. Then start Quiz 3.' },
};
const DAYS4 = {
  d1: { file: 'w04-d1', head: 'Cause and effect', sub: 'Week 4, Monday. We are learning to see how one event causes another, and to work out a missing step.', how: '<p>Circle the signal words: <b>because</b>, <b>so</b>, <b>since</b>, <b>as a result</b>. Find the cause and the effect. If a step is missing, ask what must have happened in between.</p><p><b>I can</b> find a cause and its effect.<br><b>I can</b> say what step is missing.</p>', read: 'Read aloud once. Circle each signal word on the board and draw an arrow from cause to effect. Then ask what had to happen between two events that the text does not connect.' },
  d2: { file: 'w04-d2', head: 'Reports: headings and topic sentences', sub: 'Week 4, Tuesday. We are learning how a report is organised, and how to classify its facts.', how: '<p>Read the headings first. Then read the topic sentence of each paragraph. Sort each fact under the heading it belongs to.</p><p><b>I can</b> use headings to find facts.<br><b>I can</b> say what a topic sentence tells me.</p>', read: 'Read the headings only, then ask what the report is about. Read once through. Then sort each fact into its heading, using the topic sentence as the guide.' },
  d3: { file: 'w04-d3', head: 'Procedural texts: put the steps in order', sub: 'Week 4, Wednesday. We are learning to follow a sequence of steps and to say what happens if a step is skipped.', how: '<p>Number the steps. Look for order words: <b>first</b>, <b>next</b>, <b>then</b>, <b>after that</b>, <b>finally</b>. Ask: what depends on this step?</p><p><b>I can</b> put steps in order.<br><b>I can</b> say what a skipped step would change.</p>', read: 'Read aloud once. Number each step on the board, then take one step out and ask what changes. Link the answer to the sentence that shows it.' },
  d4: { file: 'w04-d4', head: 'Diagrams, captions and bold words', sub: 'Week 4, Thursday. We are learning how visual features help a reader.', how: '<p>Read the caption. Look at the diagram. Then ask: what does it show that the sentences do not? Bold words are key words you may need to understand.</p><p><b>I can</b> say what a diagram shows.<br><b>I can</b> say why a word is in bold.</p>', read: 'Read the report once, then the caption, then study the diagram. Ask the class what the picture adds. Ask why some words are in bold, and what the writer wants the reader to do with them.' },
  d5: { file: 'w04-d5', head: 'Non-fiction questions', sub: 'Week 4, Friday. We are learning how to answer questions about explanations, reports and procedures.', how: '<p>Work out what kind of text it is. Use the features: headings, order words, signal words, bold words. Find the lines for the question. Then it is quiz time.</p><p><b>I can</b> name the kind of text.<br><b>I can</b> use its features to find an answer.</p>', read: 'Ten-minute mini-lesson. Read the explanation once, name the text type, then answer two questions together, using its signal words. Then start Quiz 4.' },
};
const DAYS5 = {
  d1: { file: 'w05-d1', head: 'Follow the clue chain', sub: 'Week 5, Monday. We are learning to link clues from different paragraphs to work out something the text does not say.', how: '<p>Find a clue near the start. Find another later on. Link them: <b>clue + clue = so</b>.</p><p><b>I can</b> find clues in different paragraphs.<br><b>I can</b> join them into one answer.</p>', read: 'Read aloud once. Draw a chain on the board with one link for each clue, and write the sentence number inside each link. The answer goes at the end of the chain.' },
  d2: { file: 'w05-d2', head: 'Sum it up in three sentences', sub: 'Week 5, Tuesday. We are learning to summarise by choosing the key details and showing how they connect.', how: '<p>Ask: what happened at the <b>start</b>, in the <b>middle</b> and at the <b>end</b>? Write one sentence for each. Leave out small details.</p><p><b>I can</b> choose the key details.<br><b>I can</b> sum up a story in three sentences.</p>', read: 'Read aloud once. Build a start, middle and end sentence together. Test each detail: would the story still make sense without it? Question 2 shows that a true detail is not a summary.' },
  d3: { file: 'w05-d3', head: 'How a character changes', sub: 'Week 5, Wednesday. We are learning to track how a character changes from the start of a story to the end.', how: '<p>Find what the character says and does at the <b>start</b>. Find it again at the <b>end</b>. What changed, and what made it change?</p><p><b>I can</b> compare a character at the start and the end.<br><b>I can</b> name what caused the change.</p>', read: 'Read aloud once. Make two columns, Start and End, and collect the king’s words in each. Then ask which event sits between the columns.' },
  d4: { file: 'w05-d4', head: 'Beware the one-fact trap', sub: 'Week 5, Thursday. We are learning to spot an answer that uses one true detail but does not answer the question.', how: '<p>A trap option can be <b>true</b> and still be <b>wrong</b>. Ask: does it answer the whole question? Does it fit all the clues?</p><p><b>I can</b> spot the one-fact trap.<br><b>I can</b> choose the answer that fits all the clues.</p>', read: 'Read aloud once. On question 4, ask why “He shook the snake off” is true but does not explain why the islanders changed their minds. Have students name the missing link.' },
  d5: { file: 'w05-d5', head: 'Put the clues together', sub: 'Week 5, Friday. We are learning to use everything we know about clues to answer questions about a story.', how: '<p>Read. Find <b>more than one</b> clue. Link them. Check for the one-fact trap. Then it is quiz time.</p><p><b>I can</b> use two or more clues.<br><b>I can</b> reject an answer that fits only one.</p>', read: 'Ten-minute mini-lesson. Answer questions 3 and 5 together, naming two clues for each. Then start Quiz 5.' },
};
const DAYS6 = {
  d1: { file: 'w06-d1', head: 'Cause chains', sub: 'Week 6, Monday. We are learning to link causes and effects into a chain across a whole explanation.', how: '<p>Ask: what happened, and what did it <b>lead to</b>? Join each link: <b>this</b> → <b>so this</b> → <b>so this</b>.</p><p><b>I can</b> find a cause and its effect.<br><b>I can</b> join several links into a chain.</p>', read: 'Read the three headings, then read aloud once. Draw the chain on the board, one link for each event, from the coat to the palace. Ask what would be missing if one link were taken out.' },
  d2: { file: 'w06-d2', head: 'What drove Joseph?', sub: 'Week 6, Tuesday. We are learning to infer what drives a person from what they do and say.', how: '<p>Collect what the person <b>does</b> and <b>says</b> in different places. Ask: what stays the same?</p><p><b>I can</b> find actions and words from more than one part.<br><b>I can</b> say what drove the person.</p>', read: 'Read aloud once. Make three columns: Potiphar’s house, prison, palace. Collect one thing Joseph did or said in each, then ask what is the same in all three.' },
  d3: { file: 'w06-d3', head: 'Pictures that change', sub: 'Week 6, Wednesday. We are learning to link a poem’s pictures across its stanzas.', how: '<p>Find a picture near the start. Find it again later. How has it <b>changed</b>, and what does the change show?</p><p><b>I can</b> link pictures in different stanzas.<br><b>I can</b> say what the change shows.</p>', read: 'Read the poem aloud twice. Underline the pictures of the wind and water in the storm stanzas, then in the calm stanzas, and set them side by side. Say that this is a poem about the event, not the words of Scripture.' },
  d4: { file: 'w06-d4', head: 'Defend it or challenge it', sub: 'Week 6, Thursday. We are learning to test an inference with evidence, and to listen to another view.', how: '<p>Say the idea. <b>Defend</b> it with a line. Then <b>challenge</b> it: is there a line against it, or another way to read it?</p><p><b>I can</b> defend an inference with evidence.<br><b>I can</b> change or keep my idea after hearing another.</p>', read: 'Read aloud once. In pairs, one student defends the answer and the other challenges it, each pointing to a sentence. Swap roles for the next question.' },
  d5: { file: 'w06-d5', head: 'Near clues and far clues', sub: 'Week 6, Friday. We are learning to choose whether a question needs one clue nearby or several clues from further apart.', how: '<p>Ask: is the clue <b>near</b>, or do I need to join clues that are <b>far apart</b>? Then check the idea against the lines. Then it is quiz time.</p><p><b>I can</b> tell which kind of question it is.<br><b>I can</b> prove my answer.</p>', read: 'Ten-minute mini-lesson. Do question 1 (one nearby clue) and question 3 (clues joined), and compare how you found each. Then start Quiz 6.' },
};
const DAYS = { 1: DAYS1, 2: DAYS2, 3: DAYS3, 4: DAYS4, 5: DAYS5, 6: DAYS6 };
let wk = 1, day = 'd1';
const img = (name, cls = 'pip') => `<img class="${cls}" src="${pics[name]}" alt="">`;
let texts, level = 'A', at = 0, step = 0, evidence = true, notes = false, size = 1.6;
const NAMES = { A: '● A Spark', B: '▲ B Torch', C: '■ C Beacon' };
const TRAPS = { 'word-match': 'Matches a word, not the meaning', 'one-fact': 'Only one small fact', opposite: 'The opposite', 'not-in-text': 'Not in the text', 'true-but-irrelevant': 'In the text, but not the answer' , 'wrong-tone': 'The wrong tone', 'too-extreme': 'Too extreme' };
const TYPES = { R: 'Retrieval', LI: 'Local inference', CI: 'Complex inference', 'I&I': 'Interpret and integrate' , 'C&E': 'Critique and evaluate' };
const STOP = /^(that|their|with|from|only|about|went|have|much|some|goliath)$/i;

const slides = () => [{ kind: 'title' }, { kind: 'how' },
  ...texts.flatMap(t => [{ kind: 'read', t }, ...t.questions.map((q, i) => ({ kind: 'q', t, q, n: i + 1 }))]), { kind: 'end' }];

// The passage, with numbered sentences and optional highlights for one question.
function passage(t, lv, q, shown = 0) {
  const ev = q && shown >= 4 && evidence ? q.evidence[lv] : null;
  const traps = q && shown >= 5 ? q.options.filter(o => !o.correct).flatMap(o => o.text.match(/\w+/g)).filter(w => w.length > 3 && !STOP.test(w)) : [];
  return t.levels[lv].map((p, i) => (t.headings?.[i] ? `<h3>${t.headings[i]}</h3>` : '') + (t.genre === 'poem' ? '<p class="poem">' : '<p>') + p.map(s => {
    let x = bold(s.text);
    const hit = ev?.spans.some(sp => sp.sentence === s.id);
    const marks = [...(hit ? ev.clues.map(w => [w, 'clue']) : []), ...traps.map(w => [w, 'trap'])];
    if (marks.length) x = x.replace(new RegExp(`\\b(${marks.map(m => m[0]).join('|')})\\b`, 'gi'),
      w => `<span class="${marks.find(m => m[0].toLowerCase() === w.toLowerCase())[1]}">${w}</span>`);
    return `<sup>${s.id.slice(1)}</sup>${hit ? `<mark>${x}</mark>` : x}`;
  }).join(t.genre === 'poem' ? '<br>' : ' ') + '</p>').join('') + (t.diagram ? `<figure>${t.diagram}<figcaption>${t.caption}</figcaption></figure>` : '');
}

function body(s) {
  if (s.kind === 'title') return `<div class="big titlecard"><div class="txt"><small>${DAYS[wk][day].sub.split('.')[0]}</small><h1>${DAYS[wk][day].head}</h1><p>${DAYS[wk][day].sub.split('. ').slice(1).join('. ')}</p></div>${storyArt(texts[0].id, 'cover')}<img class="fl" src="art/sprite-01.webp" alt="" style="--x:54%;--y:3%;--s:3.6rem"><img class="fl" src="art/sprite-02.webp" alt="" style="--x:58%;--y:60%;--s:2.4rem"><img class="fl" src="art/sprite-04.webp" alt="" style="--x:90%;--y:6%;--s:3rem"></div>`;
  if (s.kind === 'how') return `<div class="big"><h2>How today works</h2>${DAYS[wk][day].how}</div>`;
  if (s.kind === 'end') return `<div class="big">${img('pip-happy')}<h2>Well read!</h2><p>Which question made you think hardest? Show your partner the line that helped.</p><p><a href="#/week/${wk}">Back to Week ${wk}</a></p>${day === 'd5' ? `<p><a class="go" href="#/quiz/${wk}">Start Quiz ${wk}</a></p>` : ''}</div>`;
  const tabs = `<nav class="tabs">${Object.keys(NAMES).map(l => `<button data-level="${l}" aria-pressed="${l === level}">${img('level-' + l.toLowerCase(), 'level')}${NAMES[l]}</button>`).join('')}</nav>`;
  const text = `<article class="reading">${tabs}${s.kind === 'read' ? storyArt(s.t.id, 'storyart') : ''}<h2>${s.t.title}</h2><small>${s.t.scripture.join('; ')}</small>${passage(s.t, level, s.q, step)}</article>`;
  if (s.kind === 'read') return text;
  const q = s.q;
  const options = step < 1 ? '' : '<ul>' + q.options.map(o => `<li class="${step >= 3 ? (o.correct ? 'right' : 'wrong') : ''}">${o.key}. ${o.text}${step >= 3 && o.correct ? ' ✔' : ''}${step >= 5 && !o.correct ? `<em>${TRAPS[o.trap]}</em>` : ''}</li>`).join('') + '</ul>';
  return `<div class="split">${text}<aside class="question"><small>Question ${s.n} of ${s.t.questions.length}</small><h2>${q.stem}</h2>${options}${step === 2 ? `<p>${img('pip-think', 'pip small')}<b>Talk:</b> Which answer, and which sentence proves it?</p>` : ''}</aside></div>`;
}

function note(s) {
  if (s.kind === 'read') return DAYS[wk][day].read;
  if (s.kind !== 'q') return day === 'd1' && wk === 1 ? 'Baseline day: students answer on paper before you reveal anything.' : 'Pairs answer first; then reveal.';
  const right = s.q.options.find(o => o.correct);
  return `${TYPES[s.q.type]}. Answer: ${right.key}. ${right.text}. Proof (Level ${level}): sentence ${s.q.evidence[level].spans.map(x => x.sentence.slice(1)).join(', ')}.`;
}

function draw(root) {
  const all = slides(), s = all[at];
  root.innerHTML = `<div class="player" style="--size:${size}rem">${body(s)}${notes ? `<p class="note"><b>Teacher:</b> ${note(s)}</p>` : ''}
    <div class="controls"><button data-do="back">Back</button><span>Slide ${at + 1} of ${all.length}</span><button data-do="next">Next</button>
    <button data-do="e">Proof (E)</button><button data-do="n">Notes (N)</button><button data-do="small">A−</button><button data-do="large">A+</button><button data-do="f">Full screen (F)</button></div></div>`;
}

function act(key) {
  const all = slides(), last = all[at].kind === 'q' ? 5 : 0;
  if (key === 'next') { if (step < last) step++; else if (at < all.length - 1) { at++; step = 0; } }
  else if (key === 'back') { if (step > 0) step--; else if (at > 0) { at--; step = 0; } }
  else if (key === 'e') evidence = !evidence;
  else if (key === 'n') notes = !notes;
  else if (key === 'small') size = Math.max(1, size - .2);
  else if (key === 'large') size = Math.min(2.4, size + .2);
  else if (key === 'f') document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen?.();
  else if ('ABC'.includes(key)) level = key;
}

export async function lesson(root, d = 'd1', w = 1) {
  wk = DAYS[w] ? w : 1;
  day = DAYS[wk][d] ? d : 'd1';
  texts = await loadTexts(DAYS[wk][day].file);
  at = step = 0;
  draw(root);
  const press = k => { if (k) { act(k); draw(root); } };
  const keys = e => {
    if (e.ctrlKey || e.metaKey || (e.target.closest?.('button,a') && [' ', 'Enter'].includes(e.key))) return;
    const k = { ArrowRight: 'next', ' ': 'next', ArrowLeft: 'back', 1: 'A', 2: 'B', 3: 'C' }[e.key] || (['e', 'n', 'f'].includes(e.key.toLowerCase()) && e.key.toLowerCase());
    if (k) { e.preventDefault(); press(k); }
  };
  const click = e => { const b = e.target.closest('button'); if (b && root.contains(b)) press(b.dataset.level || b.dataset.do); };
  addEventListener('keydown', keys); root.addEventListener('click', click);
  return () => { removeEventListener('keydown', keys); root.removeEventListener('click', click); };
}

export async function printPack(root, w = 1) {
  wk = DAYS[w] ? w : 1;
  texts = (await Promise.all(Object.values(DAYS[wk]).map(d => loadTexts(d.file)))).flat();
  root.innerHTML = `<div class="paper"><p class="noprint"><a href="#/week/${wk}">Back</a> Print: ${['A', 'B', 'C'].map(l => `<button data-print="${l}">Level ${NAMES[l]}</button>`).join(' ')} <button data-print="key">Answer and evidence sheet</button> <button data-print="proof">Proof-line page</button></p>` +
    ['A', 'B', 'C'].map(l => `<div class="set" data-set="${l}">` + texts.map(t => `<section><h4>${img('level-' + l.toLowerCase(), 'level')}${NAMES[l]} · Week ${wk}</h4><img class="lineart" src="${lineArt[sceneKey(t.id)]}" alt="" width="800" height="1200"><h2>${t.title}</h2><small>${t.scripture.join('; ')}</small>${passage(t, l)}</section>
      <section><h4>${NAMES[l]} · Name: ____________</h4><h2>Questions: ${t.title}</h2>${t.questions.map((q, i) => `<div><p><b>${i + 1}. ${q.stem}</b><br>${q.options.map(o => `○ ${o.key}. ${o.text}`).join('<br>')}</p><p>Proof sentence: ______</p></div>`).join('')}</section>`).join('') + '</div>').join('') + answerSheets() + '</div>';
  const click = e => {
    const b = e.target.closest('[data-print]');
    if (!b) return;
    root.querySelectorAll('.set').forEach(s => s.classList.toggle('skip', s.dataset.set !== b.dataset.print));
    print();
  };
  root.addEventListener('click', click);
  return () => root.removeEventListener('click', click);
}


// Teacher answer-and-evidence sheet, and a blank proof-line page for students. Both come from the same JSON as the slides.
function answerSheets() {
  const sent = (t, q, lv) => q.evidence[lv].spans.map(sp => t.levels[lv].flat().find(s => s.id === sp.sentence)).filter(Boolean);
  const key = texts.map(t => `<h3>${t.title}</h3><table><tr><th>#</th><th>Answer</th><th>Type</th><th>Proof (sentence numbers A / B / C) and Level B wording</th><th>Traps</th></tr>${t.questions.map((q, i) => {
    const r = q.options.find(o => o.correct);
    return `<tr><td>${i + 1}</td><td><b>${r.key}. ${r.text}</b></td><td>${TYPES[q.type]}</td><td>${['A', 'B', 'C'].map(lv => sent(t, q, lv).map(s => s.id.slice(1)).join('+')).join(' / ')}<br><small>${sent(t, q, 'B').map(s => bold(s.text)).join(' ')}</small></td><td><small>${q.options.filter(o => !o.correct).map(o => `${o.key}: ${TRAPS[o.trap]}`).join('; ')}</small></td></tr>`;
  }).join('')}</table>`).join('');
  const rows = Array.from({ length: 10 }, (_, i) => `<tr><td>${i + 1}</td><td></td><td></td><td></td></tr>`).join('');
  return `<div class="set" data-set="key"><section><h2>Answers and evidence: Week ${wk} readings</h2><p>Teacher copy. Do not hand out.</p>${key}</section></div>
  <div class="set" data-set="proof"><section><h2>My proof lines</h2><p>Name: ____________ Date: ________</p><p>For each answer, write the sentence number and the words that prove it.</p><table class="proofgrid"><tr><th>Question</th><th>My answer</th><th>Sentence number</th><th>Words that prove it</th></tr>${rows}</table></section></div>`;
}
