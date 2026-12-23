// Lesson plans and teacher guides. Text, questions, answers and proof sentences are read from the same JSON the slides use.
// Laid out for showing to ERO (Education Review Office). The layout is not approved or endorsed by ERO.
import { loadTexts } from './content.js';
const esc = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const TYPES = { R: 'Retrieval', LI: 'Local inference', CI: 'Complex inference', 'I&I': 'Interpret and integrate' };
const TRAP = { 'word-match': 'matches a word, not the meaning', 'one-fact': 'only one small fact', opposite: 'the opposite', 'not-in-text': 'not in the text', 'true-but-irrelevant': 'in the text, but not the answer' };
const ROUTINE = (w, m, g, i) => `0–5 Word work: ${w}. 5–15 Model: ${m}. 15–30 Guided practice: ${g}. 30–40 Independent: ${i}. 40–45 Evidence review: each answer with its highlight and the trap in the wrong options.`;
const COMMON = { // shared lines, with the day's own support and extension added below
  ell: 'English language learners: read the passage aloud once, let pairs talk in any language before answering, then answer in English.',
  levels: 'Level A, B or C text as set on the class list. Every level tests the same facts and question types.',
};

const DAYS1 = {
  d1: { title: 'Show what you can do', file: 'w01-d1', link: 'TD1 (reads year-level texts with abstract, implied and competing information). Observation only: CS5.3.',
    li: 'We are showing what we can already do as readers.', sc: ['I can read a text carefully.', 'I can answer questions.', 'I can show where I found my answer.'],
    prior: 'None assumed. This is the baseline for the week.', vocab: 'None taught today, so the baseline is honest.',
    seq: '0–5 Introduce the day and the three success criteria. 5–12 Read the story (aloud once, then silent). 12–20 Answer on paper. 20–27 Read the report. 27–35 Answer on paper. 35–45 Check answers and proof on the slides.',
    glance: 'Skill: finding and using proof. PAT type: a mix of retrieval and local inference. Why it matters: PAT Pānui questions can all be answered from the text, so students who find their proof do better.',
    script: ['Say: “Today I am not teaching. I want to see what you can already do.” Hand out the Level A, B or C pages.', 'Read the story aloud once. Do not explain any word or sentence.', 'Say: “Answer on your page. If you can, write the sentence number that shows your answer.”', 'Only after all answers are written, reveal the slides one step at a time: question, options, answer, proof.'],
    errors: [['Choosing the option because a word from it is in the text', 'Say: “Find the sentence. Does it answer this question?”'], ['Guessing from what they already know about David and Goliath', 'Say: “Does the text say that, or do you know it from somewhere else?”']],
    talk: ['What do you already know about David and Goliath? Which parts came from the text, and which from elsewhere?', 'Where else have you heard a story about someone small facing something big?'],
    quick: ['Which sentence number shows your answer to question 1?', 'Did you find your answer in the text, or somewhere else?'],
    tick: 'TD1 by quiz over time. Look for: students who return to the text instead of guessing. Nothing is ticked from Monday alone.',
    afl: 'Watch who rereads, who points to proof, and who picks answers by matching words.', evidence: 'Marked question sheets: score out of 10 and by question type.',
    support: 'Read the text aloud again to a small group. Cover all but the paragraph with the proof.', extension: 'Write a proof line for every answer, and say which options were traps.',
    whanau: 'Invite students to share stories of courage from their own families and cultures.',
    scripture: 'Passages: 1 Samuel 17 (the giant and the armour). Textual variant to mention: some ancient manuscripts give Goliath’s height as about four cubits and a span rather than six. [Please verify against a critical edition.]' },
  d2: { title: 'Find what the text says', file: 'w01-d2', link: 'TD1. Observation: CS5.3 (gives an answer and names the sentence that supports it).',
    li: 'We are learning to find information that the text states directly.', sc: ['I can underline the key words in a question.', 'I can scan the text for them.', 'I can check close options and name the line that proves my answer.'],
    prior: 'Monday: sentence numbers and “find the proof”.', vocab: 'ark; trumpets made from ram’s horns; spared.',
    seq: ROUTINE('ark, ram’s horn, spared', 'Question 1 with a think-aloud on the word-match trap', 'pairs answer questions 2–4, revealed step by step', 'questions 5–6 on paper, which need one step of inference'),
    glance: 'Skill: finding information the text states (retrieval). PAT type: Retrieval, with a first step into local inference. Why it matters: retrieval is the base the other question types stand on.',
    script: ['Put question 1 on the screen. Say: “I underline the words that tell me what to look for: Jericho and when the story begins.”', '*Point to sentence 1.* “Now I scan. The first sentences talk about gates shut fast and nobody going in or out.”', 'Say: “Option B uses the word wall, which is in the story. But the wall has not fallen yet. A word in the text does not make an option true.”', 'Say: “I name my proof: sentence 1 and 2. That is how I know.”'],
    errors: [['Picking an option because it echoes a word from the question', 'Say: “Find the sentence. Does it answer this question, or only share a word?”'], ['Stopping at the first match without checking the other options', 'Say: “Read all four. Which one does the sentence prove?”'], ['Giving a feeling the text does not state (“they were scared”)', 'Say: “Point to the words that say that. If you cannot, it is a guess.”']],
    talk: ['Marching in silence for six days: what do you think that was like? Which parts are in the text and which are your ideas?', 'Someone in your family waited a long time for something. What helped?'],
    quick: ['Which words in the question tell you where to look?', 'Which sentence number is your proof?'],
    tick: 'TD1 by quiz. CS5.3 by observation: tick when a student gives an answer and names the sentence without prompting, on two different days.',
    afl: 'Listen for students saying the question’s key words. Look for fingers on a sentence number before answering.', evidence: 'Pair answers, then the independent paper answers for questions 5–6 and their proof lines.',
    support: 'Use the Level A text. Give a sentence-number strip so they can point to proof.', extension: 'Write a close wrong option for a question, then say how a reader could be fooled by it.',
    whanau: 'Invite students to share how waiting or marching together is described in their own languages or traditions.',
    scripture: 'Passage: Joshua 6:1–20. The text keeps to what the passage says; check anything about Rahab’s household against 6:17 and 6:22–25.' },
  d3: { title: 'Facts from headings and captions', file: 'w01-d3', link: 'TF5.1 (identifies how a text’s structure helps it communicate), TF5.3 (how language and visual features affect the audience). Observation only, as the quiz does not tag these.',
    li: 'We are learning to use text features to find facts quickly.', sc: ['I can use headings to decide where to look.', 'I can use a caption and a diagram to find a fact.'],
    prior: 'Tuesday: scanning for key words. Today the headings do the scanning for us.', vocab: 'siege; caption; spiral.',
    seq: ROUTINE('siege, caption, spiral', 'read the headings and diagram first, then question 1', 'pairs answer questions 2–4, saying which heading they used', 'question 5 on paper, then write which feature helped most'),
    glance: 'Skill: using headings, captions and diagrams. PAT type: Retrieval, plus one local inference about why the writer chose a heading. Why it matters: PAT texts include explanations with features students can use to work faster.',
    script: ['Before reading, say: “I read the headings only. There are three. I can already tell how the text is organised.”', '*Point to the diagram.* “The caption tells me this is the seven days drawn as a spiral. I read the caption before the text.”', 'For a question, say: “Which heading would hold this answer? I go there first.”', 'Say: “The diagram is a teaching picture. It is not a map of the real city.”'],
    errors: [['Reading the whole text from the top for every question', 'Say: “Which heading holds this? Start there.”'], ['Treating the diagram as a map of Jericho', 'Say: “Read the caption. What does it say the picture shows?”'], ['Ignoring the caption', 'Say: “Captions often hold a fact. Check it before the text.”']],
    talk: ['Why do you think the writer used these headings and not others?', 'What does the spiral show that sentences alone do not?'],
    quick: ['Which heading would you look under to find what happened on day seven?', 'What does the caption tell you that the diagram alone does not?'],
    tick: 'TF5.1 and TF5.3 by observation. Tick when a student names the heading or feature they used and why it helped, in their own words.',
    afl: 'Listen for “I looked under…”. Notice who reads the caption first.', evidence: 'Pair answers with the heading named, and the paper answer to question 5.',
    support: 'Highlight the three headings in the text before reading. Pair with a student who names the heading each time.', extension: 'Write a new heading for the middle section and say what it tells a reader.',
    whanau: 'Invite students to describe diagrams or maps from their own cultures that show a journey or a sequence.',
    scripture: 'Passage: Joshua 6:3–5, 12–16, 20. The explanation text comments on the story; the diagram is a teaching picture, and its spiral shape is not in the Bible.' },
  d4: { title: 'Word parts', file: 'w01-d4', link: 'V5.1 (infers word meanings from context and morphemes, including words with several affixes). Observation: V5.1.',
    li: 'We are learning to work out words by looking at their parts.', sc: ['I can split a word into its parts.', 'I can use the sentence to check my guess.'],
    prior: 'Tuesday and Wednesday: finding proof in the text. Today the proof is in the sentence around the word.', vocab: 'rescued (rescue + -ed); unused (un- + use + -ed); unafraid (un- + afraid); fearlessly (fear + -less + -ly).',
    seq: ROUTINE('unafraid, fearlessly, with the morpheme splitter', 'question 3 (“rescued”)', 'pairs answer questions 4–5', 'questions 1–2 on paper, then split three new words from the board'),
    glance: 'Skill: working out word meanings from parts and context. PAT type: Local inference on word meaning. Why it matters: PAT Pānui includes word-meaning questions in context, and many hard words are built from known parts.',
    script: ['Write unafraid on the board. Say: “I split it: un, meaning not, and afraid. Not afraid.”', 'Write fearlessly. Say: “Fear, then less, meaning without, then ly. Without fear, in that way.”', 'Put question 3 on screen. Say: “I split the word. Then I read the sentence to check. Does my meaning fit here?”', 'Say: “If the parts and the sentence agree, I trust it. If not, I look again.”'],
    errors: [['Using the parts and ignoring the sentence', 'Say: “Does your meaning fit the sentence? Read it with your meaning in the gap.”'], ['Thinking un- always means not (as in “under”)', 'Say: “Cover the prefix. Is there still a word left?”'], ['Guessing from the picture in their head', 'Say: “Point to the clue in the sentence.”']],
    talk: ['Which word families do you know in other languages that work like this?', 'Saul said David was “not able”. Why might Saul think that? What might David think?'],
    quick: ['Split unused into its parts. What does each part mean?', 'Which words in the sentence check your guess?'],
    tick: 'V5.1 by observation. Tick when a student splits a word, gives a meaning and checks it against the sentence, without prompting, on two days.',
    afl: 'Listen for “I split it…” and “the sentence says…”. Watch for students who guess from the parts alone.', evidence: 'Paper answers to questions 1–2, plus the three words they split.',
    support: 'Give a card with common prefixes and suffixes. Work on one word at a time.', extension: 'Find a word from the story with two suffixes and explain how each changes it.',
    whanau: 'Invite students to share how their languages build words from parts, for example te reo Māori, Samoan or Tongan.',
    scripture: 'Passage: 1 Samuel 17:32–40. David’s speech is paraphrased closely. Words like “trembled” and “unafraid” are inferences, not stated in the verses.' },
  d5: { title: 'Prove it with a line', file: 'w01-d5', link: 'TD1, CS5.3 (draws supported conclusions). Evidence: Quiz 1, tagged CS5.3.',
    li: 'We are learning to prove every answer with words from the text.', sc: ['I can write the line that proves my answer.', 'I can show someone else where my evidence is.'],
    prior: 'Tuesday to Thursday: finding stated facts, using features and working out words.', vocab: 'scorn; smooth; belongs.',
    seq: 'Friday exception. 0–5 Settle and join. 5–10 Mini-lesson: read the recount, answer 3 questions and write the proof line for each. 10–40 Quiz 1 (20 questions, QR join). 40–45 Wrap-up. The evidence review is the first 10 minutes of next Monday, built from the three most-missed questions.',
    glance: 'Skill: proving answers with a line from the text. PAT type: Retrieval and local inference. Why it matters: the weekly quiz mirrors the shape of the test, and proof is the habit that carries across every question type.',
    script: ['Read the recount aloud once. Say: “I answer, then I write the sentence number that proves it.”', 'After each question, say: “Show your partner your proof line. Do you agree?”', 'Reveal the highlight. Say: “Did your line match? If not, which was better?”', 'Hand over to the quiz: “Today there are four short passages you have never seen. Use your proof habit.”'],
    errors: [['Writing a whole paragraph as proof', 'Say: “Find the one sentence that answers it.”'], ['Writing only a sentence number with no words', 'Say: “Now say in your own words why that sentence proves it.”'], ['Treating “The battle belongs to the Lord” as only a fact', 'Say: “What does David mean by it? Which words around it help?”']],
    talk: ['What do you think David meant by “The battle belongs to the Lord”? Who else might read it differently, and why?', 'What gives people courage in your family or community?'],
    quick: ['Which sentence proves your answer?', 'Could someone who disagrees find the same line?'],
    tick: 'CS5.3 by quiz and observation. Tick-off waits for two weeks of quiz evidence. Tick by observation when a student writes a proof line and explains it.',
    afl: 'Listen for partners checking each other’s lines. Note who still picks by word-matching.', evidence: 'Proof lines on the mini-lesson sheet, plus Quiz 1 results saved to the class folder.',
    support: 'Give a sentence-number strip. Let them point to the proof before writing.', extension: 'Write a proof line, then write a trap option a reader could be fooled by.',
    whanau: 'Invite students to share how courage or trust is spoken about at home or in church.',
    scripture: 'Passage: 1 Samuel 17:40–51. The cutting off of Goliath’s head (17:51) is left out at all levels, with restraint for Levels A and B. The Philistines fleeing is kept.' },
};

const DAYS2 = {
  d1: { title: 'Says, I know, so', file: 'w02-d1', link: 'CS5.1 (strengthens inferences using explicit and implicit evidence plus prior knowledge). Quiz: local inference questions tagged CS5.1.',
    li: 'We are learning to make inferences by joining what the text says with what we know.', sc: ['I can find the words in the text that give a clue.', 'I can say what I already know.', 'I can explain my inference using both.'],
    prior: 'Week 1: finding proof and naming the sentence.', vocab: 'camped; boast; lapped.',
    seq: ROUTINE('camped, boast, lapped', 'question 1 using a Says / I know / So chart', 'pairs answer questions 2–3', 'questions 4–5 on paper, each written as Says, I know, So'),
    glance: 'Skill: inference supported by evidence. PAT type: Local inference. Why it matters: local inference is the largest question type on PAT Pānui, so Week 2 gives it the most practice.',
    script: ['Draw three columns on the board: Says, I know, So.', 'Put question 1 on the screen. Say: “Why did the Lord say Gideon had too many men? I look for the sentence with the word boast.”', 'In Says write: the Lord said Israel might boast. In I know write: to boast is to brag, and you can only brag if you did it yourself.', 'In So write: if the army is small, Israel cannot say they won alone. Say: “That is my inference. It has a clue and something I know.”', 'Say: “If I only have one column, I have a guess, not an inference.”'],
    errors: [['Using only what they already know, with no clue from the text', 'Say: “Which sentence gave you that idea?”'], ['Repeating the text and calling it an inference', 'Say: “Is the text saying that, or are you working it out?”'], ['Choosing an option that is true somewhere in the Bible but not in this passage', 'Say: “Does this passage say or hint at that?”']],
    talk: ['Why do you think the Lord wanted a small army? Which part is in the text, and which part is your own idea?', 'Have you ever done something with fewer helpers than you wanted? What happened?'],
    quick: ['Which words in the text are your clue?', 'What do you know that helps?'],
    tick: 'CS5.1 by quiz and observation. Tick by observation when a student gives Says, I know, So for one inference, on two different days.',
    afl: 'Look for students who write both a clue and a piece of knowledge. Notice who leaves a column blank.', evidence: 'Says / I know / So sheets for questions 4–5, and pair talk in guided practice.',
    support: 'Give the Says column already filled in. They add I know and So.', extension: 'Write an inference that is true in the story but not supported by this passage, and explain why it is a trap.',
    whanau: 'Invite students to share a story from their own family or culture where a small group did something big.',
    scripture: 'Passage: Judges 7:1–8. The numbers 22,000 and 10,000 come from 7:3, and the three hundred from 7:6. The trumpets the three hundred keep (7:8) matter again on Tuesday.' },
  d2: { title: 'Feelings from actions and speech', file: 'w02-d2', link: 'CS5.1, CS5.3 (draws supported conclusions from key and implied details). Quiz: local and complex inference questions.',
    li: 'We are learning to work out how characters feel from what they do and say.', sc: ['I can use actions and words as clues.', 'I can check that the text gives a clue for the feeling I choose.'],
    prior: 'Monday: Says, I know, So.', vocab: 'worshipped; companies; panic.',
    seq: ROUTINE('worshipped, companies, panic', 'question 2, about Gideon’s feeling', 'pairs answer questions 3–4', 'question 5 on paper, then write one more clue for a feeling'),
    glance: 'Skill: inferring feelings from behaviour. PAT type: Local inference, with one complex inference. Why it matters: PAT often asks how a character feels when the text never says.',
    script: ['Put question 2 on screen. Say: “The text never says how Gideon feels. What does he do?”', 'Say: “He knelt and worshipped before he gave any orders. Someone who does that first is thankful and trusts God.”', 'Say: “Now the Midianites. They ran, shouting, from noise and fire. Who runs and shouts? Someone frightened and confused.”', 'Say: “I name a feeling, then I point to the action that shows it.”'],
    errors: [['Naming a feeling with no clue (“he was happy”)', 'Say: “Which action or word shows that?”'], ['Giving their own feeling instead of the character’s', 'Say: “How would you feel is one question. How does he feel is another.”'], ['Saying every character feels the same', 'Say: “Gideon and the Midianites do very different things. Do they feel the same?”']],
    talk: ['How would you feel waking up to noise and fire on every side? Is that what the text says the Midianites felt?', 'When have you acted calmly while someone else was frightened?'],
    quick: ['Which action shows the feeling?', 'Can you find a second clue?'],
    tick: 'CS5.1 and CS5.3 by quiz and observation. Tick by observation when a student names a feeling and gives an action or line as proof, unprompted, on two days.',
    afl: 'Listen for “because he…”. Notice who names a feeling without a clue.', evidence: 'Written feeling plus clue for question 5, and pair answers for questions 3–4.',
    support: 'Give a feelings word bank. Ask which clue before which word.', extension: 'Find a character whose actions could show two different feelings and explain how a reader decides.',
    whanau: 'Invite students to share feelings words from their home languages and what actions they go with.',
    scripture: 'Passage: Judges 7:15–22. The verses name no feelings. The Midianites’ flight is in 7:21 and the swords turning on each other in 7:22. The pursuit that follows is left out.' },
  d3: { title: 'Who is “he”, “they”, “it”?', file: 'w02-d3', link: 'TD1 (reads year-level texts with implied and competing information). Quiz: reference questions tagged TD1.',
    li: 'We are learning to track who or what a small word points to.', sc: ['I can say who or what “he”, “they” and “it” mean.', 'I can check my answer by swapping it into the sentence.'],
    prior: 'Tuesday: using clues the text gives. Today the clue is a small word.', vocab: 'governors; presidents; den.',
    seq: ROUTINE('governors, presidents, den', 'question 1, “the law of his God”', 'pairs answer questions 2–3', 'questions 4–5 on paper, and circle every small word in one paragraph and draw an arrow back'),
    glance: 'Skill: tracking reference words. PAT type: Local inference and retrieval. Why it matters: PAT texts often use “he”, “they” and “it” where two or more people or things are possible.',
    script: ['Put question 1 on screen. Say: “I circle his. I look back for who it points to.”', 'Say: “The nearest person is the king. But the sentence is about Daniel and his God. So his means Daniel’s.”', 'Say: “I check by swapping: the law of Daniel’s God. That makes sense.”', 'For “the king signed it”, swap in “the new law about prayer” and read the sentence again.'],
    errors: [['Choosing the nearest noun', 'Say: “Swap it in. Does it fit the whole sentence?”'], ['Skipping the small word', 'Say: “Circle it first. What did the writer not want to repeat?”'], ['Mixing up “they” (officials) and “they” (Daniel’s friends)', 'Say: “Who is doing the action in this sentence?”']],
    talk: ['Why do writers use small words instead of repeating names?', 'Can you find a sentence in the text where “they” could mean two groups? What helps you choose?'],
    quick: ['Who or what does the circled word point to?', 'Does your answer still make sense when you swap it in?'],
    tick: 'TD1 by quiz and observation. Tick by observation when a student identifies a pointing word and checks it by swapping.',
    afl: 'Watch for circles and arrows on the page. Listen for “I swapped it in”.', evidence: 'The marked paragraph from independent work, plus answers to questions 4–5.',
    support: 'Underline the noun for them and ask which small word points to it.', extension: 'Write two sentences where “they” could mean two groups, then rewrite one so it cannot.',
    whanau: 'Invite students to share how their home languages show who “he” or “they” points to.',
    scripture: 'Passage: Daniel 6:1–10. The motives of the officials are not stated beyond seeking a charge (6:4). “Darius liked the sound of it” is an inference marked in the ledger.' },
  d4: { title: 'Why did they do that?', file: 'w02-d4', link: 'CS5.3 (draws supported conclusions from key and implied details). Quiz: complex inference questions tagged CS5.3.',
    li: 'We are learning to work out reasons the text does not state.', sc: ['I can give a reason and show the clue.', 'I can reject a reason the text does not support.'],
    prior: 'Monday: Says, I know, So. Tuesday: feelings from actions.', vocab: 'sealed; innocent; sorrow.',
    seq: ROUTINE('sealed, innocent, sorrow', 'question 3, why the king did not eat or sleep', 'pairs answer questions 1–2 and 4', 'question 5 on paper, then write a reason that is sensible but not supported'),
    glance: 'Skill: inferring a reason. PAT type: Local inference. Why it matters: “Why did…?” questions are common, and the reason is often not stated.',
    script: ['Put question 3 on screen. Say: “The text says the king would not eat and could not sleep. It does not say why.”', 'Say: “Two clues: he tried all day to save Daniel, and he was upset. A reason that fits both is that he was worried about Daniel.”', 'Show a wrong option: “He was busy with guests.” Say: “Sensible in some stories, but nothing here supports it.”', 'Say: “The right reason fits the clues. The wrong ones fit only my imagination.”'],
    errors: [['Choosing a sensible reason the text does not support', 'Say: “Find two clues. Does your reason fit both?”'], ['Giving the first reason that comes to mind', 'Say: “Find another possible reason. Which has more proof?”'], ['Confusing why the king acted with why the officials acted', 'Say: “Whose action is the question about?”']],
    talk: ['The king could not change the law. How does the writer show he did not want to? What would you have done?', 'Which clue in the text best shows how much the king cared?'],
    quick: ['What are two clues for your reason?', 'Why is the other reason not as well supported?'],
    tick: 'CS5.3 by quiz and observation. Tick by observation when a student gives a reason with two clues, on two different days.',
    afl: 'Listen for “two clues”. Notice who stops at one.', evidence: 'The written reason with clues for question 5, and the unsupported reason they wrote.',
    support: 'Offer two reasons and ask which has more clues.', extension: 'Write a short passage of your own where the reason for an action is never stated, and a question about it.',
    whanau: 'Invite students to share a time someone’s reason surprised them.',
    scripture: 'Passage: Daniel 6:11–23. The king’s fast and sleeplessness are in 6:18. The fate of the officials (6:24) is not covered today.' },
  d5: { title: 'Whose inference is better supported?', file: 'w02-d5', link: 'CS6.1 (refines inferences by comparing them with others’ interpretations), IC5.2 (shares interpretations while acknowledging other views). Evidence: Quiz 2, tagged CS5.1, CS5.3, CS6.1.',
    li: 'We are learning to compare two ideas and choose the one with better evidence.', sc: ['I can find proof for an idea.', 'I can explain why one idea is better supported than another.'],
    prior: 'Monday to Thursday: inferences with clues.', vocab: 'respect; accuse; reign.',
    seq: 'Friday exception. 0–5 Settle and join. 5–10 Mini-lesson: read the recount, then compare Priya’s idea and Sam’s idea. 10–40 Quiz 2 (20 questions, QR join). 40–45 Wrap-up. The evidence review is the first 10 minutes of next Monday, built from the three most-missed questions.',
    glance: 'Skill: comparing inferences by their evidence. PAT type: Interpret and integrate, with local inference. Why it matters: PAT asks which statement the text best supports, and several options can sound true.',
    script: ['Read the recount aloud once. Put question 4 on screen: Priya says the king was cruel, Sam says he cared.', 'Say: “I find proof for Priya. The king gave an order about the accusers. That is real, but it does not show he was cruel to Daniel.”', 'Say: “Now proof for Sam. He hurried at first light, called in a sad voice and was overjoyed. That is three clues.”', 'Say: “Sam has more proof, so his idea is better supported. Priya may still read it another way, but she needs evidence.”'],
    errors: [['Choosing the idea they like', 'Say: “Count the clues for each idea.”'], ['Counting a true fact that is not about the question', 'Say: “It is in the text. Does it help answer this?”'], ['Saying the other person is wrong and stopping', 'Say: “What would Priya need to see in the text to change her mind?”']],
    talk: ['Can two people read the same sentence in different ways? What makes one reading stronger?', 'The king wrote that all peoples should respect Daniel’s God. How might different readers see that?'],
    quick: ['What proof does each idea have?', 'Which idea has more, and why?'],
    tick: 'CS6.1 and IC5.2 by observation, and by the I&I questions on Quiz 2. Tick by observation when a student compares two ideas with proof and acknowledges the other view.',
    afl: 'Listen for “her idea has…” and “my idea has…”. Note who counts clues.', evidence: 'The mini-lesson comparison and Quiz 2 results saved to the class folder.',
    support: 'Use a two-column chart for proof. Fill in one column together.', extension: 'Write a third idea about the king and rank all three by proof.',
    whanau: 'Invite students to share how families weigh different views when they decide something together.',
    scripture: 'Passage: Daniel 6:19–28. The families of the accusers and what the lions did to them (6:24) are left out at all levels. Only the order to put the accusers in the den is kept.' },
};
export const DAYS = { 1: DAYS1, 2: DAYS2 };

const sentences = (t, l) => t.levels[l].flat();
function proof(t, q, l) {
  const all = sentences(t, l);
  return q.evidence[l].spans.map(sp => all.find(s => s.id === sp.sentence)).filter(Boolean);
}
const headingOf = (t, q) => {
  if (!t.headings) return '';
  const i = t.levels.B.findIndex(p => p.some(s => q.evidence.B.spans.some(sp => sp.sentence === s.id)));
  return i >= 0 && t.headings[i] ? ` Look under the heading “${esc(t.headings[i])}”.` : '';
};

export async function planPage(root, d = 'd1', w = 1) {
  const wd = DAYS[w] || DAYS[1], day = wd[d] ? d : 'd1', p = wd[day], texts = await loadTexts(p.file);
  const nav = Object.entries(wd).map(([k, v], i) => k === day ? `<b>${'MTWTF'[i]}</b>` : `<a href="#/plan/${w}/${k}">${'MTWTF'[i]}</a>`).join(' · ');
  const keyQs = texts.map(t => `<h3>${esc(t.title)}</h3><ol>${t.questions.map(q => {
    const r = q.options.find(o => o.correct);
    return `<li>${esc(q.stem)}<br><b>Answer: ${r.key}. ${esc(r.text)}</b> (${TYPES[q.type]}). Proof, Levels A / B / C: sentence ${['A', 'B', 'C'].map(l => q.evidence[l].spans.map(s => s.sentence.slice(1)).join(', ')).join(' / ')}.${headingOf(t, q)}</li>`;
  }).join('')}</ol>`).join('');
  const rows = [['Curriculum link', 'English Phase 2, Years 5 and 6. ' + p.link], ['Learning intention', p.li], ['Success criteria', p.sc.join(' ')], ['Prior learning', p.prior],
    ['Texts', texts.map(t => `${esc(t.title)} (${t.genre}; ${t.questions.length} questions; Levels A, B, C)`).join('; ')], ['Vocabulary', p.vocab], ['Sequence', esc(p.seq)],
    ['Key questions', 'See the answers and proof lines in the teacher guide. ' + texts.reduce((n, t) => n + t.questions.length, 0) + ' questions today.'],
    ['Differentiation', `${COMMON.levels} ${COMMON.ell} Support: ${p.support} Early finishers and extension: ${p.extension}`],
    ['Assessment for learning', p.afl], ['Evidence of progress', p.evidence], ['Whānau and culture', p.whanau], ['Reflection', '<br><br><br>']];
  root.innerHTML = `<div class="paper"><p class="noprint"><a href="#/week/${w}">Back to Week ${w}</a> · Lesson ${nav} · Use your browser’s Print command.</p>
  <section><h2>Lesson plan: Week ${w}, ${['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'][+day[1] - 1]}. ${esc(p.title)}</h2><p>Date: ______ Class: ______</p>
  <table>${rows.map(r => `<tr><th>${r[0]}</th><td>${r[0] === 'Sequence' || r[0] === 'Reflection' ? r[1] : esc(r[1]).replace(/&lt;br&gt;/g, '<br>')}</td></tr>`).join('')}</table>
  <p><small>Layout designed around what ERO looks for. Not approved or endorsed by ERO.</small></p></section>
  <section><h2>Teacher guide: ${esc(p.title)}</h2>
  <h3>1. At a glance</h3><p>${esc(p.glance)}</p>
  <h3>2. Script</h3><ol>${p.script.map(s => `<li>${esc(s).replace(/\*(.+?)\*/g, '<i>$1</i>')}</li>`).join('')}</ol>
  <h3>3. Answers with evidence and traps</h3>${keyQs}
  <h3>4. Common errors and what to say</h3><ul>${p.errors.map(([e, s]) => `<li><b>${esc(e)}.</b> ${esc(s)}</li>`).join('')}</ul>
  <h3>5. Discussion prompts</h3><ul>${p.talk.map(x => `<li>${esc(x)}</li>`).join('')}</ul>
  <h3>6. Scripture background</h3><p>${esc(p.scripture)}</p>${texts.map(t => `<p><b>${esc(t.title)}, beyond the text:</b> ${t.ledger.map(esc).join(' ')}</p>`).join('')}
  <h3>7. Quick check before moving on</h3><ul>${p.quick.map(x => `<li>${esc(x)}</li>`).join('')}</ul>
  <h3>8. Tick-off guide</h3><p>${esc(p.tick)}</p><p><small>Check the curriculum wording against the official Te Mātaiaho page. Evidence here is from a practice programme, not an official judgement.</small></p></section></div>`;
}
