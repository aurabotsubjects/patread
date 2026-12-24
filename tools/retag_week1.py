# Retags the Week 1 quiz by what each question tests (it was tagged CS5.3 throughout).
# Run after tools/week1.py if that script is ever run again: python3 tools/retag_week1.py
import json
P = 'content/w01-quiz.json'
VOCAB = {'w01-quiz-lot-q04', 'w01-quiz-amalek-q04'}   # “attacked” and “steady” in context
MAP = {'R': ['TD1'], 'LI': ['CS5.1', 'CS5.3'], 'CI': ['CS5.3'], 'I&I': ['CS6.2']}
bank = json.load(open(P, encoding='utf8'))
for t in bank:
    for q in t['questions']:
        q['strands'] = ['V5.1', 'CS5.1'] if q['id'] in VOCAB else MAP[q['type']]
json.dump(bank, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
from collections import Counter
print(Counter(tuple(q['strands']) for t in bank for q in t['questions']))
