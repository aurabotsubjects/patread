// Per-week settings shared by every screen.
export const pad = w => 'w' + String(w).padStart(2, '0');
// Which story picture a text uses.
export const sceneKey = id => /flood/.test(id) ? 'flood' : /jonah/.test(id) ? 'jonah' : /jordan/.test(id) ? 'jordan' : /ark-/.test(id) ? 'ark-inside' : /manna/.test(id) ? 'red-sea' : /sea-|walls/.test(id) ? 'red-sea' : /carmel|fire-/.test(id) ? 'carmel' : /jericho/.test(id) ? 'jericho' : /gideon|jars/.test(id) ? 'gideon' : /daniel/.test(id) ? 'daniel' : 'goliath';
export const OPEN_WEEKS = 4;
export const WEEKS = {
  1: { stories: [['goliath', 'David and Goliath', 'David stands with his sling while Goliath towers behind him.'], ['jericho', 'The Fall of Jericho', 'Priests blow rams’ horns beside the walls of Jericho.']],
    days: [['d1', 'Mon', 'Show what you can do'], ['d2', 'Tue', 'Find what the text says'], ['d3', 'Wed', 'Headings and captions'], ['d4', 'Thu', 'Word parts'], ['d5', 'Fri', 'Prove it, then Quiz 1']] },
  2: { stories: [['gideon', 'Gideon’s Three Hundred', 'Gideon’s small band of men stand with jars and torches on a hillside at night.'], ['daniel', 'Daniel and the Lions', 'Daniel kneels calmly in a den with lions resting around him.']],
    days: [['d1', 'Mon', 'Says, I know, so'], ['d2', 'Tue', 'Feelings from actions and speech'], ['d3', 'Wed', 'Who is “he”, “they”, “it”?'], ['d4', 'Thu', 'Why did they do that?'], ['d5', 'Fri', 'Whose inference is better? Then Quiz 2']] },
  3: { stories: [['red-sea', 'Between the Walls of Water', 'Israelites walk between two great walls of water on dry ground.'], ['carmel', 'Fire on Mount Carmel', 'Elijah stands beside a stone altar as fire falls from a dark sky.']],
    days: [['d1', 'Mon', 'Context clues'], ['d2', 'Tue', 'Roots and affix chains'], ['d3', 'Wed', 'Idioms and expressions'], ['d4', 'Thu', 'Similes, metaphors and mood'], ['d5', 'Fri', 'Poetry questions, then Quiz 3']] },
  4: { stories: [['flood', 'How the Flood Came and Went', 'The ark floats on dark flood water with a dove above it.'], ['jonah', 'Jonah and the Great Fish', 'A huge fish rises from stormy water near a small ship.']],
    days: [['d1', 'Mon', 'Cause and effect'], ['d2', 'Tue', 'Reports: headings and topics'], ['d3', 'Wed', 'Procedures: the order of steps'], ['d4', 'Thu', 'Diagrams, captions, bold words'], ['d5', 'Fri', 'Non-fiction questions, then Quiz 4']] },
};
