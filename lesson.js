import { still } from './fx.js';
import { gutter, loadTexts } from './content.js';
import { pics, scenes, lineArt } from './config.js';
import { sceneKey, quizName, pad } from './weeks.js';
import * as store from './store.js';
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
const DAYS7 = {
  d1: { file: 'w07-d1', head: 'Topic, main idea, detail', sub: 'Week 7, Monday. We are learning to tell the topic, the main idea and a detail apart.', how: '<p>The <b>topic</b> is what it is about. The <b>main idea</b> is what the whole story shows about it. A <b>detail</b> is one small part.</p><p><b>I can</b> tell a detail from the main idea.<br><b>I can</b> support a main idea with two lines.</p>', read: 'Read aloud once. Write three headings on the board: Topic, Main idea, Detail. Sort examples from the story, then test each main idea: does it cover the whole story?' },
  d2: { file: 'w07-d2', head: 'Relationships and motives', sub: 'Week 7, Tuesday. We are learning to work out why people act as they do, and what they are to each other.', how: '<p>Watch what each person <b>does</b> and <b>says</b> to another. Ask: <b>why</b>? What does it show about how they feel towards each other?</p><p><b>I can</b> give a reason for what someone does.<br><b>I can</b> describe a relationship and prove it.</p>', read: 'Read aloud once. Draw three names on the board: Joseph, Judah, Benjamin. Join them with arrows and label each arrow with what one does for, or to, another. Ask for a sentence number for every label.' },
  d3: { file: 'w07-d3', head: 'Messages in old stories', sub: 'Week 7, Wednesday. We are learning to find the message a long-told story carries about people.', how: '<p>Ask: what do people <b>choose</b> here? What happens <b>because</b> of the choice? What might the story be saying to people who hear it?</p><p><b>I can</b> state a message in my own words.<br><b>I can</b> connect it to something I know, and listen to others.</p>', read: 'Read aloud once. Say that this story has been told and retold for a very long time. Ask what Joseph could have done, what he chose, and what message that choice carries. Invite, never require, links to students’ own lives.' },
  d4: { file: 'w07-d4', head: 'Themes and two proofs', sub: 'Week 7, Thursday. We are learning to say a theme as a full sentence and prove it twice.', how: '<p>A theme is more than one word. Not <i>mercy</i>, but <b>“Mercy can end a fight.”</b> Then find <b>two</b> pieces of evidence from different places.</p><p><b>I can</b> write a theme as a sentence.<br><b>I can</b> support it with two proofs.</p>', read: 'Read aloud once. Write “mercy” on the board and ask pairs to turn it into a whole sentence. Test each sentence by asking for two proof numbers from different paragraphs.' },
  d5: { file: 'w07-d5', head: 'Whole-story questions', sub: 'Week 7, Friday. We are learning to answer questions that need the whole text.', how: '<p>Think of the <b>beginning</b>, the <b>middle</b> and the <b>end</b>. A good answer about the whole story fits all three. Then it is quiz time.</p><p><b>I can</b> check an answer against the whole text.<br><b>I can</b> reject an answer that fits only one part.</p>', read: 'Ten-minute mini-lesson. Do question 4 together: test each option against the beginning, middle and end. Then start Quiz 7.' },
};
const DAYS8 = {
  d1: { file: 'w08-d1', head: 'Fact or opinion?', sub: 'Week 8, Monday. We are learning to tell a fact from an opinion, and to find what the writer thinks.', how: '<p>A <b>fact</b> can be checked. An <b>opinion</b> is what someone thinks. Look for words like <i>I think</i>, <i>right</i>, <i>best</i> and <i>should</i>. Then ask: what does the writer want me to agree with?</p><p><b>I can</b> tell a fact from an opinion.<br><b>I can</b> state the writer’s position and one reason for it.</p>', read: 'Say first that this is an opinion written for the lesson, not Scripture. Read aloud once. Sort sentences into two columns, Fact and Opinion. Then ask for the writer’s position in one sentence, and let students disagree if they give a reason.' },
  d2: { file: 'w08-d2', head: 'Words that move people', sub: 'Week 8, Tuesday. We are learning to spot persuasive techniques and say what they do to a listener.', how: '<p>Look for a <b>command</b>, a <b>list</b>, and words like <b>we</b> and <b>us</b>. Then ask: what is this meant to make the listener feel or do?</p><p><b>I can</b> name a technique.<br><b>I can</b> explain its effect on the listener.</p>', read: 'Read Nehemiah’s words aloud as a speech, then read the commentary. Point out where Scripture stops and the commentary starts. Ask pairs to say one sentence with the list and one with the word “everything”, and compare the effect.' },
  d3: { file: 'w08-d3', head: 'What is it for?', sub: 'Week 8, Wednesday. We are learning to work out the main purpose of a text.', how: '<p>A writer may want to <b>inform</b>, <b>instruct</b>, <b>persuade</b> or <b>entertain</b>. Ask: what does the writer want me to know, do, think or enjoy?</p><p><b>I can</b> name the main purpose.<br><b>I can</b> point to the feature that shows it.</p>', read: 'Read one short text at a time. Before naming the purpose, ask what the reader is meant to do next. Write the four purposes on the board and give each text one, with a feature as proof.' },
  d4: { file: 'w08-d4', head: 'Why did the writer do that?', sub: 'Week 8, Thursday. We are learning to explain the choices a writer makes.', how: '<p>Ask: why <b>this</b> detail, <b>this</b> quotation, <b>this</b> order? What would the reader miss without it?</p><p><b>I can</b> explain why a writer included something.<br><b>I can</b> say what effect it has on a reader.</p>', read: 'Read aloud once. Cover one detail, such as the little ones, read the sentence without it, and ask what changed. Remind students the answer is about the reader, not only the event.' },
  d5: { file: 'w08-d5', head: 'Main idea and purpose', sub: 'Week 8, Friday. We are learning to answer questions about what a text means and why it was written that way.', how: '<p>For a <b>main idea</b> question, check the whole text. For a <b>why did the writer</b> question, ask what it does for the reader. Then it is quiz time.</p><p><b>I can</b> tell the two kinds of question apart.<br><b>I can</b> prove my answer.</p>', read: 'Ten-minute mini-lesson. Do question 3 (main idea) and question 4 (writer’s choice), and compare what you checked for each. Then start Quiz 8.' },
};
const DAYS9 = {
  d1: { file: 'w09-d1', head: 'Why this order?', sub: 'Week 9, Monday. We are learning to say how a story’s opening, order and ending work on a reader.', how: '<p>Look at the <b>opening</b>, the <b>order</b> and the <b>ending</b>. Ask: why here? What would change if it moved?</p><p><b>I can</b> say why a writer starts and ends a story as they do.<br><b>I can</b> explain the effect of the order.</p>', read: 'Read aloud once. Put three cards on the board: Opening, Middle, Ending. For each, ask what the reader feels there, then move one card and ask what is lost.' },
  d2: { file: 'w09-d2', head: 'Words that make a mood', sub: 'Week 9, Tuesday. We are learning to explain how word choice creates mood.', how: '<p>Find a strong word. <b>Swap</b> it for a plain one. What changes in the picture or the feeling?</p><p><b>I can</b> name the mood.<br><b>I can</b> show which words make it.</p>', read: 'Read aloud once. Swap one strong word for a plain one on the board and read both sentences aloud. Ask pairs what was lost.' },
  d3: { file: 'w09-d3', head: 'Two nights, two prisons', sub: 'Week 9, Wednesday. We are learning to compare how two texts show people and events.', how: '<p>Ask of <b>both</b> texts: what is each person doing? How does the rescue come? What happens next?</p><p><b>I can</b> say how two accounts are alike.<br><b>I can</b> say how they differ, with proof from each.</p>', read: 'Draw two columns, Peter and Paul and Silas. Fill one row at a time: asleep or awake, how the doors open, what they do next. Every entry needs a sentence number.' },
  d4: { file: 'w09-d4', head: 'What is left out?', sub: 'Week 9, Thursday. We are learning to spot bias by noticing what a speaker leaves out.', how: '<p>Ask: <b>who</b> is speaking? What do they want? What did they <b>not</b> say?</p><p><b>I can</b> name something a speaker leaves out.<br><b>I can</b> say how that changes what a listener thinks.</p>', read: 'Say first that Haman’s words are a one-sided speech meant to do harm, and that the story does not agree with him. Read his report, list what the king is told, then list what the story tells us that he does not.' },
  d5: { file: 'w09-d5', head: 'How does the story work?', sub: 'Week 9, Friday. We are learning to judge how a writer shows a character and builds an ending.', how: '<p>Compare the character at the <b>start</b> and the <b>end</b>. Ask what the writer does to make the ending feel as it does. Then it is quiz time.</p><p><b>I can</b> say how a character is presented.<br><b>I can</b> prove it from two places.</p>', read: 'Ten-minute mini-lesson. Do questions 3 and 4 together, with one proof from the start and one from the end. Then start Quiz 9.' },
};
const card = (h, body) => `<div class="big"><h2>${h}</h2>${body}</div>`;
const TRAPCARD = card('Five kinds of question', '<p><b>Retrieval:</b> it is stated.<br><b>Local inference:</b> work it out from a few lines.<br><b>Complex inference:</b> join far-apart clues.<br><b>Interpret and integrate:</b> the whole text.<br><b>Critique and evaluate:</b> why the writer did it.</p>');
const DAYS10 = {
  d1: { file: 'w10-d1', head: 'Bring it all together', sub: 'Week 10, Monday. We are learning to choose the right reading move for each question.', how: '<p>Name the kind of question. Choose your move. Find the proof. Check the traps.</p><p><b>I can</b> say what a question is asking me to do.<br><b>I can</b> prove my answer.</p>', read: 'Before today, look at the class row on the quiz results and the curriculum map, and pick the two question types the class finds hardest. Spend longest on those. Read each story aloud once.' },
  d2: { file: 'w10-d1', head: 'Learn from our mistakes', sub: 'Week 10, Tuesday. We are learning why a wrong answer can look right.', how: '<p>Take out Monday’s answers. For each mistake, name the <b>kind of question</b> and the <b>trap</b>.</p><p><b>I can</b> name the trap I fell for.<br><b>I can</b> say what I will do next time.</p>', extra: [TRAPCARD, card('The traps', '<p><b>Matches a word, not the meaning.</b><br><b>Only one small fact.</b><br><b>The opposite.</b><br><b>Not in the text.</b><br><b>In the text, but not the answer.</b><br><b>The wrong tone. Too extreme.</b></p>'), card('My tally', '<p>Draw two columns: <b>kind of question</b> and <b>trap</b>. Put a mark for every mistake from Monday. Circle the biggest one.</p>')], read: 'Students need Monday’s marked pages. Show the three cards, let them tally, then walk back through only the questions most students missed. Ask for the trap before the right answer. Mistakes are information, not a mark against anyone.' },
  d3: { test: '10p1', cover: 'writing-on-wall', head: 'Practice test 1', sub: 'Week 10, Wednesday. We are showing what we can do on our own.', how: '<p>4 texts and 18 questions. Take your time. You may go back.</p><p><b>I can</b> read each text before answering.<br><b>I can</b> check for unanswered questions before I finish.</p>', extra: [card('Test habits', '<p>Read the <b>whole text</b> first.<br>Read the <b>question</b> twice.<br>Go <b>back to the lines</b>.<br>Cross out traps.<br>Never leave a blank.</p>'), card('Stuck?', '<p>Skip it and come back. Rule out what you can. Then choose the best one that the text supports.</p>')], read: 'Do not preview the texts. Start the practice test, show the QR code, and allow about 30 minutes without locking anyone out. Do not help with reading or answers.' },
  d4: { test: '10p2', cover: 'whirlwind', head: 'Practice test 2', sub: 'Week 10, Thursday. We are using our habits on new texts.', how: '<p>4 more texts and 18 questions, including a poem.</p><p><b>I can</b> use a habit I chose yesterday.<br><b>I can</b> keep going when a question is hard.</p>', extra: [card('One habit', '<p>Before you start, pick <b>one</b> habit to practise today. Say it to your partner.</p>'), card('Reading a poem', '<p>Read it <b>twice</b>: once for the story, once for the pictures. Ask what each picture shows.</p>')], read: 'First spend five minutes on the three most-missed questions from practice test 1 (on its results page). Then start practice test 2. Do not preview the texts.' },
  d5: { cover: 'burning-bush', head: 'My goal, then Quiz 10', sub: 'Week 10, Friday. We are looking back on ten weeks and choosing one next step.', how: '<p>Think back. Choose one goal. Then it is our last quiz.</p><p><b>I can</b> name something I do better now.<br><b>I can</b> set one goal.</p>', extra: [card('Ten lanterns', '<p>Evidence. Inference. Words and poems. Non-fiction. Clue chains. Big ideas. Purpose. The writer’s choices.</p><p>Which one has grown most for you? Tell your partner why.</p>'), card('My one goal', '<p>Finish this on a card:<br><b>“When I read, I will … so that …”</b></p>'), card('Test day', '<p>Sleep, breakfast, water. Read the whole text. Go back to the lines. A hard question is not a sign you cannot do it.</p><p>Whatever the score, you are more than a score.</p>')], read: 'Keep the reflection to ten minutes. Collect the goal cards; they are useful evidence of student voice. Then start Quiz 10.' },
};
const DAYS = { 10: DAYS10, 9: DAYS9, 8: DAYS8, 7: DAYS7, 1: DAYS1, 2: DAYS2, 3: DAYS3, 4: DAYS4, 5: DAYS5, 6: DAYS6 };
let wk = 1, day = 'd1', review = [];
// The three most-missed questions from last week's quiz, with the proof. No names are shown.
async function mondayReview(week) {
  await store.init();
  const rs = Object.values(store.data.results[pad(week)] || {});
  if (!rs.length) return [];
  const bank = await loadTexts(pad(week) + '-quiz');
  return bank.flatMap(t => t.questions.map(q => ({ t, q, miss: rs.filter(r => r.answers.some(a => a.qId === q.id && !a.correct)).length })))
    .filter(x => x.miss).sort((a, b) => b.miss - a.miss).slice(0, 3).map(({ t, q }, i) => {
      const right = q.options.find(o => o.correct), spans = q.evidence.B.spans, proof = spans.slice(0, 3).map(sp => t.levels.B.flat().find(s => s.id === sp.sentence)?.text).join(' ');
      return `<div class="big review"><h2>Last quiz, look again ${i + 1}</h2><p><small>${t.title}</small></p><p><b>${q.stem}</b></p><p>${right.text}</p><p><mark>${bold(proof)}</mark></p>${spans.length > 3 ? '<p><i>The proof keeps going. Where else can you find it?</i></p>' : ''}</div>`;
    });
}
const img = (name, cls = 'pip') => `<img class="${cls}" src="${pics[name]}" alt="">`;
let texts, level = 'A', at = 0, step = 0, evidence = true, notes = false, size = 1.6;
const NAMES = { A: '● A Spark', B: '▲ B Torch', C: '■ C Beacon' };
const TRAPS = { 'word-match': 'Matches a word, not the meaning', 'one-fact': 'Only one small fact', opposite: 'The opposite', 'not-in-text': 'Not in the text', 'true-but-irrelevant': 'In the text, but not the answer' , 'wrong-tone': 'The wrong tone', 'too-extreme': 'Too extreme' };
const TYPES = { R: 'Retrieval', LI: 'Local inference', CI: 'Complex inference', 'I&I': 'Interpret and integrate' , 'C&E': 'Critique and evaluate' };
const STOP = /^(that|their|with|from|only|about|went|have|much|some|goliath)$/i;

const slides = () => [{ kind: 'title' }, { kind: 'how' },
  ...review.map(html => ({ kind: 'info', html, review: true })),
  ...(DAYS[wk][day].extra || []).map(html => ({ kind: 'info', html })),
  ...texts.flatMap(t => [{ kind: 'read', t }, ...t.questions.map((q, i) => ({ kind: 'q', t, q, n: i + 1 }))]), { kind: 'end' }];

// The passage, with numbered sentences and optional highlights for one question.
function passage(t, lv, q, shown = 0) {
  const ev = q && shown >= 4 && evidence ? q.evidence[lv] : null;
  const traps = q && shown >= 5 ? q.options.filter(o => !o.correct).flatMap(o => o.text.match(/\w+/g)).filter(w => w.length > 3 && !STOP.test(w)) : [];
  return t.levels[lv].map((p, i) => (t.headings?.[i] ? `<h3>${t.headings[i]}</h3>` : '') + (t.genre === 'poem' ? '<p class="gut poem">' : '<p class="gut">') + p.map(s => {
    let x = bold(s.text);
    const hit = ev?.spans.some(sp => sp.sentence === s.id);
    const marks = [...(hit ? ev.clues.map(w => [w, 'clue']) : []), ...traps.map(w => [w, 'trap'])];
    if (marks.length) x = x.replace(new RegExp(`\\b(${marks.map(m => m[0]).join('|')})\\b`, 'gi'),
      w => `<span class="${marks.find(m => m[0].toLowerCase() === w.toLowerCase())[1]}">${w}</span>`);
    return `<sup class="sn">${s.id.slice(1)}</sup>${hit ? `<mark>${x}</mark>` : x}`;
  }).join(t.genre === 'poem' ? '<br>' : ' ') + '</p>').join('') + (t.diagram ? `<figure>${t.diagram}<figcaption>${t.caption}</figcaption></figure>` : '');
}

function body(s) {
  if (s.kind === 'title') return `<div class="big titlecard"><div class="txt"><small>${DAYS[wk][day].sub.split('.')[0]}</small><h1>${DAYS[wk][day].head}</h1><p>${DAYS[wk][day].sub.split('. ').slice(1).join('. ')}</p></div>${DAYS[wk][day].cover ? `<img class="cover" src="${scenes[DAYS[wk][day].cover]}" alt="" width="800" height="1200">` : storyArt(texts[0].id, 'cover')}<img class="fl" src="art/sprite-01.webp" alt="" style="--x:54%;--y:3%;--s:3.6rem"><img class="fl" src="art/sprite-02.webp" alt="" style="--x:58%;--y:60%;--s:2.4rem"><img class="fl" src="art/sprite-04.webp" alt="" style="--x:90%;--y:6%;--s:3rem"></div>`;
  if (s.kind === 'how') return `<div class="big"><h2>How today works</h2>${DAYS[wk][day].how}</div>`;
  if (s.kind === 'info') return s.html;
  const test = DAYS[wk][day].test;
  if (s.kind === 'end' && test) return `<div class="big">${img('pip-happy')}<h2>Ready?</h2><p><a class="go" href="#/quiz/${test}">Start ${quizName(test)}</a></p><p><a href="#/results/${test}">Results afterwards</a> · <a href="#/week/${wk}">Back to Week ${wk}</a></p></div>`;
  if (s.kind === 'end') return `<div class="big">${img('pip-happy')}<h2>Well read!</h2><p>Which question made you think hardest? Show your partner the line that helped.</p><p><a href="#/week/${wk}">Back to Week ${wk}</a></p>${day === 'd5' ? `<p><a class="go" href="#/quiz/${wk}">Start Quiz ${wk}</a></p>` : ''}</div>`;
  const tabs = `<nav class="tabs">${Object.keys(NAMES).map(l => `<button data-level="${l}" aria-pressed="${l === level}">${img('level-' + l.toLowerCase(), 'level')}${NAMES[l]}</button>`).join('')}</nav>`;
  const text = `<article class="reading">${tabs}${s.kind === 'read' ? storyArt(s.t.id, 'storyart') : ''}<h2>${s.t.title}</h2><small>${s.t.scripture.join('; ')}</small>${passage(s.t, level, s.q, step)}</article>`;
  if (s.kind === 'read') return text;
  const q = s.q;
  const options = step < 1 ? '' : '<ul>' + q.options.map(o => `<li class="${step >= 3 ? (o.correct ? 'right' : 'wrong') : ''}"><span class="opt">${o.key}. ${o.text}${step >= 3 && o.correct ? ' ✔' : ''}</span>${step >= 5 && !o.correct ? `<em>${TRAPS[o.trap]}</em>` : ''}</li>`).join('') + '</ul>';
  return `<div class="split">${text}<aside class="question"><small>Question ${s.n} of ${s.t.questions.length}</small><h2>${q.stem}</h2>${options}${step === 2 ? `<p>${img('pip-think', 'pip small')}<b>Talk:</b> Which answer, and which sentence proves it?</p>` : ''}</aside></div>`;
}

function note(s) {
  if (s.review) return 'Ask for the trap in a wrong answer before showing the proof.';
  if (s.kind === 'read' || s.kind === 'info') return DAYS[wk][day].read;
  if (s.kind !== 'q') return DAYS[wk][day].test ? DAYS[wk][day].read : day === 'd1' && wk === 1 ? 'Baseline day: students answer on paper before you reveal anything.' : 'Pairs answer first; then reveal.';
  const right = s.q.options.find(o => o.correct);
  return `${TYPES[s.q.type]}. Answer: ${right.key}. ${right.text}. Proof (Level ${level}): sentence ${s.q.evidence[level].spans.map(x => x.sentence.slice(1)).join(', ')}.`;
}

function draw(root) {
  const all = slides(), s = all[at];
  root.innerHTML = `<div class="player" style="--size:${size}rem">${body(s)}${notes ? `<p class="note"><b>Teacher:</b> ${note(s)}</p>` : ''}
    <div class="controls"><button data-do="back">Back</button><span>Slide ${at + 1} of ${all.length}</span><button data-do="next">Next</button>
    <button data-do="e">Proof (E)</button><button data-do="n">Notes (N)</button><button data-do="small">A−</button><button data-do="large">A+</button><button data-do="f">Full screen (F)</button><button data-do="t">Timer (T)</button><output class="timer"></output></div></div>`;
  gutter(root);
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

// Level change: a pill slides to the new tab and the page turns over.
function turnPage(root, from) {
  const tab = root.querySelector('.tabs [aria-pressed=true]');
  if (still() || !tab || !from) return;
  const to = tab.getBoundingClientRect(), pill = document.createElement('div');
  pill.className = 'pill'; Object.assign(pill.style, { left: to.left + 'px', top: to.top + 'px', width: to.width + 'px', height: to.height + 'px' });
  document.body.append(pill);
  pill.animate([{ transform: `translate(${from.left - to.left}px, ${from.top - to.top}px)` }, { transform: 'none' }], { duration: 300, easing: 'ease-out' }).onfinish = () => pill.remove();
  root.querySelector('.reading')?.animate([{ transform: 'perspective(1200px) rotateY(-14deg)', transformOrigin: 'left center', opacity: .3 }, { transform: 'perspective(1200px) rotateY(0)', transformOrigin: 'left center', opacity: 1 }], { duration: 350, easing: 'ease-out' });
}

export async function lesson(root, d = 'd1', w = 1) {
  wk = DAYS[w] ? w : 1;
  day = DAYS[wk][d] ? d : 'd1';
  texts = DAYS[wk][day].file ? await loadTexts(DAYS[wk][day].file) : [];
  review = day === 'd1' && wk > 1 ? await mondayReview(wk - 1) : [];
  at = step = 0;
  draw(root);
  let ends = 0;
  const tick = () => { const o = root.querySelector('.timer'), left = Math.max(0, Math.ceil((ends - Date.now()) / 1000)); if (o) o.textContent = ends ? (left ? `${Math.floor(left / 60)}:${String(left % 60).padStart(2, '0')}` : 'Time') : ''; };
  const clock = setInterval(tick, 250);
  const press = k => { if (!k) return; if (k === 't') ends = ends ? 0 : Date.now() + 120000; else {
    const was = level, from = root.querySelector('.tabs [aria-pressed=true]')?.getBoundingClientRect();
    act(k); draw(root); tick();
    if (was !== level) turnPage(root, from);
    return;
  } draw(root); tick(); };
  const keys = e => {
    if (e.ctrlKey || e.metaKey || (e.target.closest?.('button,a') && [' ', 'Enter'].includes(e.key))) return;
    const k = { ArrowRight: 'next', ' ': 'next', ArrowLeft: 'back', 1: 'A', 2: 'B', 3: 'C' }[e.key] || (['e', 'n', 'f', 't'].includes(e.key.toLowerCase()) && e.key.toLowerCase());
    if (k) { e.preventDefault(); press(k); }
  };
  const click = e => { const b = e.target.closest('button'); if (b && root.contains(b)) press(b.dataset.level || b.dataset.do); };
  addEventListener('keydown', keys); root.addEventListener('click', click);
  return () => { clearInterval(clock); removeEventListener('keydown', keys); root.removeEventListener('click', click); };
}

export async function printPack(root, w = 1) {
  wk = DAYS[w] ? w : 1;
  texts = (await Promise.all([...new Set(Object.values(DAYS[wk]).map(d => d.file).filter(Boolean))].map(loadTexts))).flat();   // practice tests are not printed
  root.innerHTML = `<div class="paper pack"><p class="noprint"><a href="#/week/${wk}">Back</a> <label><input type="checkbox" data-colour> Colour</label> Print: ${['A', 'B', 'C'].map(l => `<button data-print="${l}">Level ${NAMES[l]}</button>`).join(' ')} <button data-print="key">Answer and evidence sheet</button> <button data-print="proof">Proof-line page</button></p><p class="noprint"><small>Black and white is the default. For colour, tick Colour and choose colour in the print window.</small></p>` +
    ['A', 'B', 'C'].map(l => `<div class="set" data-set="${l}" data-lv="${l}">` + texts.map(t => `<section><h4>${img('level-' + l.toLowerCase(), 'level')}${NAMES[l]} · Week ${wk}</h4><img class="lineart" src="${lineArt[sceneKey(t.id)]}" data-line="${lineArt[sceneKey(t.id)]}" data-colour-src="${scenes[sceneKey(t.id)]}" alt="" width="800" height="1200"><h2>${t.title}</h2><small>${t.scripture.join('; ')}</small>${passage(t, l)}</section>
      <section><h4>${NAMES[l]} · Name: ____________</h4><h2>Questions: ${t.title}</h2>${t.questions.map((q, i) => `<div><p><b>${i + 1}. ${q.stem}</b><br>${q.options.map(o => `○ ${o.key}. ${o.text}`).join('<br>')}</p><p>Proof sentence: ______</p></div>`).join('')}</section>`).join('') + '</div>').join('') + answerSheets() + '</div>';
  const click = e => {
    const b = e.target.closest('[data-print]');
    if (!b) return;
    root.querySelectorAll('.set').forEach(s => s.classList.toggle('skip', s.dataset.set !== b.dataset.print));
    // wait for any swapped pictures before the print window opens
    Promise.all([...root.querySelectorAll('.set:not(.skip) img')].map(i => i.decode().catch(() => {}))).then(() => print());
  };
  const colour = e => {
    if (!e.target.matches('[data-colour]')) return;
    root.querySelector('.pack').classList.toggle('colour', e.target.checked);
    root.querySelectorAll('[data-line]').forEach(i => { i.src = e.target.checked ? i.dataset.colourSrc : i.dataset.line; });
  };
  root.addEventListener('click', click); root.addEventListener('change', colour);
  gutter(root);
  return () => { root.removeEventListener('click', click); root.removeEventListener('change', colour); };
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
