// Per-week settings shared by every screen.
export const pad = w => 'w' + String(w).padStart(2, '0');
// Which story picture a text uses.
export const sceneKey = id => /joseph/.test(id) ? (/w06-joseph-01/.test(id) ? 'joseph-pit' : 'joseph-forgives') : /w06-(peace|lake)/.test(id) ? 'peace-be-still' : /furnace/.test(id) ? 'furnace' : /voyage|w05-storm|wreck/.test(id) ? 'storm-at-sea' : /flood/.test(id) ? 'flood' : /jonah/.test(id) ? 'jonah' : /jordan/.test(id) ? 'jordan' : /ark-/.test(id) ? 'ark-inside' : /manna/.test(id) ? 'red-sea' : /sea-|walls/.test(id) ? 'red-sea' : /carmel|fire-/.test(id) ? 'carmel' : /jericho/.test(id) ? 'jericho' : /gideon|jars/.test(id) ? 'gideon' : /daniel/.test(id) ? 'daniel' : 'goliath';
export const OPEN_WEEKS = 6;
export const WEEKS = {
  1: { stories: [['goliath', 'David and Goliath', 'David stands with his sling while Goliath towers behind him.'], ['jericho', 'The Fall of Jericho', 'Priests blow rams’ horns beside the walls of Jericho.']],
    days: [['d1', 'Mon', 'Show what you can do'], ['d2', 'Tue', 'Find what the text says'], ['d3', 'Wed', 'Headings and captions'], ['d4', 'Thu', 'Word parts'], ['d5', 'Fri', 'Prove it, then Quiz 1']] },
  2: { stories: [['gideon', 'Gideon’s Three Hundred', 'Gideon’s small band of men stand with jars and torches on a hillside at night.'], ['daniel', 'Daniel and the Lions', 'Daniel kneels calmly in a den with lions resting around him.']],
    days: [['d1', 'Mon', 'Says, I know, so'], ['d2', 'Tue', 'Feelings from actions and speech'], ['d3', 'Wed', 'Who is “he”, “they”, “it”?'], ['d4', 'Thu', 'Why did they do that?'], ['d5', 'Fri', 'Whose inference is better? Then Quiz 2']] },
  3: { stories: [['red-sea', 'Between the Walls of Water', 'Israelites walk between two great walls of water on dry ground.'], ['carmel', 'Fire on Mount Carmel', 'Elijah stands beside a stone altar as fire falls from a dark sky.']],
    days: [['d1', 'Mon', 'Context clues'], ['d2', 'Tue', 'Roots and affix chains'], ['d3', 'Wed', 'Idioms and expressions'], ['d4', 'Thu', 'Similes, metaphors and mood'], ['d5', 'Fri', 'Poetry questions, then Quiz 3']] },
  4: { stories: [['flood', 'How the Flood Came and Went', 'The ark floats on dark flood water with a dove above it.'], ['jonah', 'Jonah and the Great Fish', 'A huge fish rises from stormy water near a small ship.']],
    days: [['d1', 'Mon', 'Cause and effect'], ['d2', 'Tue', 'Reports: headings and topics'], ['d3', 'Wed', 'Procedures: the order of steps'], ['d4', 'Thu', 'Diagrams, captions, bold words'], ['d5', 'Fri', 'Non-fiction questions, then Quiz 4']] },
  5: { stories: [['storm-at-sea', 'Paul’s Voyage and Shipwreck', 'A wooden ship tilts in a storm at sea while sailors haul on ropes.'], ['furnace', 'Three Men and a Furnace', 'Three young men stand calmly in a glowing furnace with a fourth shining figure beside them.']],
    days: [['d1', 'Mon', 'Follow the clue chain'], ['d2', 'Tue', 'Sum it up in three sentences'], ['d3', 'Wed', 'How a character changes'], ['d4', 'Thu', 'The one-fact trap'], ['d5', 'Fri', 'Put the clues together, then Quiz 5']] },
  6: { stories: [['joseph-pit', 'Joseph: From Pit to Palace', 'A young man in a striped coat stands at the edge of a pit while camels approach across the desert.'], ['peace-be-still', 'Peace, Be Still', 'A small boat on a stormy lake, with a figure seen from behind raising one hand.']],
    days: [['d1', 'Mon', 'Cause chains'], ['d2', 'Tue', 'What drove Joseph?'], ['d3', 'Wed', 'Pictures that change'], ['d4', 'Thu', 'Defend it or challenge it'], ['d5', 'Fri', 'Near and far clues, then Quiz 6']] },
};
