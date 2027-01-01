# Fixes from checking the content against the build spec. Run from the tools folder after regenerating Week 1-4 content:
#   python3 audit_fixes.py
# 1) lengthens one wrong option where the right answer was noticeably the longest (Weeks 1-4)
# 2) makes the Week 4 quiz mix match the spec
# 3) adds sentences to Week 9 versions that were under the word-count range
# Safe to run more than once.
import json,glob
NEW='''
w01-goliath-01-q04|B|He wanted to sit and talk with King Saul
w01-goliath-01-q05|B|Two armies set up camp on two hills to rest
w01-armour-01-q03|A|A man who carries the shield in front
w01-armour-01-q05|C|He stayed hidden deep inside his own camp
w01-jericho-01-q05|D|The priests had lost their rams’ horns on the way
w01-jericho-02-q03|A|They marched round the city only one time
w01-jericho-02-q05|D|It is the title given to the whole of the story
w01-quiz-rahab-q04|A|The city wall had already fallen down flat
w01-quiz-rahab-q05|D|The king of Jericho had ordered her to ask them
w01-quiz-moses-q02|D|A small boat with a cloth sail
w01-quiz-moses-q03|D|She did not care what happened to the baby at all
w01-quiz-moses-q05|A|A princess went down to the river to wash one day
w01-quiz-lot-q03|A|To go and visit the far-off place called Dan
w01-quiz-lot-q04|C|They shared out all the goods among the men
w01-quiz-lot-q05|A|Four kings went to war against five other kings
w01-quiz-amalek-q03|A|They wanted to bring the battle to a stop
w01-quiz-amalek-q05|D|Amalek’s army ran away as soon as it began
w02-gideon-01-q03|D|They wanted to go and drink water at the spring
w02-gideon-01-q04|C|Gideon wanted the whole army to wash themselves
w02-gideon-01-q05|D|By fighting day and night without stopping to rest
w02-jars-01-q01|A|A jar full of water and a burning torch
w02-jars-01-q03|D|Because he wanted to stay hidden from the camp guards
w02-jars-01-q05|D|Gideon went ahead and fought all the camp guards alone
w02-daniel-01-q04|B|They wanted to make Daniel’s work much easier for him
w02-daniel-01-q05|A|He had not yet heard anything about the new law at all
w02-daniel-02-q01|D|He wanted to punish the officials for speaking to him
w02-daniel-02-q05|B|The heavy stone kept the lions far away from him
w02-daniel-03-q02|B|He wanted to hear Daniel saying his prayers
w02-quiz-saul-q02|A|He was afraid that Saul had seen him do it
w02-quiz-saul-q03|B|To prove that he was skilled at making robes
w02-quiz-saul-q05|B|He was sad because the cave was so cold and dark for them
w02-quiz-jacob-q01|B|He pulled Jacob by the leg across the river
w02-quiz-jacob-q03|C|Because the man did not like the sound of the name he had before
w02-quiz-jacob-q05|D|He wanted to cross the river all by himself
w02-quiz-axe-q01|D|A boat that had been borrowed
w02-quiz-axe-q04|A|Elisha had thrown it back up to him
w02-quiz-axe-q05|B|Elisha was angry that the man had borrowed the axe
w02-quiz-naaman-q03|A|He thought that the River Jordan was much too far away to travel to
w02-quiz-naaman-q04|D|Naaman should wait until a better prophet came along
w02-quiz-naaman-q05|C|Elisha coming out of his house to speak to him
w03-sea-01-q02|B|They were very hungry and tired
w03-sea-01-q03|A|A bright flag that the people of Israel followed
w03-sea-01-q04|D|Be quiet, lie down and go to sleep
w03-sea-01-q05|A|It lifted the people up and carried them over to the other side of the sea
w03-sea-02-q01|A|A large army with bright and shining armour
w03-sea-02-q03|A|The sea moved away to a brand new place
w03-sea-02-q04|D|They thought Israel’s army was much bigger than theirs
w03-sea-02-q05|A|Pharaoh had sent a message asking them to come back to Egypt
w03-carmel-01-q01|C|To agree with both of the sides
w03-carmel-01-q02|D|Four hundred altogether
w03-carmel-01-q05|B|They stopped calling as soon as Elijah began to speak
w03-fire-01-q03|A|To explain how wild animals drink water
w03-fire-01-q05|A|The dry wood caught alight from one small spark
w03-walls-01-q01|D|The sea was crowded with carts and busy traffic
w03-walls-01-q03|D|To show that the people were swimming under the water
w03-walls-01-q05|A|They were calm at first and grew more fearful by the very end
w03-quiz-ravens-q02|A|The brook was about to dry up, and Elijah would need to find water somewhere else
w03-quiz-ravens-q03|A|Elijah was always very hungry at those times
w03-quiz-ravens-q04|D|He asked the ravens to bring him money as well
w03-quiz-loaves-q02|A|The boy did not want to share his food with any of them
w03-quiz-loaves-q03|C|There was a real wooden table set up on the side of the hill
w03-quiz-loaves-q05|C|Boys should not carry their own lunch to big meetings
w03-quiz-net-q05|D|They were so afraid of him that they ran away and did not come back
w03-quiz-basket-q01|A|The gates of the city were always shut tight during the night
w03-quiz-basket-q04|C|It was only a joke that nobody in the city took very seriously
w03-quiz-basket-q05|B|The men watching at the gate found him
w04-flood-01-q01|C|The ark was much warmer and drier than his own house
w04-flood-01-q04|D|It wanted to bring Noah a fresh olive leaf
w04-jonah-01-q03|A|So the writer can give an opinion before giving any facts
w04-jordan-01-q01|A|A tall pillar of fire in the sky
w04-jordan-01-q02|A|Because the priests were walking very slowly
w04-jordan-01-q04|D|Joshua told all the people to get themselves ready for the journey
w04-jordan-01-q05|A|The officers dug a deep trench to drain the river
w04-ark-01-q02|D|They are the names of the important people who are in the story
w04-ark-01-q03|C|What kind of tree the wood for the ark came from and how old it was
w04-manna-01-q01|D|Deep pools of fresh water
w04-manna-01-q03|D|Because the thin flakes melted faster that day
w04-manna-01-q04|B|It grew too heavy to carry home later
w04-manna-01-q05|B|Those who gathered the most became rich and sold it
w04-quiz-tunnel-q02|B|So the people in the city would have no water
w04-quiz-tunnel-q03|A|He asked the enemy army to share their water with the city
w04-quiz-tunnel-q04|A|To show that the writer is angry with the people
w04-quiz-tunnel-q05|A|Jerusalem was first built right next to a wide river
w04-quiz-passover-q03|C|They were about to go out to a great feast with their neighbours
w04-quiz-passover-q04|A|It was given to the priests, who kept it in the temple for a month
w04-quiz-widow-q03|B|To build a strong fence all the way round her house
w04-quiz-widow-q04|A|She was very much afraid of what the Lord might do
w04-quiz-widow-q05|A|They were taken away by someone else in the night
w04-quiz-chariots-q04|B|He wanted to guard the fields of Egypt from them
w04-quiz-chariots-q05|C|To hide from the reader how many chariots there were
'''
new={(i,k):t for i,k,t in (l.split('|') for l in NEW.strip().split('\n'))}
done=0
for f in glob.glob('../content/w0[1-4]*.json'):
    data=json.load(open(f,encoding='utf8'))
    for t in data:
        for q in t['questions']:
            for o in q['options']:
                if (q['id'],o['key']) in new:
                    assert not o.get('correct'),q['id']; o['text']=new[q['id'],o['key']]; done+=1
    json.dump(data,open(f,'w',encoding='utf8'),ensure_ascii=False,indent=1)
assert done==len(new),(done,len(new))
print('updated',done)

def rows(sp): return [{'sentence':s,'from':0,'to':-1} for s in sp.split()]
def question(q,type,strands,stem,opts,right,clue,spans):
    q.update(type=type,strands=strands,stem=stem)
    q['options']=[dict({'text':t,'key':k},**({'correct':True} if k==right else {'trap':trap})) for k,(t,trap) in zip('ABCD',opts)]
    q['evidence']={l:{'spans':rows(spans[l]),'clues':clue} for l in 'ABC'}

f='../content/w04-quiz.json'; data=json.load(open(f,encoding='utf8'))
for t in data:
    for q in t['questions']:
        if q['id']=='w04-quiz-tunnel-q04':
            question(q,'LI',['V5.1'],'What does it mean that Hezekiah “channelled” the water?',
              [('He stopped the water from flowing at all','opposite'),('He sent it along a path made for it','right'),('He carried it into the city in large jars','not-in-text'),('He gave it to the army from Assyria','opposite')],
              'B',['channelled'],{'A':'s10 s11','B':'s9 s10','C':'s11 s12'})
        if q['id']=='w04-quiz-passover-q05':
            question(q,'I&I',['CS6.2'],'What is the main purpose of this passage?',
              [('To tell a story about one family’s journey','not-in-text'),('To show how to raise healthy young lambs','one-fact'),('To tell people how to prepare the meal, step by step','right'),('To persuade people to travel only at night','not-in-text')],
              'C',['how to prepare'],{'A':'s1','B':'s1','C':'s1'})
        if q['id']=='w04-quiz-chariots-q05':
            question(q,'CI',['CS5.3'],'How can a reader tell that Pharaoh meant to use great force?',
              [('He made his own chariot ready and stayed at home','opposite'),('He sent one messenger to speak to the Israelites','not-in-text'),('He waited by the sea for the Israelites to return','not-in-text'),('He took his best chariots and all the others too','right')],
              'D',['six hundred','all'],{'A':'s4 s5','B':'s3','C':'s5'})
json.dump(data,open(f,'w',encoding='utf8'),ensure_ascii=False,indent=1)

# (file, passage, level, paragraph, after-sentence-text-start or None for end of paragraph, new sentence)
ADD=[
('w09-d3','w09-escapes-01','A',1,'At midnight','The other prisoners listened.'),
('w09-d3','w09-escapes-01','B',0,None,'Herod had meant to bring him out to the people after the Passover.'),
('w09-d3','w09-escapes-01','B',1,'Paul and Silas','The other prisoners could hear every word.'),
('w09-d3','w09-escapes-01','C',1,'Paul and Silas','Even the other prisoners, we are told, were listening to them.'),
('w09-d3','w09-escapes-01','C',1,'They remain','When the trembling jailer asked what he must do to be saved, they told him to believe in the Lord Jesus.'),
('w09-d4','w09-haman-01','B',2,None,'The king and Haman sat down to drink, but the city of Susa was confused.'),
('w09-d4','w09-haman-01','B',0,None,'Haman even had lots cast to choose the day for carrying out his plan.'),
('w09-d4','w09-haman-01','C',0,'Mordecai the Jew','Day after day the king’s servants asked Mordecai why he ignored the king’s command, and in the end they told Haman, to see whether Mordecai’s reason would be allowed to stand.'),
('w09-d4','w09-haman-01','C',0,None,'Before the king was told anything, Haman had lots cast, month by month, to settle the day for his plan.'),
('w09-d4','w09-haman-01','C',2,None,'The city of Susa, however, was left bewildered.'),
('w09-d4','w09-haman-01','C',2,None,'Notice what Haman’s report leaves out: it gives no name, not Mordecai’s and not even that of the Jews, and it says nothing at all about a bow that was never made.'),
('w09-d4','w09-esther-01','C',0,None,'He even sent her a copy of the decree, so that she would understand exactly what had been ordered.'),
('w09-d4','w09-esther-01','C',-1,None,'It was a quiet first step in a desperate matter, and a patient one.'),
('w09-quiz','w09-quiz-ephesus','C',-1,'that courts stood','that any other matter could be settled in the regular, lawful assembly,'),
('w09-quiz','w09-quiz-spies','C',0,'"Be courageous,"','So they went up and explored the land, from the wilderness of Zin as far as Rehob.'),
('w09-quiz','w09-quiz-spies','C',-1,None,'Still the people talked of stoning them, until the glory of the Lord appeared at the Tent of Meeting.'),
('w09-quiz','w09-quiz-spies','C',-1,None,'All had seen the same land; what differed was whether they trusted the Lord to give it to them.'),
('w09-quiz','w09-quiz-tertullus','C',-2,'One thing','He held, too, the hope that God would raise the dead, both the just and the unjust,'),
('w09-quiz','w09-quiz-tertullus','C',-2,'He held, too','and he took great care always to keep a clear conscience before both God and people.'),
]
for name,pid,level,para,after,text in ADD:
    f=f'../content/{name}.json'; data=json.load(open(f,encoding='utf8'))
    t=next(t for t in data if t['id']==pid); paras=t['levels'][level]; p=paras[para]
    if any(s['text']==text for x in paras for s in x): continue
    hit=[i for i,s in enumerate(p) if after and after in s['text']]
    assert after is None or hit,(pid,level,after,[s['text'] for s in p])
    at=len(p) if after is None else hit[0]+1
    p.insert(at,{'id':'new','text':text,'facts':[]})
    ids={}; n=0
    for x in paras:
        for s in x:
            n+=1
            if s['id']!='new': ids[s['id']]=f's{n}'
            s['id']=f's{n}'
    for q in t['questions']:
        for span in q['evidence'].get(level,{}).get('spans',[]): span['sentence']=ids[span['sentence']]
    if name=='w09-d4' and pid=='w09-haman-01': t['scripture']=['Esther 3:1-15']
    json.dump(data,open(f,'w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok')

# Rebuild the Scripture review pages for the two weeks changed above.
import html
e=html.escape
for w in (4,9):
    page=[f'<!doctype html><meta charset="utf-8"><title>Week {w} review</title><body style="font:18px/1.6 system-ui;max-width:44rem;margin:auto"><h1>Week {w}: Scripture review</h1>']
    for name in ['d1','d2','d3','d4','d5','quiz']:
        for t in json.load(open(f'../content/w{w:02}-{name}.json',encoding='utf8')):
            br='<br>' if t['genre']=='poem' else ' '
            for l in 'ABC':
                page.append(f"<h2>{e(t['title'])} ({l})</h2><p>{e(', '.join(t['scripture']))}</p>"+''.join('<p>'+br.join(f"<sup>{s['id'][1:]}</sup>{e(s['text'])}" for s in p)+'</p>' for p in t['levels'][l]))
            page.append('<h3>Beyond the text</h3><ul>'+''.join(f'<li>{e(str(x))}</li>' for x in t['ledger'])+'</ul><h3>Questions</h3><ol>'+''.join(f"<li>{e(q['stem'])} ({e(q['type'])})<br>"+' · '.join(('<b>✔ '+e(o['text'])+'</b>') if o.get('correct') else e(o['text']) for o in q['options'])+'</li>' for q in t['questions'])+'</ol><p>Checked against Scripture by: ________ on ______</p>')
    open(f'../review-week{w}.html','w',encoding='utf8').write(''.join(page))

# Passages with more than 8 key facts: join the two closest ones and renumber, so each has 5 to 8.
MERGE={'w01-goliath-01':[(5,6),(7,8)],'w01-armour-01':[(3,5)],'w02-daniel-02':[(4,5)],'w04-flood-01':[(3,4)],
 'w05-voyage-01':[(5,6)],'w05-wreck-01':[(6,7)],'w05-quiz-saul':[(4,5)],'w06-joseph-01':[(1,2)],'w06-joseph-02':[(4,5)],
 'w06-joseph-03':[(2,3)],'w07-quiz-samuel':[(3,4)],'w07-quiz-zac':[(1,2)],'w08-singers-01':[(2,3)],'w08-quiz-joshua':[(3,4)],'w09-peter-01':[(7,8)]}
for f in glob.glob('../content/*.json'):
    data=json.load(open(f,encoding='utf8')); changed=False
    for t in data:
        old=t['anchorFacts']
        if t['id'] not in MERGE or len(old)<=8: continue
        into={f'F{b}':f'F{a}' for a,b in MERGE[t['id']]}
        keep=[k for k in old if k not in into]; new={k:f'F{i+1}' for i,k in enumerate(keep)}
        t['anchorFacts']={new[k]:'; '.join([old[k]]+[old[b] for b,a in into.items() if a==k]) for k in keep}
        for p in t['levels'].values():
            for s in (s for para in p for s in para): s['facts']=list(dict.fromkeys(new[into.get(x,x)] for x in s['facts']))
        changed=True
    if changed: json.dump(data,open(f,'w',encoding='utf8'),ensure_ascii=False,indent=1)
