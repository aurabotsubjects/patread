# Builds content/w01-d1.json and review.html. Paragraphs split on blank lines, sentences on new lines; [F1] tags anchor facts.
import json,re,html,random

def parse(src):
    out,n=[],0
    for para in src.strip().split('\n\n'):
        p=[]
        for line in para.split('\n'):
            n+=1; m=re.match(r'(.*?)\s*(?:\[(.*)\])?$',line)
            p.append({'id':f's{n}','text':m[1],'facts':m[2].split(',') if m[2] else []})
        out.append(p)
    return out

G={'id':'w01-goliath-01','title':'The Giant in the Valley','genre':'narrative','scripture':['1 Samuel 17:1-11','1 Samuel 17:16'],'target':[150,230,330],
'facts':['The Philistines gathered for war at Sokoh','The two armies stood on two hills with the Valley of Elah between','Goliath was a champion from Gath','He was six cubits and a span tall','He wore heavy bronze armour','His spear was huge and a shield-bearer went ahead','He challenged Israel to send one man','The losing side would serve the winners','Saul and Israel were dismayed and terrified','He came every morning and evening for forty days'],
'A':'''The Philistines were ready for war. [F1]
They gathered near a town called Sokoh and set up camp at Ephes Dammim. [F1]
King Saul and the men of Israel got ready to fight them.
One army stood on one hill. [F2]
The other army stood on another hill. [F2]
Between them lay the Valley of Elah. [F2]

Then out came a giant!
His name was Goliath, and he was a champion from Gath. [F3]
He was six cubits and a span tall. [F4]
That is about three metres!
He wore a bronze helmet, heavy bronze armour and bronze guards on his legs. [F5]
A bronze javelin hung on his back. [F5]
His spear was as thick as a weaver's rod, with a heavy iron point. [F6]
A man carried his shield in front of him. [F6]

"Choose a man to fight me!" he shouted. [F7]
"If he kills me, we will serve you. [F8]
If I kill him, you will serve us." [F8]
"I dare you today!" he roared. [F7]

King Saul and all his men were very upset and very afraid. [F9]
Every morning and every evening, for forty days, Goliath came back. [F10]''',
'B':'''Listen, for this is how the trouble began.
The Philistines gathered their army for war at Sokoh, in the land of Judah, and pitched their camp at Ephes Dammim, between Sokoh and Azekah. [F1]
King Saul called the men of Israel together, and they made their battle line in the Valley of Elah.

The Philistines held one hill and Israel held another, with the valley lying between them like a great green ditch that nobody cared to cross. [F2]

And then a champion walked out of the Philistine camp. [F3]
His name was Goliath, and he came from Gath. [F3]
He stood six cubits and a span, which is about three metres, so you would have had to tip your head right back to see his face. [F4]

On his head was a bronze helmet. [F5]
He wore a coat of bronze scales that weighed about as much as a grown man, and bronze guards covered his legs. [F5]
A bronze javelin was slung across his back. [F5]
The shaft of his spear was like a weaver's rod, its iron point was terribly heavy, and his shield-bearer marched ahead of him. [F6]

"Why do you line up for battle?" he bellowed. [F7]
"Choose one man and send him down to me! [F7]
If he can kill me, we will be your servants. [F8]
But if I kill him, you will serve us. [F8]
This day I defy the armies of Israel!" [F7]

When Saul and all Israel heard it, they were dismayed and terrified. [F9]
Nor was it over by supper time.
Every morning and every evening, for forty long days, the giant came out and took his stand. [F10]''',
'C':'''Now you may think you have had a bad week, but I doubt whether you have ever had forty mornings in a row that began with a giant.
It started when the Philistines mustered their forces for war at Sokoh, which belonged to Judah, and made camp at Ephes Dammim, between Sokoh and Azekah. [F1]
Saul and the Israelites answered by gathering in the Valley of Elah and drawing up their battle line to meet them.

Picture two hills glaring at one another, the Philistines bristling on the one and Israel waiting on the other, and between them a valley which suddenly seemed very wide and very empty. [F2]

It did not stay empty.
Out of the Philistine camp strode their champion, Goliath of Gath. [F3]
His height was six cubits and a span, something like three metres, so that the tallest soldier in Israel would have felt like a small boy beside him. [F4]

He seemed less like a man than a walking wall of metal: a bronze helmet on his head, a coat of bronze scale armour weighing about fifty-eight kilograms, bronze guards upon his legs and a bronze javelin slung on his back. [F5]
His spear shaft was like a weaver's rod, its iron point alone weighed about seven kilograms, and ahead of him went a man whose whole business was to carry his shield. [F6]

He planted himself there and shouted across to the ranks of Israel.
"Why do you come out and line up for battle?" he cried. [F7]
"Am I not a Philistine, and are you not Saul's servants?
Choose a man and let him come down to me. [F7]
If he is able to fight me and strike me dead, we will be your subjects; but if I overcome him and kill him, you shall be ours and serve us. [F8]
I defy the armies of Israel this very day! [F7]
Give me a man, and let us fight each other!" [F7]

Courage is a curious thing, and it can leak away very quickly.
When Saul and all the Israelites heard those words, they were dismayed and terrified. [F9]
And the worst of it was that he did not go away.
Morning and evening, for forty days, the Philistine came forward and took his stand, and there he waited. [F10]''',
'ledger':['Narrator: direct address to the reader and the opening remarks about a bad week and courage (B, C).','Comparisons added for colour: green ditch, tipping your head back, glaring hills, small boy, wall of metal. "Green" is scene detail, not in the text.','Unit conversions are approximate: about 3 m, 58 kg, 7 kg. "As much as a grown man" is a comparison.','Variant: some ancient manuscripts give four cubits and a span (about 2 m).','Speech is closely paraphrased. NIV wording is not copied on purpose; check this against your copy.'],
'q':[['R','Which town was Goliath from?','Gath',[('Sokoh','word-match'),('Azekah','word-match'),('Elah','true-but-irrelevant')],['F3'],['Gath']],
['R','What lay between the two armies?','A valley',[('A river','not-in-text'),('A town wall','not-in-text'),('A third hill','word-match')],['F2'],['Valley','valley']],
['LI',"Why does the writer compare the spear to a weaver's rod?",'To show how thick it was',[('To show Goliath made cloth','word-match'),('To show how light it was','opposite'),('To show it was very old','not-in-text')],['F6'],['weaver']],
['LI','Why did Goliath shout "Choose a man"?','He wanted one soldier to fight him',[('He wanted a new servant','word-match'),('He wanted to make peace','opposite'),('He wanted to meet King Saul','not-in-text')],['F7'],['Choose']],
['I&I','What is the main idea of this story?','A giant’s challenge filled Israel with fear',[('A giant wore bronze armour','one-fact'),('Two armies camped on hills','one-fact'),('Israel won a great battle','not-in-text')],['F7','F9','F10'],['giant','Goliath','afraid','terrified','dismayed','forty']]]}

R={'id':'w01-armour-01','title':'Goliath’s Armour: What the Bible Says','genre':'report','scripture':['1 Samuel 17:4-7'],'target':[110,180,280],
'headings':['The man','Armour','Weapons and shield'],
'facts':['Goliath was a Philistine champion from Gath','He was about three metres tall','His helmet was bronze','His scale armour weighed about 58 kg','Bronze guards protected his legs','He carried a bronze javelin on his back','His spear shaft was like a weaver’s rod','The iron spear point weighed about 7 kg','A shield-bearer went ahead of him'],
'A':'''Goliath was the champion of the Philistines. [F1]
A champion was their best fighter.
He came from Gath. [F1]
He was about three metres tall. [F2]

He wore a helmet made of bronze. [F3]
Bronze is a strong metal.
His coat was covered in bronze scales. [F4]
It weighed about 58 kilograms. [F4]
He had bronze guards on his legs. [F5]

He carried a bronze javelin on his back. [F6]
A javelin is a throwing spear.
His big spear had a shaft like a weaver's rod. [F7]
Its iron point weighed about seven kilograms. [F8]
Another man walked in front, carrying his shield. [F9]
The Bible tells us what he wore and what he carried.
Think how big he must have looked!''',
'B':'''The Bible describes Goliath carefully. [F1]
He was a champion, or chosen fighter, who came out of the Philistine camp, and his home was Gath. [F1]
His height was six cubits and a span, which is about three metres. [F2]

Goliath was well protected.
A bronze helmet covered his head. [F3]
On his body he wore a coat of scale armour, made of many small pieces of bronze that overlapped like the scales of a fish. [F4]
This coat alone weighed five thousand shekels, or about 58 kilograms. [F4]
Guards of bronze, called greaves, protected his legs. [F5]

He also carried dangerous weapons.
A bronze javelin was slung on his back. [F6]
His spear had a shaft like a weaver's rod, the long wooden beam on a loom. [F7]
The point of the spear was made of iron and weighed six hundred shekels, or about seven kilograms. [F8]
Finally, a shield-bearer went ahead of him. [F9]
Notice how very much of it was solid metal.
Imagine the weight he carried as he walked out between the two armies, and how the sun might have flashed on all that bronze.
The soldiers of Israel could see that this was no ordinary fighter.''',
'C':'''When the Bible introduces Goliath, it does something unusual: it stops the story and takes a long, slow look at him, from the top of his head to the tip of his spear.
He was the champion of the Philistines, the warrior who came out to fight on their behalf, and he was from the city of Gath. [F1]
His height is recorded as six cubits and a span, which is approximately three metres, far above an ordinary soldier. [F2]

His protection was almost entirely bronze, a tough metal made mainly from copper.
He wore a bronze helmet upon his head. [F3]
His body was covered by a coat of scale armour, in which small metal plates overlapped so that a blade would struggle to find a way between them. [F4]
The coat weighed five thousand shekels, roughly 58 kilograms, which means that simply wearing it required enormous strength. [F4]
Bronze greaves shielded his legs. [F5]

His weapons were equally formidable.
Slung across his back was a bronze javelin, a lighter spear designed for throwing. [F6]
In addition, he had a great spear whose shaft resembled a weaver's rod, the stout beam of a loom. [F7]
Its point was not bronze but iron, and that point by itself weighed six hundred shekels, about seven kilograms. [F8]
Last of all, a shield-bearer walked in front of him, so that any attacker would have to get past a shield before even reaching the man. [F9]

Taken together, these details show why the soldiers of Israel saw no ordinary opponent. [F4,F7]
It is worth pausing over these numbers.
The writer could simply have called him big and hurried on, but instead he gives heights and weights, so that we feel the size of the problem before anyone tries to solve it.''',
'ledger':['Narrator and hedged additions: closing remarks about his size, the metal, sunlight on bronze and why the numbers are given.','Explanations added for readers: champion, bronze, javelin, greaves, scale armour, loom.','Unit conversions are approximate.','Opinion or inference: "enormous strength", "a blade would struggle", and the final sentence in C.','Variant: some ancient manuscripts give a smaller height.'],
'q':[['R','Which part of Goliath’s gear was made of iron?','The point of his spear',[('The helmet on his head','word-match'),('The guards on his legs','true-but-irrelevant'),('The coat made of scales','not-in-text')],['F8'],['iron']],
['R','What did Goliath carry on his back?','A javelin',[('A shield','true-but-irrelevant'),('A sword','not-in-text'),('A loom','word-match')],['F6'],['back']],
['LI','What does the word "champion" mean in this text?','A fighter who battles for his side',[('A man who has won a race','not-in-text'),('A man who carries a shield','word-match'),('A king who leads an army','not-in-text')],['F1'],['champion']],
['LI','What can you tell from the weight of the coat?','Goliath was very strong',[('Goliath was very quick','not-in-text'),('The coat was made of cloth','opposite'),('The shield-bearer wore it','word-match')],['F4'],['58']],
['CI','Why would Goliath be hard to attack?','He had both armour and a shield in front',[('He had only a helmet for cover','one-fact'),('He stayed hidden inside his camp','not-in-text'),('He had no weapons to slow him','opposite')],['F3','F4','F5','F9'],['bronze','shield']]]}

random.seed(1); errors=[]; texts=[]; page=[]
for t in (G,R):
    levels={l:parse(t[l]) for l in 'ABC'}; qs=[]
    for l,tg in zip('ABC',t['target']):
        sents=[s for p in levels[l] for s in p]; n=sum(len(s['text'].split()) for s in sents)
        print(t['id'],l,n,'words, target',tg)
        for i,_ in enumerate(t['facts'],1):
            if not any(f'F{i}' in s['facts'] for s in sents): errors.append(f"{t['id']} {l} misses F{i}")
    for i,(ty,stem,right,wrong,facts,clues) in enumerate(t['q'],1):
        opts=[{'text':right,'correct':True}]+[{'text':a,'trap':b} for a,b in wrong]; random.shuffle(opts)
        for k,o in zip('ABCD',opts): o['key']=k
        ev={}
        for l in 'ABC':
            hit=[s for p in levels[l] for s in p if set(s['facts'])&set(facts)]
            found=[c for c in clues if any(c in s['text'] for s in hit)]
            if not hit or not found: errors.append(f"{t['id']} q{i} no evidence/clue at {l}")
            ev[l]={'spans':[{'sentence':s['id'],'from':0,'to':-1} for s in hit],'clues':found}
        if len(opts)!=4: errors.append(f"q{i} needs 4 options")
        qs.append({'id':f"{t['id']}-q{i:02}",'passage':t['id'],'type':ty,'strands':['TD1'],'stem':stem,'options':opts,'evidence':ev,'levelsAvailable':list('ABC')})
    texts.append({**{k:t[k] for k in ('id','title','genre','scripture')},'headings':t.get('headings'),'week':1,'reviewed':None,
      'anchorFacts':{f'F{i}':f for i,f in enumerate(t['facts'],1)},'levels':levels,'ledger':t['ledger'],'questions':qs})
    e=html.escape
    page.append(f"<h2>{e(t['title'])}</h2><p>{', '.join(t['scripture'])}</p>")
    for l in 'ABC':
        page.append(f'<h3>Level {l}</h3>')
        for j,p in enumerate(levels[l]):
            if t.get('headings') and j<3: page.append(f"<h4>{t['headings'][j]}</h4>")
            page.append('<p>'+' '.join(f"<sup>{s['id'][1:]}</sup>{e(s['text'])}" for s in p)+'</p>')
    page.append('<h3>Beyond the text</h3><ul>'+''.join(f'<li>{e(x)}</li>' for x in t['ledger'])+'</ul><h3>Questions</h3><ol>')
    for q in qs:
        page.append(f"<li>{e(q['stem'])} ({q['type']})<br>"+'<br>'.join(f"{o['key']}. {e(o['text'])}{' ✔' if o.get('correct') else ''}" for o in q['options'])+'</li>')
    page.append('</ol><p>Checked against Scripture by: ______________ on ________</p>')
if errors: raise SystemExit('\n'.join(errors))
json.dump(texts,open('content/w01-d1.json','w'),ensure_ascii=False,indent=1)
open('review.html','w').write('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Monday review</title><style>body{font:18px/1.6 system-ui;max-width:44rem;margin:auto;padding:1rem;background:#fff;color:#14101f}li{margin-bottom:1rem}</style><h1>Week 1 Monday: Scripture review</h1>'+''.join(page))
print('Validator passed')
