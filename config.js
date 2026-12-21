// Put image files in the art/ folder, then name them here. Empty = flat placeholder colour.
// Story art. weeks = the cover on each lantern tile; scenes = every story picture, by name.
export const scenes = {
  'goliath': 'art/scene-01-goliath.webp',
  'jericho': 'art/scene-02-jericho.webp',
  'gideon': 'art/scene-03-gideon.webp',
  'daniel': 'art/scene-04-daniel.webp',
  'red-sea': 'art/scene-05-red-sea.webp',
  'carmel': 'art/scene-06-carmel.webp',
  'flood': 'art/scene-07-flood.webp',
  'jonah': 'art/scene-08-jonah.webp',
  'jordan': 'art/scene-09-jordan.webp',
  'ark-inside': 'art/scene-10-ark-inside.webp',
  'storm-at-sea': 'art/scene-11-storm-at-sea.webp',
  'furnace': 'art/scene-12-furnace.webp',
  'joseph-pit': 'art/scene-13-joseph-pit.webp',
  'peace-be-still': 'art/scene-14-peace-be-still.webp',
  'fiery-chariots': 'art/scene-15-fiery-chariots.webp',
  'joseph-forgives': 'art/scene-16-joseph-forgives.webp',
  'rebuilding-wall': 'art/scene-17-rebuilding-wall.webp',
  'singers': 'art/scene-18-singers.webp',
  'peter-prison': 'art/scene-19-peter-prison.webp',
  'philippi': 'art/scene-20-philippi.webp',
  'esther': 'art/scene-21-esther.webp',
  'walking-on-water': 'art/scene-22-walking-on-water.webp',
  'burning-bush': 'art/scene-23-burning-bush.webp',
  'writing-on-wall': 'art/scene-24-writing-on-wall.webp',
  'whirlwind': 'art/scene-25-whirlwind.webp',
};
// Black-and-white line art for printed reading pages.
export const lineArt = {
  'goliath': 'art/line-goliath.webp',
  'jericho': 'art/line-jericho.webp',
  'gideon': 'art/line-gideon.webp',
  'daniel': 'art/line-daniel.webp',
  'red-sea': 'art/line-red-sea.webp',
  'carmel': 'art/line-carmel.webp',
  'flood': 'art/line-flood.webp',
  'jonah': 'art/line-jonah.webp',
  'jordan': 'art/line-jordan.webp',
  'ark-inside': 'art/line-ark-inside.webp',
  'storm-at-sea': 'art/line-storm-at-sea.webp',
  'furnace': 'art/line-furnace.webp',
  'joseph-pit': 'art/line-joseph-pit.webp',
  'peace-be-still': 'art/line-peace-be-still.webp',
  'fiery-chariots': 'art/line-fiery-chariots.webp',
  'joseph-forgives': 'art/line-joseph-forgives.webp',
  'rebuilding-wall': 'art/line-rebuilding-wall.webp',
  'singers': 'art/line-singers.webp',
  'peter-prison': 'art/line-peter-prison.webp',
  'philippi': 'art/line-philippi.webp',
  'esther': 'art/line-esther.webp',
  'walking-on-water': 'art/line-walking-on-water.webp',
  'burning-bush': 'art/line-burning-bush.webp',
  'writing-on-wall': 'art/line-writing-on-wall.webp',
  'whirlwind': 'art/line-whirlwind.webp',
};
export const art = { homeBanner: 'art/home-banner.webp', weeks: ['art/scene-01-goliath.webp', 'art/scene-03-gideon.webp', 'art/scene-05-red-sea.webp', 'art/scene-07-flood.webp', 'art/scene-11-storm-at-sea.webp', 'art/scene-13-joseph-pit.webp', 'art/scene-15-fiery-chariots.webp', 'art/scene-17-rebuilding-wall.webp', 'art/scene-19-peter-prison.webp', 'art/scene-22-walking-on-water.webp'] };

const names = ['logo', 'pip', 'pip-happy', 'pip-think', 'level-a', 'level-b', 'level-c', 'strand-comprehension', 'strand-vocabulary', 'strand-text-form', 'strand-critical', 'strand-connections', 'strand-demands'];
export const pics = Object.fromEntries(names.map(n => [n, `art/${n}.webp`]));

export const weeks = [
  'Read closely and find the evidence', 'Local inference in stories',
  'Words, figurative language and poetry', 'Non-fiction: explanation, report, procedural',
  'Complex inference', 'Complex inference across genres', 'Interpret and integrate',
  'Author’s purpose, opinion and persuasion', 'Critique and evaluate', 'Consolidate and rehearse'
];
