# Week 10 content: consolidate and rehearse. Run from the tools folder: python3 week10.py
import json,html,re
from collections import Counter
from week10_d1 import L1,L2
from week10_p1 import PRACTICE1
from week10_p2 import PRACTICE2
from week10_q import QUIZ
import random
def balance(name,ts):   # spread the correct letter evenly; the quiz does not shuffle options
    qq=[q for t in ts for q in t['questions']]; keys=list('ABCD'*len(qq))[:len(qq)]; random.Random(name).shuffle(keys)
    for q,k in zip(qq,keys):
        right=next(o for o in q['options'] if o.get('correct')); rest=[o for o in q['options'] if o is not right]
        rest.insert('ABCD'.index(k),right)
        for letter,o in zip('ABCD',rest): o['key']=letter
        q['options']=rest
files={'w10-d1':[L1,L2],'w10p1-quiz':PRACTICE1,'w10p2-quiz':PRACTICE2,'w10-quiz':QUIZ}
traps={'word-match','one-fact','opposite','true-but-irrelevant','wrong-tone','not-in-text','too-extreme'}
e=html.escape; errors=[]; warn=[]
page=['<!doctype html><meta charset="utf-8"><title>Week 10 review</title><body style="font:18px/1.6 system-ui;max-width:44rem;margin:auto"><h1>Week 10: Scripture review</h1>']
for name,ts in files.items():
    balance(name,ts)
    json.dump(ts,open(f'../content/{name}.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
    for t in ts:
        for l,(lo,hi) in {'A':(110,180),'B':(190,300),'C':(280,450)}.items():
            S=[s for p in t['levels'][l] for s in p]; n=sum(len(s['text'].split()) for s in S)
            if not lo<=n<=hi: errors.append(f"{t['id']} {l}: {n} words")
            for f in t['anchorFacts']:
                if not any(f in s['facts'] for s in S): errors.append(f"{t['id']} {l}: missing {f}")
            br='<br>' if t['genre']=='poem' else ' '
            page.append(f"<h2>{e(t['title'])} ({l})</h2><p>{e(', '.join(t['scripture']))}</p>"+''.join('<p>'+br.join(f"<sup>{s['id'][1:]}</sup>{e(s['text'])}" for s in p)+'</p>' for p in t['levels'][l]))
        page.append('<h3>Beyond the text</h3><ul>'+''.join(f'<li>{e(x)}</li>' for x in t['ledger'])+'</ul><h3>Questions</h3><ol>'+''.join(f"<li>{e(q['stem'])} ({q['type']})<br>"+' · '.join(('<b>✔ ' if o.get('correct') else '')+e(o['text'])+('</b>' if o.get('correct') else '') for o in q['options'])+'</li>' for q in t['questions'])+'</ol><p>Checked against Scripture by: ________ on ______</p>')
        for q in t['questions']:
            o=q['options']
            if len(o)!=4 or sum(bool(x.get('correct')) for x in o)!=1 or any(not x.get('correct') and x.get('trap') not in traps for x in o): errors.append(q['id']+': bad options')
            for l in 'ABC':
                if not q['evidence'][l]['spans']: errors.append(f"{q['id']} {l}: no evidence")
                elif not q['evidence'][l]['clues']: warn.append(f"{q['id']} {l}: no clue word")
open('../review-week10.html','w',encoding='utf8').write(''.join(page))
for name,ts in files.items():
    qq=[q for t in ts for q in t['questions']]
    right=lambda q: next(o['text'] for o in q['options'] if o.get('correct'))
    print(name,len(qq),dict(Counter(q['type'] for q in qq)),'vocab',sum(any(s[0]=='V' for s in q['strands']) for q in qq),
      'keys',dict(sorted(Counter(o['key'] for q in qq for o in q['options'] if o.get('correct')).items())),
      'longest',sum(all(len(right(q))>len(o['text']) for o in q['options'] if not o.get('correct')) for q in qq))
print('\n'.join(warn)); print('\n'.join(errors) or 'Validator passed')
raise SystemExit(bool(errors))
