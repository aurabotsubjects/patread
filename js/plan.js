/* Printable lesson plans. plan.html?week=1 or plan.html?term=1
   Story titles, learn boxes and tasks come from the week data, so plans match the lessons. */
(function () {
  'use strict';

  var STATEMENT = 'National Curriculum Statement 2026, English, Writing, Years 4–6';

  // What the data files cannot know. Add an entry when you add a week.
  var WEEKS = {
    '2-1': {"intention": "We are learning to use words like because, when and if to add a reason, time or condition, and to spell there, their and they’re correctly.", "own": "I can add a reason or time to a sentence with a subordinating conjunction.", "words": ["stall", "promised", "spotless"], "knowledge": ["Independent clauses can stand alone as complete sentences, while dependent clauses cannot.", "Editing includes checking for correct spelling."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box. Day 1: model the new key, and recap how to highlight and number.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Manaaki: talk about how each helper takes on a job for others at the fair."},
    '2-2': {"intention": "We are learning to find dependent clauses and to fix sentence fragments.", "own": "I can join a dependent clause to a main part so my sentence is complete.", "words": ["wonky", "zigzagged", "rustled"], "knowledge": ["Independent clauses can stand alone as complete sentences, while dependent clauses cannot.", "A fragment is an incomplete sentence because it lacks something important, such as a subject or verb."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box. Say each clause on its own and ask “Does it make sense yet?”.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Aroha (Others): talk about how Major makes room for the lamb."},
    '2-3': {"intention": "We are learning to tell a subordinating conjunction from a dependent clause, and to put a comma after an opening clause.", "own": "I can start a sentence with a dependent clause and put the comma where it ends.", "words": ["detective", "evidence", "suspicious"], "knowledge": ["Independent clauses can stand alone as complete sentences, while dependent clauses cannot.", "Editing includes checking that known punctuation and layout conventions have been used correctly."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box. Point to the one word for key 6 and sweep the whole clause for key 7.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Aroha (Others): talk about why Major shares the last cake."},
    '2-4': {"intention": "We are learning to find direct speech and to put speech marks around the exact words someone says.", "own": "I can write what someone says, with speech marks in the right places.", "words": ["grumbled", "squawked", "mumbled"], "knowledge": ["Speech marks (quotation marks) are used to show exactly what someone is saying.", "Editing includes checking that known punctuation and layout conventions have been used correctly."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box. Act out the lines and have students trace speech marks in the air.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Aroha (Others): talk about what makes an apology a good one."},
    '2-5': {"intention": "We are learning to write speech and to start a new line for each new speaker.", "own": "I can write a short chat with speech marks and a new line for each speaker.", "words": ["customers", "bellowed", "samples"], "knowledge": ["Speech marks (quotation marks) are used to show exactly what someone is saying.", "Editing includes checking that known punctuation and layout conventions have been used correctly."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box. Read the fix with two voices so students hear the speaker change.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Manaaki: talk about being honest when we sell something."},
    '2-6': {"intention": "We are learning to use personification to bring things to life, and to choose between a plural and a possessive.", "own": "I can write a sentence where a thing acts like a person.", "words": ["contraption", "grumbled", "shivered"], "knowledge": ["Personification gives human actions or feelings to non-human things.", "Editing includes checking that known punctuation and layout conventions have been used correctly."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box. Day 1: model the new key. For each find ask “Is it a thing? Is it doing what a person does?”.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Aroha (Others): talk about how Major looks after the lamb."},
    '2-7': {"intention": "We are learning to hear and use alliteration, and to choose between to, too and two.", "own": "I can write a line that uses alliteration on purpose.", "words": ["contraption", "complained", "protest"], "knowledge": ["Alliteration is the repetition of the same sound at the beginning of words.", "Editing includes checking for correct spelling."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box. Read each alliteration group aloud so students hear the sound.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Manaaki: talk about how a band needs everyone, including the quiet ones."},
    '2-8': {"intention": "We are learning to use linking words to join ideas across sentences, and to fix run-on sentences.", "own": "I can start a sentence with a linking word and end each sentence in the right place.", "words": ["maze", "meanwhile", "lantern"], "knowledge": ["Editing includes checking that known punctuation and layout conventions have been used correctly.", "Rereading each sentence and paragraph while writing ensures the writing makes sense and sounds right."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box. Read each run-on aloud without a breath, then ask where to stop.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Aroha (Others): talk about how Major accepts help from the lamb."},
    '2-9': {"intention": "We are learning to use subordinating words, personification and direct speech together, and to edit for mixed mistakes.", "own": "I can write a detailed sentence and check it for mistakes.", "words": ["rocket", "delight", "although"], "knowledge": ["Independent clauses can stand alone as complete sentences, while dependent clauses cannot.", "Personification gives human actions or feelings to non-human things.", "Editing includes checking that known punctuation and layout conventions have been used correctly."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box. Ask which key each mistake or find belongs to.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Manaaki: talk about how the squad saves a place for Major."},
    '2-10': {"intention": "We are learning to use everything from this term in our own writing and to edit it carefully.", "own": "I can write a sentence with a feature from this term and check it.", "words": ["ribbon", "contest", "whistle"], "knowledge": ["Independent clauses can stand alone as complete sentences, while dependent clauses cannot.", "Personification gives human actions or feelings to non-human things.", "Alliteration is the repetition of the same sound at the beginning of words."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students work independently and explain their answers during marking.", "Day 5 (check): no hints. Take the end of term writing sample as well."], "character": "Aroha (Others): talk about how the squad shows Major that he matters."},
    '3-1': {"intention": "We are learning to use metaphors to build a picture, and to choose between your and you’re.", "own": "I can write a metaphor and explain what it tells the reader.", "words": ["backpack", "valley", "signpost"], "knowledge": ["A metaphor is a direct comparison that says one thing is another.", "A simile is a comparison between two things using ‘like’ or ‘as’.", "Editing includes checking for correct spelling."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box. Day 1: model the new key. For each find ask “What is being called what?”.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Manaaki: talk about how the squad looks out for the lamb on the track."},
    '3-2': {"intention": "We are learning to tell metaphors from similes, and to keep our verbs in the same tense.", "own": "I can write a comparison and keep my whole story in the past tense.", "words": ["bellowed", "current", "courage"], "knowledge": ["A metaphor is a direct comparison that says one thing is another.", "A simile is a comparison between two things using ‘like’ or ‘as’.", "Rereading each sentence and paragraph while writing ensures the writing makes sense and sounds right."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box. Sort the comparisons into two columns, simile and metaphor, during marking.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Aroha (Others): talk about what Major does for the lamb even though he hates water."},
    '3-3': {"intention": "We are learning to use short punchy sentences for impact, and to fix run-on sentences.", "own": "I can put a short sentence at the big moment in my writing.", "words": ["alarm", "hammock", "lantern"], "knowledge": ["A short, simple sentence can add impact and intensity.", "Rereading each sentence and paragraph while writing ensures the writing makes sense and sounds right.", "Editing includes checking that known punctuation and layout conventions have been used correctly."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box. Day 1: model the new key. Read a long sentence and then a short one aloud and ask what changes.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Manaaki: talk about how Major keeps watch so the others can sleep."},
    '3-4': {"intention": "We are learning to use appositives to tell the reader more about a noun, and to put commas around them.", "own": "I can add an appositive to a sentence with the commas in the right places.", "words": ["guide", "echo", "shortcut"], "knowledge": ["An appositive is a word or phrase that gives more information about a noun by renaming or explaining.", "Editing includes checking that known punctuation and layout conventions have been used correctly.", "A short, simple sentence can add impact and intensity."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box. Day 1: model the new key. Cover the words between the commas and read what is left.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Aroha (Others): talk about why it can be brave to ask for help, as Major does on Friday."},
    '3-6': {"intention":"We are learning to write compound sentences and to put a comma before the joining word.","own":"I can join two ideas into a compound sentence with a comma in the right place.","words":["gully","valley","whistle"],"knowledge":["A short, simple sentence can add impact and intensity.","Rereading each sentence and paragraph while writing ensures the writing makes sense and sounds right."],"practice":["Making edits to draft paragraphs using known punctuation"],"sequence":["Days 1–4: students start on their own from the Learn it box. Ask “Could each half stand alone?” for each compound sentence.","Day 5 (check): no hints. Students self-mark and you collect the sheets."],"character":"Manaaki: talk about why Major blows the whistle when he is still cross."},
    '3-5': {"intention": "We are learning to use appositives and adjectives to add detail, and to choose between was and were.", "own": "I can describe something with an appositive or adjectives, using was or were correctly.", "words": ["stove", "mattress", "biscuits"], "knowledge": ["An appositive is a word or phrase that gives more information about a noun by renaming or explaining.", "Rereading each sentence and paragraph while writing ensures the writing makes sense and sounds right.", "A short, simple sentence can add impact and intensity."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box. Ask “rename or describe?” for each find. Say “one or more than one?” for each fix.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Manaaki: talk about how to disagree without tearing the map."},
    '3-7': {"intention": "We are learning to write complex sentences and to put a comma after an opening dependent clause.", "own": "I can write a complex sentence with the comma in the right place.", "words": ["gloom", "gentle", "relieved"], "knowledge": ["Independent clauses can stand alone as complete sentences, while dependent clauses cannot.", "Editing includes checking that known punctuation and layout conventions have been used correctly.", "Rereading each sentence and paragraph while writing ensures the writing makes sense and sounds right."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box. Day 1: model the new key. For each find ask “Which part cannot stand alone?”.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Aroha (Others): talk about how Major keeps blowing his whistle until he finds his friends."},
    '3-8': {"intention": "We are learning to tell compound and complex sentences apart, and to fix fragments.", "own": "I can join a fragment to a sentence so that it is complete.", "words": ["lifeline", "dawdled", "pieces"], "knowledge": ["Independent clauses can stand alone as complete sentences, while dependent clauses cannot.", "A fragment is an incomplete sentence because it lacks something important, such as a subject or verb.", "Rereading each sentence and paragraph while writing ensures the writing makes sense and sounds right."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box. Sort finds into compound and complex during marking. Read each fragment aloud on its own.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Aroha (Others): talk about what it takes to say sorry first, as Major does on Friday."},
    '3-9': {"intention": "We are learning to use metaphors, appositives and short sentences, and to punctuate direct speech.", "own": "I can write speech with the punctuation inside the speech marks.", "words": ["compass", "rudder", "improvement"], "knowledge": ["Speech marks (quotation marks) are used to show exactly what someone is saying.", "A metaphor is a direct comparison that says one thing is another.", "An appositive is a word or phrase that gives more information about a noun by renaming or explaining."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box. Read the fixes with voices so students hear where speech starts and stops.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Manaaki: talk about how each of the squad uses a gift to find the way home."},
    '3-10': {"intention": "We are learning to use this term’s features together and to edit for mixed mistakes.", "own": "I can choose a feature from this term, use it well and check my work.", "words": ["invention", "disguise", "patchwork"], "knowledge": ["A short, simple sentence can add impact and intensity.", "Editing includes checking that known punctuation and layout conventions have been used correctly.", "Rereading each sentence and paragraph while writing ensures the writing makes sense and sounds right."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box. Ask students to name the key before you reveal it.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Aroha (Others): talk about how the squad shows Major he matters."},
    '4-1': {"intention": "We are learning to recognise idioms and use them to add voice to our writing.", "own": "I can use an idiom and explain what it really means.", "words": ["audition", "spotlight", "nervous"], "knowledge": ["Figurative language is used to purposefully create vivid images and effects that engage the reader.", "Vivid, emotive, or descriptive language can enhance creative writing and help engage the reader.", "Editing includes checking for correct spelling."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box. Ask what each idiom really means.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Mōhio: God made each of us on purpose. What gifts has He given you, and how do they fit in His story?"},
    '4-2': {"intention": "We are learning to use onomatopoeia to help readers imagine a scene.", "own": "I can use onomatopoeia in my own sentence.", "words": ["rehearsal", "volume", "audience"], "knowledge": ["Figurative language is used to purposefully create vivid images and effects that engage the reader.", "Vivid, emotive, or descriptive language can enhance creative writing and help engage the reader.", "Editing includes checking that known punctuation and layout conventions have been used correctly."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Manaaki: how do the backstage helpers use their gifts to serve?"},
    '4-3': {"intention": "We are learning to use imagery to help readers imagine a scene.", "own": "I can use imagery in my own sentence.", "words": ["backdrop", "splattered", "admire"], "knowledge": ["Figurative language is used to purposefully create vivid images and effects that engage the reader.", "Vivid, emotive, or descriptive language can enhance creative writing and help engage the reader.", "Editing includes checking that known punctuation and layout conventions have been used correctly."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Mōhio: God is the Creator. What colours and details in His world would you paint?"},
    '4-4': {"intention": "We are learning to use imagery and metaphor to show how a character feels.", "own": "I can show a feeling with a sense detail or a metaphor.", "words": ["stage fright", "trembled", "lantern"], "knowledge": ["Figurative language is used to purposefully create vivid images and effects that engage the reader.", "Vivid, emotive, or descriptive language can enhance creative writing and help engage the reader.", "Editing includes checking that known punctuation and layout conventions have been used correctly."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Mōhio: God knows us and is with us when we are afraid."},
    '4-5': {"intention": "We are learning to punctuate direct speech and use idioms in it.", "own": "I can write what someone says with correct speech punctuation.", "words": ["rehearsal", "rafters", "forgive"], "knowledge": ["Editing includes checking that known punctuation and layout conventions have been used correctly.", "Figurative language is used to purposefully create vivid images and effects that engage the reader.", "Rereading each sentence and paragraph while writing ensures the writing makes sense and sounds right."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Aroha (Others): how do we speak kindly when things are stressful?"},
    '4-6': {"intention": "We are learning to use short sentences and linking words, and to mark sentence boundaries.", "own": "I can use a short sentence for effect and link ideas clearly.", "words": ["orchestra", "audience", "patient"], "knowledge": ["A short, simple sentence can add impact and intensity.", "Editing includes checking that known punctuation and layout conventions have been used correctly.", "Rereading each sentence and paragraph while writing ensures the writing makes sense and sounds right."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Aroha (Self): how can we be patient with ourselves after a mistake?"},
    '4-7': {"intention": "We are learning to use dependent clauses, appositives and complex sentences.", "own": "I can add detail with a clause or appositive.", "words": ["knitting", "costume", "curious"], "knowledge": ["Clauses contain a subject and a verb, while adverbial phrases do not.", "Editing includes checking that known punctuation and layout conventions have been used correctly.", "Rereading each sentence and paragraph while writing ensures the writing makes sense and sounds right."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Mōhio: God knows everything about us and still loves us."},
    '4-8': {"intention": "We are learning to choose figurative language for effect.", "own": "I can use a figure of speech and explain why it fits.", "words": ["orchestra", "lantern", "audience"], "knowledge": ["Figurative language is used to purposefully create vivid images and effects that engage the reader.", "Vivid, emotive, or descriptive language can enhance creative writing and help engage the reader.", "Editing includes checking that known punctuation and layout conventions have been used correctly."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Pānga: how could our show bless the people watching?"},
    '4-9': {"intention": "We are learning to choose language features on purpose.", "own": "I can pick a feature and explain why I used it.", "words": ["encore", "serve", "caretaker"], "knowledge": ["Figurative language is used to purposefully create vivid images and effects that engage the reader.", "Vivid, emotive, or descriptive language can enhance creative writing and help engage the reader.", "Editing includes checking that known punctuation and layout conventions have been used correctly."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Pānga: where could we bring God’s Kingdom this week through something we do well?"},
    '4-10': {"intention": "We are learning to show what we know about language features and editing.", "own": "I can use features on purpose and write a mistake for a partner to fix.", "words": ["farewell", "invention", "welcome"], "knowledge": ["Figurative language is used to purposefully create vivid images and effects that engage the reader.", "Vivid, emotive, or descriptive language can enhance creative writing and help engage the reader.", "Editing includes checking that known punctuation and layout conventions have been used correctly."], "practice": ["Making edits to draft paragraphs using known punctuation"], "sequence": ["Days 1–4: students start on their own from the Learn it box.", "Day 5 (check): no hints. Students self-mark and you collect the sheets."], "character": "Pānga: what difference will you make as you go into next year?"},
    1: {
      intention: 'We are learning to identify subjects, verbs, adjectives, adverbs, joining words and similes, and use them in our writing.',
      own: 'I can write a sentence with a subject, a strong verb and a simile.',
      words: ['paddock', 'wharf', 'glared'],
      knowledge: [
        'Clauses contain a subject and a verb, while adverbial phrases do not.',
        'A simile is a comparison between two things using ‘like’ or ‘as’.',
        'Editing includes checking for correct spelling.'
      ],
      practice: ['Expanding sentences using adverbial phrases'],
      sequence: [
        'Day 1 (model): introduce the sheet and key. Think aloud with one example of each key before students hunt. Allow 20 minutes.',
        'Days 2–4 (guided): students take over one more step each day. Explain during marking.',
        'Day 5 (check): no hints. Students self-mark and you collect the sheets.'
      ],
      character: 'Aroha (Others): talk about how Major treats the one who signed up.'
    },
    2: {
      intention: 'We are learning to find the verb and its subject, and to end our sentences with the right punctuation.',
      own: 'I can write a sentence with a clear subject and verb, and end it correctly.',
      words: ['bobbed', 'dangled', 'drooped'],
      knowledge: [
        'A fragment is an incomplete sentence because it lacks something important, such as a subject or verb.',
        'Editing includes checking that known punctuation and layout conventions have been used correctly.',
        'Rereading each sentence and paragraph while writing ensures the writing makes sense and sounds right.'
      ],
      practice: ['Making edits to draft paragraphs using known punctuation'],
      sequence: [
        'Days 1–4: students start on their own from the Learn it box. Teach and model subject and verb during marking. On Day 1, recap how to highlight and number.',
        'Day 5 (check): no hints. Students self-mark and you collect the sheets.'
      ],
      character: 'Manaaki: talk about how the tiny girl welcomes Coco in Wednesday’s story, and how we welcome someone new.'
    },
    3: {
      intention: 'We are learning to use adjectives and similes to help our reader picture things, and to put commas in lists.',
      own: 'I can write a sentence with an adjective or a simile, and use commas correctly in a list.',
      words: ['platform', 'vanished', 'familiar'],
      knowledge: [
        'A simile is a comparison between two things using ‘like’ or ‘as’.',
        'Editing includes checking that known punctuation and layout conventions have been used correctly.',
        'Rereading each sentence and paragraph while writing ensures the writing makes sense and sounds right.'
      ],
      practice: ['Making edits to draft paragraphs using known punctuation'],
      sequence: [
        'Days 1–4: students start on their own from the Learn it box. Teach and model adjectives, similes and list commas during marking.',
        'Day 5 (check): no hints. Students self-mark and you collect the sheets.'
      ],
      character: 'Aroha (Others): talk about how Major makes room for Mrs Rangi in Friday’s story.'
    },
    4: {
      intention: 'We are learning to use adverbs and adverbial phrases to tell how, when and where, and to check our past tense verbs.',
      own: 'I can write a sentence that tells how, when or where, with the correct past tense verb.',
      words: ['enormous', 'strolled', 'greedily'],
      knowledge: ['Clauses contain a subject and a verb, while adverbial phrases do not.', 'Editing includes checking for correct spelling.', 'Rereading each sentence and paragraph while writing ensures the writing makes sense and sounds right.'],
      practice: ['Expanding sentences using adverbial phrases'],
      sequence: ['Days 1–4: students start on their own from the Learn it box. Model the how, when, where questions and past tense fixes during marking.', 'Day 5 (check): no hints. Students self-mark and you collect the sheets.'],
      character: 'Manaaki: talk about how Coco helps her team in her own way.'
    },
    5: {
      intention: 'We are learning to use adverbial phrases to open our sentences, and to put a comma after an opener.',
      own: 'I can start a sentence with an adverbial phrase and put a comma after it.',
      words: ['invention', 'vanished', 'shallows'],
      knowledge: ['Clauses contain a subject and a verb, while adverbial phrases do not.', 'Editing includes checking that known punctuation and layout conventions have been used correctly.'],
      practice: ['Expanding sentences using adverbial phrases', 'Making edits to draft paragraphs using known punctuation'],
      sequence: ['Days 1–4: students start on their own from the Learn it box. Model moving a phrase to the front and adding a comma.', 'Day 5 (check): no hints. Students self-mark and you collect the sheets.'],
      character: 'Aroha (Others): talk about how to say sorry, as Chomp could after Thursday’s story.'
    },
    6: {
      intention: 'We are learning to join ideas with and, but, or and so, and to put a comma before but and so when they join two sentences.',
      own: 'I can join two sentences with but or so and put the comma in the right place.',
      words: ['recipe', 'swelled', 'compliments'],
      knowledge: ['Clauses contain a subject and a verb, while adverbial phrases do not.', 'Editing includes checking that known punctuation and layout conventions have been used correctly.'],
      practice: ['Making edits to draft paragraphs using known punctuation'],
      sequence: ['Days 1–4: students start on their own from the Learn it box. Test each comma by covering one side of the joining word.', 'Day 5 (check): no hints. Students self-mark and you collect the sheets.'],
      character: 'Aroha (Others): talk about how Mrs Rangi responds when the accident happens.'
    },
    7: {
      intention: 'We are learning to join ideas, to use similes to help our reader picture things, and to choose between its and it’s.',
      own: 'I can write a joined sentence or a simile, and use its and it’s correctly.',
      words: ['lullaby', 'tempting', 'snuggled'],
      knowledge: ['A simile is a comparison between two things using ‘like’ or ‘as’.', 'Editing includes checking that known punctuation and layout conventions have been used correctly.'],
      practice: ['Making edits to draft paragraphs using known punctuation'],
      sequence: ['Days 1–4: students start on their own from the Learn it box. Model the “it is / it has” test during marking.', 'Day 5 (check): no hints. Students self-mark and you collect the sheets.'],
      character: 'Manaaki: talk about how we care for animals that depend on us.'
    },
    8: {
      intention: 'We are learning to find subjects, verbs and adverbials, and to make our verbs agree with their subjects.',
      own: 'I can write a sentence where the subject and verb agree, and add how or where.',
      words: ['henhouse', 'flock', 'shearing'],
      knowledge: ['Clauses contain a subject and a verb, while adverbial phrases do not.', 'Editing includes checking that known punctuation and layout conventions have been used correctly.'],
      practice: ['Expanding sentences using adverbial phrases'],
      sequence: ['Days 1–4: students start on their own from the Learn it box. Read each fix aloud and ask “one or more than one?”.', 'Day 5 (check): no hints. Students self-mark and you collect the sheets.'],
      character: 'Aroha (Others): talk about how Major protects the smallest one.'
    },
    9: {
      intention: 'We are learning to use adjectives, adverbials and joining words, and to use apostrophes correctly.',
      own: 'I can write a detailed sentence and use an apostrophe for owning or for missing letters.',
      words: ['gloopy', 'drooped', 'miserable'],
      knowledge: ['Clauses contain a subject and a verb, while adverbial phrases do not.', 'Editing includes checking that known punctuation and layout conventions have been used correctly.'],
      practice: ['Expanding sentences using adverbial phrases', 'Making edits to draft paragraphs using known punctuation'],
      sequence: ['Days 1–4: students start on their own from the Learn it box. For each apostrophe ask “owning, missing letters or neither?”.', 'Day 5 (check): no hints. Students self-mark and you collect the sheets.'],
      character: 'Aroha (Others): talk about what Major gives up for the others.'
    },
    10: {
      intention: 'We are learning to use everything from this term in our own writing and to edit it carefully.',
      own: 'I can write a sentence with a clear subject and verb, add detail, and check it.',
      words: ['enormous', 'startled', 'assembly'],
      knowledge: ['Clauses contain a subject and a verb, while adverbial phrases do not.', 'A simile is a comparison between two things using ‘like’ or ‘as’.', 'Editing includes checking that known punctuation and layout conventions have been used correctly.'],
      practice: ['Making edits to draft paragraphs using known punctuation'],
      sequence: ['Days 1–4: students work independently and explain their answers during marking.', 'Day 5 (check): no hints. Take the end of term writing sample as well.'],
      character: 'Aroha (Others): talk about why Major shares the star.'
    }
  };

  var TERMS = {
    1: ['Clauses contain a subject and a verb, while adverbial phrases do not.', 'A simile is a comparison between two things using ‘like’ or ‘as’.', 'Editing includes checking for correct spelling.'],
    2: ['Independent clauses can stand alone as complete sentences, while dependent clauses cannot.', 'Speech marks (quotation marks) are used to show exactly what someone is saying.'],
    3: ['A metaphor is a direct comparison that says one thing is another.', 'An appositive is a word or phrase that gives more information about a noun by renaming or explaining.', 'A short, simple sentence can add impact and intensity.'],
    4: ['Figurative language is used to purposefully create vivid images and effects that engage the reader.', 'Vivid, emotive, or descriptive language can enhance creative writing and help engage the reader.']
  };

  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;'); }
  function list(items) { return '<ul>' + items.map(function (i) { return '<li>' + i + '</li>'; }).join('') + '</ul>'; }
  function section(title, html) { return '<h2>' + title + '</h2>' + html; }
  function table(head, rows) {
    return '<table><thead><tr>' + head.map(function (h) { return '<th>' + h + '</th>'; }).join('') + '</tr></thead><tbody>' +
      rows.map(function (r) { return '<tr>' + r.map(function (c) { return '<td>' + c + '</td>'; }).join('') + '</tr>'; }).join('') + '</tbody></table>';
  }
  function quotes(items) { return list(items.map(function (q) { return '“' + esc(q) + '”'; })); }
  var lines = '<div class="line"></div>';
  var source = '<p class="note">Curriculum statements are quoted from the ' + STATEMENT + '. Check the wording against the official document before filing this plan.</p>';

  function keyNames(cfg, nums) { return nums.map(function (n) { return n + ' ' + cfg.keys[n]; }).join(', '); }

  function id(t, n) { return t > 1 ? t + '-' + n : String(n); }
  function data(t, n) { return window[t > 1 ? 'STORY_T' + t + 'W' + n : n > 1 ? 'STORY_WEEK' + n : 'STORY_DAYS']; }
  function weekPlan(cfg, t, n) {
    var w = WEEKS[id(t, n)], info = cfg.terms[t - 1].weeks[n - 1], days = data(t, n);
    var focus = info.keys.split(', ').map(function (x) { return parseInt(x, 10); }).filter(Boolean);
    function order(a, b) { return a - b; }
    var used = {};
    Object.keys(days).forEach(function (k) { days[k].tasks.forEach(function (task) { used[task.k] = 1; }); });
    var review = Object.keys(used).map(Number).filter(function (k) { return focus.indexOf(k) < 0; }).sort(order);
    if (!/^\d/.test(info.keys)) { focus = Object.keys(used).map(Number).sort(order); review = []; }
    var rows = ['mon', 'tue', 'wed', 'thu', 'fri'].map(function (k) {
      var d = days[k];
      return ['<b>' + d.day + '</b>', esc(d.title), esc((d.label || 'New') + ': ' + d.heading), esc(d.yourTurn)];
    });
    return '<h1>Term ' + t + ', Week ' + n + ': ' + esc(info.story) + '</h1>' +
      '<p class="sub">Years 5–6 English, writing. About 10 minutes independent and 4 minutes marking each day. Editing focus: ' + esc(info.editing.toLowerCase()) + '.</p>' +
      section('Curriculum link', quotes(w.knowledge) + '<p>Teaching practice: ' + w.practice.map(function (p) { return '“' + p + '”'; }).join(', ') + '.</p>') +
      section('Learning intention', '<p>' + w.intention + '</p>') +
      section('Success criteria', list(['I can find it.', 'I can explain how I know, using the test.', w.own])) +
      section('Prior learning', '<p>' + (review.length ? 'Review keys: ' + keyNames(cfg, review) + '.' : t === 1 && n === 1 ? 'First week: all keys are new. Check what students already call a noun, a verb and an adjective.' : 'Every key this week is review.') + '</p>') +
      section('Sequence', list(w.sequence) + table(['Day', 'Story', 'Learn it', 'Your turn'], rows)) +
      section('Vocabulary', '<p><b>Features:</b> ' + keyNames(cfg, focus) + '.<br><b>Story words:</b> ' + w.words.join(', ') + '.</p>') +
      section('Differentiation', list([
        '<b>Support:</b> ' + (used[1] ? 'keys ' + (t === 1 ? '1, 2 and 3' : '1 and 2, plus this week’s focus key,') : used[2] && used[3] ? 'keys 2 and 3, plus this week’s focus key,' : 'three keys the student knows best,') + ' only, or work with a reading partner.',
        '<b>Core:</b> all six keys, five fixes and Your turn.',
        '<b>Extension:</b> replace a verb in the story with a stronger one and justify it.',
        '<b>English language learners:</b> pre-teach ' + w.words.join(', ') + ' and act out the verbs.'
      ])) +
      section('Assessment', '<p>Friday score out of 17 (12 finds and 5 fixes) and the Your turn sentence.' + (t === 1 && n === 1 ? ' Take a 15-minute independent writing sample this week as the baseline.' : '') + '</p>') +
      section('Special character', '<p>Optional. ' + w.character + '</p>') +
      section('Reflection', '<p>What worked</p>' + lines + '<p>Who needs help</p>' + lines + '<p>What changes next week</p>' + lines) +
      source;
  }

  var DAYS = ['mon', 'tue', 'wed', 'thu', 'fri'];
  function dayPlan(cfg, t, n, k) {
    var w = WEEKS[id(t, n)], d = data(t, n)[k], p = window.PLAN_DAYS[id(t, n)][k];
    var model = t === 1 && n === 1 && k === 'mon', check = k === 'fri';
    var text = d.paragraphs.join(' ');
    var answers = d.tasks.map(function (t) {
      var found = [], re = new RegExp('\\{' + t.k + ':([^}]+)\\}', 'g'), m;
      while ((m = re.exec(text))) found.push(esc(m[1]));
      return ['<b>' + t.k + ' ' + esc(t.n) + '</b>', found.join('; '), esc(t.why)];
    });
    var fixes = [], re = /\{([^|}]+)\|([^|}]+)(?:\|[^}]*)?\}/g, m;
    while ((m = re.exec(d.fix))) fixes.push([esc(m[1]), esc(m[2])]);
    var how = model ? 'Teacher models first (about 20 minutes): show the sheet and key, and think aloud before students hunt.'
      : check ? 'Check day: no hints. Students work alone, self-mark, and you collect the sheets.'
      : t === 1 && n === 1 ? 'Guided: students take over one more step than yesterday.'
      : 'Students start on their own from the Learn it box.';
    return '<article class="lesson"><h1>' + d.day + ': ' + esc(d.title) + '</h1>' +
      '<p class="sub">Term ' + t + ', Week ' + n + '. ' + how + '</p>' +
      section('Learning intention', '<p>We are learning to ' + p[0] + '.</p>') +
      section('Curriculum link', quotes([w.knowledge[p[5]]])) +
      section('Success criteria', list(['I can find the features in today’s story.', 'I can explain one answer using the test.', 'I can do this: ' + esc(d.yourTurn)])) +
      section('Teach', list(['<b>Learn it:</b> ' + d.learn, '<b>Model:</b> ' + p[1], '<b>Watch for:</b> ' + p[2], '<b>Story words:</b> ' + p[3] + '.'])) +
      section('Lesson flow', table(['Time', 'What happens'], [
        [model ? '8 min' : '0.5 min', model ? 'Introduce the sheet, key, highlighting and numbering.' : 'Read the Learn it box.'],
        ['1.5 min', 'Read the story quietly.'], ['5 min', 'Hunt for the 12 answers.'], ['2 min', 'Fix the 5 mistakes.'], ['1 min', 'Your turn.'],
        ['1 min', 'Read the story aloud. Ask what was funny.'], ['3 min', 'Mark, explain, and hear one or two sentences.']])) +
      section('Answers', table(['Key', 'Answer', 'Why'], answers)) +
      section('Fix it', table(['Mistake', 'Correction'], fixes)) +
      section('Support and extension', list(['<b>Support:</b> ' + (d.tasks.some(function (x) { return x.k === 1; }) ? 'keys ' + (t === 1 ? '1, 2 and 3' : '1 and 2, plus the new key,') : d.tasks.some(function (x) { return x.k === 2; }) && d.tasks.some(function (x) { return x.k === 3; }) ? 'keys 2 and 3, plus the focus key,' : 'three keys the student knows best,') + ' only, or a reading partner. Pre-teach the story words.', '<b>Extension:</b> ' + p[4]])) +
      section('Notes for next time', lines + lines) + '</article>';
  }

  function termPlan(cfg, term) {
    var rows = term.weeks.map(function (w, i) {
      var keys = /^[\d, ]+$/.test(w.keys) ? keyNames(cfg, w.keys.split(', ')) : w.keys;
      return ['<b>' + (i + 1) + '</b>', esc(w.story), esc(keys), esc(w.editing)];
    });
    return '<h1>Term ' + term.term + ' overview: ' + esc(term.title) + '</h1>' +
      '<p class="sub">Years 5–6 English, writing. ' + esc(term.skill) + '. A daily 10 to 15 minute Do Now.</p>' +
      section('Curriculum link', quotes(TERMS[term.term])) +
      section('The ten weeks', table(['Week', 'Story focus', 'Focus keys', 'Editing focus'], rows)) +
      section('Every day', '<p>Learn it, read, hunt 12 features across 6 keys, fix 5 mistakes, write one sentence, then mark together.' +
        (term.term > 1 ? ' Each day has the focus keys plus review keys.' : '') + '</p>') +
      section('Evidence of impact', list([
        term.term === 1 ? '<b>Baseline:</b> a 15-minute independent writing sample in Week 1.' : '<b>Compare with:</b> last term’s end-of-term writing sample.',
        '<b>Checkpoint:</b> the same kind of task at the end of this term.',
        '<b>Count:</b> which keys each student now uses correctly in their own writing.',
        '<b>Act:</b> note who needs a small group and what you changed.'
      ]) + lines + lines + lines) +
      source;
  }

  function link(text, query, current) {
    var a = document.createElement('a');
    a.className = 'btn';
    a.href = 'plan.html?' + query;
    a.textContent = text;
    if (current) a.setAttribute('aria-current', 'page');
    document.getElementById('planLinks').appendChild(a);
  }

  function render(cfg) {
    var q = new URLSearchParams(location.search);
    var week = +q.get('week'), termNo = +q.get('term') || 1, dayKey = q.get('day');
    // ?term=2 is the term overview. ?term=2&week=1 is a week or lesson plan.
    var term = q.get('term') && !week ? cfg.terms.filter(function (x) { return x.term === termNo; })[0] : null;
    if (!term && !WEEKS[id(termNo, week)]) week = 1;
    if (!term && !WEEKS[id(termNo, week)]) termNo = 1;
    var pre = termNo > 1 ? 'term=' + termNo + '&' : '';
    Object.keys(WEEKS).sort(function (a, b) {
      function rank(k) { var p = k.split('-'); return p.length > 1 ? p[0] * 100 + +p[1] : 100 + +p[0]; }
      return rank(a) - rank(b);
    }).forEach(function (key) {
      var parts = key.split('-'), t = parts.length > 1 ? +parts[0] : 1, n = +parts[parts.length - 1];
      link((t > 1 ? 'T' + t + ' ' : '') + 'Week ' + n, (t > 1 ? 'term=' + t + '&' : '') + 'week=' + n, !term && t === termNo && n === week);
    });
    cfg.terms.forEach(function (x) { link('Term ' + x.term + ' overview', 'term=' + x.term, term === x); });
    var box = document.getElementById('plan');
    if (!term) {
      var nav = document.getElementById('planLinks');
      nav.appendChild(document.createElement('br'));
      link('Whole week', pre + 'week=' + week, !dayKey);
      DAYS.forEach(function (k) { link(k.charAt(0).toUpperCase() + k.slice(1), pre + 'week=' + week + '&day=' + k, dayKey === k); });
      link('All 5 lessons', pre + 'week=' + week + '&day=all', dayKey === 'all');
    }
    box.innerHTML = term ? termPlan(cfg, term)
      : dayKey === 'all' ? DAYS.map(function (k) { return dayPlan(cfg, termNo, week, k); }).join('') + source
      : DAYS.indexOf(dayKey) > -1 ? dayPlan(cfg, termNo, week, dayKey) + source
      : weekPlan(cfg, termNo, week);
    document.title = box.querySelector('h1').textContent;
  }

  document.getElementById('print').onclick = function () { window.print(); };
  function fail() { document.getElementById('plan').textContent = 'The plan could not load. Open this site from its web address, not by double-clicking the file.'; }
  if (window.STORY_CONFIG) render(window.STORY_CONFIG);
  else fetch('data/config.json').then(function (r) {
    if (!r.ok) throw new Error(r.status);
    return r.json();
  }).then(render).catch(fail);
})();
