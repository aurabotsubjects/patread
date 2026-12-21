// Put image files in the art/ folder, then name them here. Empty = flat placeholder colour.
export const art = { homeBanner: 'art/home-banner.webp', weeks: Array(10).fill('') };

const names = ['logo', 'pip', 'pip-happy', 'pip-think', 'level-a', 'level-b', 'level-c', 'strand-comprehension', 'strand-vocabulary', 'strand-text-form', 'strand-critical', 'strand-connections', 'strand-demands'];
export const pics = Object.fromEntries(names.map(n => [n, `art/${n}.webp`]));

export const weeks = [
  'Read closely and find the evidence', 'Local inference in stories',
  'Words, figurative language and poetry', 'Non-fiction: explanation, report, procedural',
  'Complex inference', 'Complex inference across genres', 'Interpret and integrate',
  'Author’s purpose, opinion and persuasion', 'Critique and evaluate', 'Consolidate and rehearse'
];
