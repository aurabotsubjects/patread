# Week 4 content: non-fiction (explanation, report, procedural). Key words are written **like this**. Same format as week1.py. Sentences split by "|", a trailing ~1,2 tags anchor facts.
import json,random,html,sys
sys.path.insert(0,'.')
SM={'R':['TD1'],'LI':['CS5.1'],'CI':['CS5.3'],'I&I':['CS6.2'],'C&E':['TF5.3']}
def T(id,title,genre,scr,facts,A,B,C,ledger,qs,smap=SM,headings=None,**extra):
    lv={}
    for l,src in zip('ABC',(A,B,C)):
        n=0; lv[l]=[]
        for para in src.strip().split('\n'):
            p=[]
            for s in para.split('|'):
                n+=1; text,_,f=s.strip().partition('~')
                p.append({'id':f's{n}','text':text.strip(),'facts':[f'F{x}' for x in f.split(',') if x]})
            lv[l].append(p)
    out=[]
    for i,(ty,stem,right,wrong,f,clues,*more) in enumerate(qs,1):
        opts=[{'text':right,'correct':True}]+[{'text':a,'trap':b} for a,b in wrong]
        random.Random(f'{id}{i}').shuffle(opts)
        for k,o in zip('ABCD',opts): o['key']=k
        ev={}
        for l in 'ABC':
            hit=[s for p in lv[l] for s in p if {f'F{x}' for x in f}&set(s['facts'])]
            ev[l]={'spans':[{'sentence':s['id'],'from':0,'to':-1} for s in hit],'clues':[c for c in clues if any(c in s['text'] for s in hit)]}
        out.append({'id':f'{id}-q{i:02}','passage':id,'type':ty,'strands':more[0] if more else smap.get(ty,SM[ty]),'stem':stem,'options':opts,'evidence':ev,'levelsAvailable':list('ABC')})
    return {'id':id,'title':title,'genre':genre,'scripture':scr,'headings':headings,'week':4,'reviewed':None,'anchorFacts':{f'F{i}':x for i,x in enumerate(facts,1)},'levels':lv,'ledger':ledger,'questions':out,**extra}

V1=['V5.1']
E1=T('w04-flood-01','How the Flood Came and Went','explanation',['Genesis 7-8'],
['The Lord told Noah to go into the ark with his family because Noah was righteous','The rain began seven days later and fell for forty days and nights','The waters grew deeper, so the ark floated and the mountains were covered','The waters stayed on the earth for a hundred and fifty days','God sent a wind over the earth, so the waters began to go down','The springs of the deep and the windows of heaven were closed and the rain stopped','The ark came to rest on the mountains of Ararat','Noah sent out a raven and then a dove, and the dove returned twice before it stayed away','When the earth was dry, God told Noah to come out'],
'''God told Noah to go into the ark with his family. ~1|He told him this because Noah was a good man. ~1
Seven days later the rain began. ~2|It rained for forty days and forty nights. ~2
The water kept getting deeper, so the ark floated up above the ground. ~3|The water covered even the high mountains. ~3
The water stayed on the earth for a hundred and fifty days. ~4
Then God sent a wind over the earth. ~5|As a result, the water began to go down. ~5
The rain stopped because God closed the springs of the deep and the windows of heaven. ~6
The ark came to rest on the mountains of Ararat. ~7
Noah sent out a raven. ~8|Then he sent out a dove. ~8|The dove came back, because it could not find anywhere to land. ~8|Seven days later Noah sent it again. ~8|This time it came back with an olive leaf. ~8|Seven days later he sent it a third time. ~8|It did not come back. ~8
At last the earth was dry. ~9|God told Noah to come out of the ark. ~9''',
'''The Lord told Noah to go into the ark with his whole family. ~1|He told him this because Noah was righteous, which means he did what was right. ~1
Seven days later the rain began, and it fell for forty days and forty nights. ~2
The waters rose higher and higher. ~3|Because the flood grew so deep, the ark was lifted up and floated above the earth, and even the highest mountains were covered. ~3
The water stayed on the earth for a hundred and fifty days. ~4
Then God remembered Noah and sent a wind over the earth, so the waters began to go down. ~5|At the same time the springs of the deep and the windows of the sky were closed, and the rain stopped. ~6
As a result, the ark came to rest on the mountains of Ararat. ~7|Little by little the water sank, and the tops of other mountains could be seen.
To find out whether the water had gone, Noah sent out a raven, and then a dove. ~8|The first time, the dove came back to the ark, since there was nowhere for it to land. ~8|Seven days later Noah sent it out again. ~8|This time the dove returned in the evening with a fresh olive leaf in its beak. ~8|Noah waited another seven days and sent the dove out a third time. ~8|It did not come back. ~8
At last the earth was dry, and God said to Noah, "Come out of the ark." ~9''',
'''A flood does not simply happen; one thing leads to another, and the story of Noah’s flood shows the links clearly.
The Lord told Noah to go into the ark with his whole family. ~1|He told him this because Noah was righteous, which means he did what was right. ~1
Seven days later the rain began, and it fell for forty days and forty nights. ~2
The effect was that the waters rose higher and higher. ~3|Because the flood grew so deep, the ark was lifted up and floated above the earth, and even the highest mountains were covered. ~3|The water stayed on the earth for a hundred and fifty days, which is about five months. ~4
Then the cause of the change was God himself.|He remembered Noah and sent a wind over the earth, so the waters began to go down. ~5|At the same time the springs of the deep and the windows of the sky were closed, and the rain stopped. ~6
As a result, the ark came to rest on the mountains of Ararat. ~7|Little by little the water sank, and the tops of other mountains could be seen.
Noah could not see the ground from inside the ark, so he had to find out another way.|To find out whether the water had gone, he sent out a raven, and then a dove. ~8|The first time, the dove came back to the ark, since there was nowhere for it to land. ~8|Seven days later Noah sent it out again. ~8|This time the dove returned in the evening with a fresh olive leaf in its beak. ~8|It had found a tree, which showed Noah that the water was going down.|Noah waited another seven days and sent the dove out a third time. ~8|It did not come back. ~8
Even so, Noah did not leave at once.|At last the earth was dry, and only then did God say to Noah, "Come out of the ark." ~9''',
['Explanation: each paragraph links a cause to an effect with signal words (because, so, as a result, since, then). The words are in the verses’ order of events, not added events.','Narrator: “A flood does not simply happen…”, “Even so, Noah did not leave at once” and “The effect was…” comment on the structure.','Hedged or inferred: “It had found a tree, which showed Noah that the water was going down” is inference from 8:11. “Noah could not see the ground from inside the ark” is the writer’s comment (the ark had a window, 8:6).','Background note: source needed: “about five months” converts 150 days.','Verses: 7:1, 7:4, 7:12, 7:17-20, 7:24, 8:1-2, 8:4-5, 8:6-12, 8:14-16.'],
[('LI','Why did Noah go into the ark?','The Lord told him to, because Noah was righteous',[('Noah was afraid of the rain','not-in-text'),('The ark was warmer than his house','not-in-text'),('Noah wanted to see the animals','not-in-text')],[1],['because','righteous'],['TF5.1']),
('LI','Why were the mountains covered?','The flood water kept getting deeper',[('The mountains sank into the ground','not-in-text'),('The ark pushed the water up','not-in-text'),('The wind blew the clouds down','not-in-text')],[3],['deeper','covered'],['TF5.1']),
('LI','What caused the water to go down?','God sent a wind over the earth',[('The ark moved to another sea','not-in-text'),('The raven drank the water','not-in-text'),('Noah opened the window','word-match')],[5],['wind','so','As a result'],['TF5.1']),
('LI','Why did the dove come back the first time?','It could not find anywhere to land',[('It was hungry','not-in-text'),('It wanted an olive leaf','true-but-irrelevant'),('Noah called it back','not-in-text')],[8],['since','because','land'],['TF5.1']),
('CI','What had to happen before Noah could leave the ark?','The earth had to dry out',[('The raven had to return','opposite'),('The rain had to start again','opposite'),('The wind had to stop blowing','not-in-text')],[5,7,8,9],['dry','At last'],['CS5.3'])])

R1=T('w04-jonah-01','The Great Fish and the Great City: Facts from Jonah','report',['Jonah 1:17; 3:3; 4:11'],
['The Lord sent a great fish to swallow Jonah','Jonah was inside the fish three days and three nights','Jonah went to Nineveh as the Lord had told him','Nineveh was a very great city that took three days to go through','More than 120,000 people lived in Nineveh, who did not know their right hand from their left, and many animals','The Lord said he cared about the city'],
'''The Bible tells us two facts about the great fish.|The Lord sent a great fish to swallow Jonah. ~1|Jonah was inside the fish for three days and three nights. ~2
The Bible tells us about the great city of Nineveh.|Jonah went to Nineveh, as the Lord had told him. ~3|It was a very big city. ~4|It took three days to go all the way through it. ~4
The Bible tells us about the people of Nineveh.|There were more than 120,000 people there. ~5|They did not know their right hand from their left. ~5|There were many animals too. ~5|The Lord said he cared about the city. ~6''',
'''The Bible gives us two clear facts about the great fish.|The Lord sent a great fish to swallow Jonah. ~1|Jonah stayed inside the fish for three days and three nights. ~2
Nineveh is described as a great city.|Jonah obeyed the Lord’s word and went to Nineveh. ~3|It was an exceedingly large city, so large that it took three days to go all the way through it. ~4
The Bible also tells us about the people of Nineveh and the animals that lived there.|There were more than 120,000 people who did not know their right hand from their left, and there were also many animals. ~5|Because of this, the Lord said that he cared about the city. ~6''',
'''The Bible gives us only a few plain facts about the great fish, but they are very clear.|The Lord sent a great fish to swallow Jonah. ~1|Jonah stayed inside the fish for three days and three nights. ~2|The Bible does not say how the fish looked, or what kind of fish it was.
The second set of facts is about Nineveh, the great city where Jonah was sent.|Jonah obeyed the Lord’s word and went to Nineveh. ~3|It was an exceedingly large city, so large that it took three days to go all the way through it. ~4|That tells us that Nineveh was much bigger than a small town.
The third set of facts is about the people and animals of Nineveh.|There were more than 120,000 people there who did not know their right hand from their left, which suggests that they did not yet know right from wrong, and there were also many animals living in the city. ~5|Because of all this, the Lord said that he cared about the city. ~6|These facts about the city come at the very end of the book of Jonah, and they are the last thing the Lord says to Jonah.''',
['Report: each paragraph opens with a topic sentence (not tagged) and then gives the facts.','Headings: “The Great Fish”, “The Great City” and “The People of Nineveh”.','Hedged: “which suggests that they did not yet know right from wrong” in Level C is the writer’s reading of 4:11, shown as a suggestion.','Narrator: “That tells us that Nineveh was much bigger than a small town” and “These facts… are the last thing the Lord says to Jonah” comment on the verses; the second is from 4:11 being the book’s last verse.','Background note: source needed: none used. The text keeps to Jonah 1:17, 3:3 and 4:11.'],
[('R','How long was Jonah inside the fish?','Three days and three nights',[('One day and one night','word-match'),('Forty days and forty nights','not-in-text'),('Seven days','not-in-text')],[2],['three days and three nights'],['TD1']),
('LI','Under which heading would you look to find how big Nineveh was?','The Great City',[('The Great Fish','true-but-irrelevant'),('The People of Nineveh','true-but-irrelevant'),('The Great Book','not-in-text')],[4],['very big','large','three days'],['TF5.1']),
('C&E','Why does the writer begin each paragraph with a short sentence about what it is about?','So the reader knows what the paragraph will tell them',[('To make the report longer','not-in-text'),('To tell a story','opposite'),('To give the writer’s opinion','not-in-text')],[1,3,5],['Bible tells us','The Bible'],['TF5.1']),
('LI','What does “did not know their right hand from their left” suggest about the people?','They lacked understanding',[('They were clever builders','opposite'),('They could not use their hands','word-match'),('They lived on the left side of the city','not-in-text')],[5],['right hand','left'],['CS5.1']),
('R','How many people lived in Nineveh?','More than 120,000',[('About 12,000','word-match'),('Three days’ worth','word-match'),('Only a few','opposite')],[5],['120,000'],['TD1'])],
headings=['The Great Fish','The Great City','The People of Nineveh'])

J=T('w04-jordan-01','How the Priests Crossed the Jordan','procedural',['Joshua 3:1-17'],
['Joshua and the people camped beside the Jordan','The officers told the people to follow the ark carried by the priests, keeping well behind so they could see the way','Joshua told the people to make themselves ready for the next day','Joshua told the priests to take up the ark and go ahead of the people','The priests were to stand still in the Jordan when they reached the edge of the water','When the priests’ feet touched the water the river stopped flowing and the water from upstream piled up in a heap','The priests stood on dry ground in the middle of the river while all Israel crossed'],
'''Here is how the people of Israel crossed the Jordan River.
First, Joshua and the people camped beside the river. ~1
Next, the officers gave an order. ~2|"When you see the priests carrying the ark, follow it." ~2|"Keep a long way behind, so you can see which way to go." ~2
Then Joshua told the people to get ready. ~3|"Tomorrow the Lord will do wonders," he said. ~3
After that, Joshua told the priests to take up the ark. ~4|They walked in front of the people. ~4
When the priests came to the edge of the water, they had to stand still in the Jordan. ~5
As soon as their feet touched the water, the river stopped flowing. ~6|The water from upstream piled up in a heap. ~6
Last, the priests stood on dry ground in the middle of the river. ~7|All the people crossed over. ~7''',
'''Here is how the people of Israel crossed the river Jordan, step by step.
First, early in the morning, Joshua and all the Israelites moved on and camped beside the Jordan. ~1
Next, after three days, the officers went through the camp and gave an order. ~2|"When you see the ark of the covenant being carried by the priests, move out and follow it. ~2|Keep a good distance behind, so that you can see which way to go, because you have never been this way before." ~2
Then Joshua told the people, "Make yourselves ready, for tomorrow the Lord will do wonders among you." ~3
After that, Joshua told the priests, "Take up the ark and pass on ahead of the people." ~4|So they took it up and walked in front. ~4
When the priests reached the edge of the water, they had to stand still in the Jordan. ~5
As soon as their feet touched the water, the river stopped flowing. ~6|The water from upstream stopped and piled up in a heap, a long way off. ~6
Finally, the priests stood firm on dry ground in the middle of the Jordan, and all Israel crossed over on dry ground. ~7''',
'''The Jordan River was in flood, so crossing it would not be an easy task, and the Bible records exactly how it was done, one step after another.
First, early in the morning, Joshua and all the Israelites set out from their camp and came to the Jordan, where they camped beside it. ~1
Next, after three days, the officers went through the camp and gave an order. ~2|"When you see the ark of the covenant being carried by the priests, move out and follow it. ~2|Keep a good distance behind, about two thousand cubits, so that you can see which way to go, because you have never been this way before." ~2
Then Joshua told the people, "Make yourselves ready, for tomorrow the Lord will do wonders among you." ~3
After that, Joshua told the priests, "Take up the ark and pass on ahead of the people." ~4|So they took it up and walked in front. ~4
Each step depended on the one before it.|When the priests reached the edge of the water, they had to stand still in the Jordan. ~5
As soon as their feet touched the water, the river stopped flowing. ~6|The water from upstream stopped and piled up in a heap, a long way off. ~6|If the priests had stayed on the bank, the people could not have known whether the water would stop, because it stopped only when they stepped in.
Finally, the priests stood firm on dry ground in the middle of the Jordan, and all Israel crossed over on dry ground. ~7''',
['Procedural: the steps follow Joshua 3 in order, marked with First, Next, Then, After that, Last or Finally.','Hedged or inferred: “If the priests had stayed on the bank, the people could not have known…” is the writer’s reasoning from 3:13-16, shown as a consequence of the order of steps.','Detail: “about two thousand cubits” is from 3:4. Cubit conversions are not used here.','Narrator: “The Jordan River was in flood”, “Each step depended on the one before it” comment on the structure. The flood is from 3:15 (“the Jordan overflows all its banks at harvest”).'],
[('R','What did the people follow across the river?','The ark carried by the priests',[('Joshua’s staff','not-in-text'),('A pillar of fire','true-but-irrelevant'),('A line of boats','not-in-text')],[2],['ark','priests'],['TD1']),
('LI','Why were the people told to keep a long way behind the ark?','So they could see which way to go',[('Because the ark was dangerous','not-in-text'),('Because the priests were slow','not-in-text'),('Because the water was deep','true-but-irrelevant')],[2],['see which way','good distance'],['TF5.1']),
('LI','What happened as soon as the priests’ feet touched the water?','The river stopped flowing',[('The priests turned back','opposite'),('The river grew wider','opposite'),('The people started to sing','not-in-text')],[6],['stopped flowing','feet'],['TF5.1']),
('LI','Which step had to come right before the priests stood on dry ground in the middle of the river?','The river stopped flowing when their feet touched the water',[('The people crossed over','opposite'),('The officers gave an order','true-but-irrelevant'),('Joshua told the people to get ready','true-but-irrelevant')],[6,7],['feet','dry ground'],['CS5.3']),
('CI','Why were the people able to cross on dry ground?','The priests stepped into the river and the water stopped',[('The river was too shallow','opposite'),('The people built a bridge','not-in-text'),('The officers dug a trench','not-in-text')],[5,6,7],['dry ground','stopped'],['CS5.3'])])

SVG='<svg viewBox="0 0 640 310" role="img" aria-labelledby="ark-t" xmlns="http://www.w3.org/2000/svg"><title id="ark-t">Side view of the ark showing three decks, a door in the side, and its length and height in cubits</title><g fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round"><path d="M60 70 H580 L540 230 H100 Z"/><line x1="78" y1="125" x2="562" y2="125"/><line x1="92" y1="178" x2="548" y2="178"/><rect x="470" y="184" width="34" height="46"/><line x1="487" y1="40" x2="487" y2="180" stroke-dasharray="5 5" stroke-width="2"/><line x1="60" y1="272" x2="580" y2="272"/><line x1="60" y1="262" x2="60" y2="282"/><line x1="580" y1="262" x2="580" y2="282"/><line x1="612" y1="70" x2="612" y2="230"/><line x1="602" y1="70" x2="622" y2="70"/><line x1="602" y1="230" x2="622" y2="230"/></g><g fill="currentColor" font-family="sans-serif" font-size="18"><text x="250" y="105">Upper deck</text><text x="244" y="158">Middle deck</text><text x="250" y="212">Lower deck</text><text x="352" y="30">Door in the side</text><text x="230" y="300">Length: 300 cubits</text><text x="400" y="300">Height: 30 cubits</text></g></svg>'
A1=T('w04-ark-01','The Ark: What the Bible Says About Its Size','report',['Genesis 6:14-16'],
['God told Noah to make the ark of gopher wood, with rooms inside','The ark was to be coated with pitch inside and out','The ark was to be 300 cubits long, 50 cubits wide and 30 cubits high','Noah was to make a roof, finishing it a cubit from the top','There was to be a door in the side of the ark','The ark was to have lower, middle and upper decks'],
'''God told Noah to make an ark of **gopher wood**. ~1|The Bible does not say what kind of tree that was. ~1|Noah made rooms inside. ~1|He covered the ark with **pitch**, a sticky coating that keeps water out, inside and out. ~2
The ark was 300 **cubits** long. ~3|It was 50 cubits wide and 30 cubits high. ~3|A cubit was about the length of a man’s forearm. ~3
Noah made a roof. ~4|It was finished a cubit from the top. ~4|There was a door in the side of the ark. ~5|Inside there were three **decks**: a lower deck, a middle deck and an upper deck. ~6''',
'''The Bible tells us what the ark was made of.|God told Noah to make an ark of **gopher wood**, and to make rooms inside it. ~1|The Bible does not say what kind of tree gopher wood came from. ~1|Noah was to cover the ark with **pitch**, a sticky coating that keeps water out, both inside and outside. ~2
The Bible also gives the size of the ark.|It was to be 300 **cubits** long, 50 cubits wide and 30 cubits high. ~3|A cubit was a length based on the forearm, from the elbow to the tip of the middle finger. ~3
Finally, the Bible describes some of the parts of the ark.|Noah was to make a roof for it, finishing it a cubit from the top. ~4|He was to put a door in the side of the ark. ~5|There were to be three **decks**: a lower deck, a middle deck and an upper deck. ~6''',
'''The Bible does not give a full set of plans for the ark, but it gives a good number of facts, and it is worth putting them in order.
First, the materials.|God told Noah to make an ark of **gopher wood**, and to make rooms inside it. ~1|The Bible does not say what kind of tree gopher wood came from, so we cannot be sure. ~1|Noah was to cover the ark with **pitch**, a sticky coating that keeps water out, both inside and outside. ~2
Second, the size.|The ark was to be 300 **cubits** long, 50 cubits wide and 30 cubits high. ~3|A cubit was a length based on the forearm, from the elbow to the tip of the middle finger, so the ark was far longer than it was wide. ~3
Third, some of its parts.|Noah was to make a roof for the ark and to finish it a cubit from the top. ~4|He was to put a door in the side of the ark. ~5|There were to be three **decks**, one above another: a lower deck, a middle deck and an upper deck. ~6
The diagram below shows these facts together, although it is only a drawing and is not to scale.''',
['Report: three paragraphs (materials, size, parts) with a topic sentence each. Bold words are the key terms: gopher wood, pitch, cubits, decks.','Background note: source needed: “pitch… keeps water out” and the cubit as “the length of a man’s forearm” or “from the elbow to the tip of the middle finger” are explanations from outside Scripture. Verify before use.','Not stated in the verses: the kind of tree “gopher wood” was. The text says so rather than guess.','Hedged: “so we cannot be sure” and “the diagram… is not to scale”. The diagram shows the three decks and the door; the position of the roof opening is not drawn because 6:16 is read in more than one way. [Please verify against a critical edition.]'],
[('R','How long was the ark to be?','300 cubits',[('50 cubits','word-match'),('30 cubits','word-match'),('3 cubits','word-match')],[3],['300'],['TD1']),
('C&E','Why are some words, such as “pitch” and “cubits”, in bold?','They are important words that the reader may need to understand',[('They are the writer’s opinions','not-in-text'),('They are the names of people in the story','not-in-text'),('They are quotes from God','not-in-text')],[1,2,3,6],['gopher wood','pitch','cubits','decks'],['TF5.3']),
('C&E','What does the diagram show that the sentences alone do not?','How the three decks sit one above another and where the door is',[('What kind of tree the wood came from','not-in-text'),('How many people were inside','not-in-text'),('How long the rain lasted','not-in-text')],[5,6],['decks','door'],['TF5.3']),
('LI','Why did Noah cover the ark with pitch?','To keep the water out',[('To make the ark shine','not-in-text'),('To make the ark lighter','not-in-text'),('To hide the ark from others','not-in-text')],[2],['pitch','keeps water out'],['CS5.1']),
('R','Where was the door of the ark?','In the side',[('On the roof','opposite'),('At the bottom','opposite'),('At the back','not-in-text')],[5],['door','side'],['TD1'])],
diagram=SVG,caption='Figure 1. The ark, drawn from the measurements in Genesis 6:14-16. It is not to scale.',
headings=['What it was made of','How big it was','Its parts'])

M=T('w04-manna-01','Manna Every Morning','explanation',['Exodus 16:13-31'],
['In the evening quail came up and covered the camp','In the morning dew lay around the camp','When the dew lifted, thin flakes like frost lay on the ground','The people asked “What is it?” and Moses said it was the bread the Lord gave them','Each person was to gather as much as they needed','Those who gathered much had nothing left over, and those who gathered little had no lack','When the sun grew hot, the manna melted, so it had to be gathered early','On the sixth day they gathered twice as much so they would have food for the Sabbath'],
'''In the evening, quails came up and covered the camp. ~1
In the morning, dew lay all around the camp. ~2
When the dew lifted, thin flakes lay on the ground. ~3|They looked like frost. ~3
The people asked, "What is it?" ~4|Moses said, "It is the bread the Lord has given you." ~4
"Each person should gather as much as they need," said Moses. ~5
Some people gathered a lot. ~6|Some people gathered a little. ~6|But nobody had too much, and nobody had too little. ~6
When the sun grew hot, the flakes melted. ~7|So the people had to gather them early in the morning. ~7
On the sixth day they gathered twice as much. ~8|They did this so they would have food on the Sabbath. ~8
The people called the food manna.''',
'''That evening, flocks of quail came up and covered the camp. ~1|The next morning, dew lay all around the camp. ~2
When the dew lifted, thin flakes lay on the desert ground, as fine as frost. ~3
The people had never seen anything like it, so they asked one another, "What is it?" ~4|Moses told them, "It is the bread the Lord has given you to eat." ~4
The Lord also gave a rule: each person was to gather as much as they needed. ~5|Some people gathered a lot, and some gathered only a little. ~6|But when they measured it out, those who gathered much had nothing left over, and those who gathered little did not go short. ~6
The flakes could not be left on the ground all day, because when the sun grew hot they melted. ~7|So the people had to go out and gather them early in the morning. ~7
On the sixth day the people gathered twice as much as usual. ~8|They did this so that they would have food on the Sabbath, the day of rest. ~8
The people called the food manna.''',
'''The Israelites were in a desert, and the way they were fed there is explained in the book of Exodus with a clear chain of events.
First, in the evening, flocks of quail came up and covered the camp. ~1|The next morning, dew lay all around the camp. ~2
When the dew lifted, thin flakes lay on the desert ground, as fine as frost. ~3|The people had never seen anything like it, so they asked one another, "What is it?" ~4|Moses told them, "It is the bread the Lord has given you to eat." ~4
Then the Lord gave a rule: each person was to gather as much as they needed. ~5|Some people gathered a lot, and some gathered only a little. ~6|But when they measured it out, those who gathered much had nothing left over, and those who gathered little did not go short. ~6|The result was that everyone had enough.
The flakes could not be left on the ground all day, because when the sun grew hot they melted. ~7|That is why the people had to go out and gather them early in the morning. ~7
There was one more step.|On the sixth day the people gathered twice as much as usual, so that they would have food on the Sabbath, the day of rest. ~8|The people called the food manna, which in their own language sounded like the question they had first asked, "What is it?"''',
['Explanation: the passage ties each step to its cause (so, because, that is why, the result was).','Narrator: “The result was that everyone had enough”, “The Israelites were in a desert…” and “There was one more step” comment on the structure.','Detail: “which in their own language sounded like the question they had first asked” is the writer’s gloss on 16:15 and 16:31, where the name is linked to “What is it?”. [Please verify the wording.]','Restraint: Sabbath-breaking and the manna that spoiled (16:20, 16:27-28) are left out to keep to the passage’s main chain of events.','Not stated: how much quail came. The text says it covered the camp (16:13).'],
[('R','What lay on the ground when the dew lifted?','Thin flakes, like frost',[('Large stones','not-in-text'),('Pools of water','true-but-irrelevant'),('Green grass','not-in-text')],[3],['frost','flakes'],['TD1']),
('R','How much was each person told to gather?','As much as they needed',[('A basket each day','not-in-text'),('Twice as much as their neighbour','opposite'),('Only a handful','not-in-text')],[5],['as much as they'],['TD1']),
('LI','Why did the people gather twice as much on the sixth day?','So they would have food on the Sabbath',[('Because the flakes melted faster','opposite'),('Because the quail had gone','not-in-text'),('Because they wanted to sell it','not-in-text')],[8],['sixth day','Sabbath'],['CS5.1']),
('LI','Why did the people have to gather the manna early in the morning?','It melted when the sun grew hot',[('It blew away in the wind','not-in-text'),('It was hidden by the dew','true-but-irrelevant'),('It grew too heavy to carry','not-in-text')],[7],['melted','sun','early'],['CS5.1']),
('CI','What does the passage show about gathering the manna?','Everyone had enough, however much they gathered',[('Those who gathered most were rich','not-in-text'),('Only some people were fed','opposite'),('The manna lasted all week','not-in-text')],[5,6],['nothing left over','did not go short','enough'],['CS5.3'])])

H=T('w04-quiz-tunnel','Hezekiah Protects the City’s Water','report',['2 Chronicles 32:2-4, 30'],
['Hezekiah saw that Sennacherib had come and meant to attack Jerusalem','Hezekiah and his officials decided to block off the water from the springs outside the city','Many people helped to stop up all the springs and the stream, so that the kings of Assyria would not find plenty of water','Hezekiah also blocked the upper outlet of the Gihon spring','He channelled the water down to the west side of the city of David'],
'''The Bible tells us how King Hezekiah got his city ready for an attack.
King Sennacherib of Assyria had come. ~1|Hezekiah saw that Sennacherib meant to attack Jerusalem. ~1
Hezekiah talked with his officials. ~2|They decided to block the water from the springs outside the city. ~2|Many people helped. ~3|They stopped up all the springs and the stream. ~3|"Why should the kings of Assyria come and find plenty of water?" they said. ~3
Hezekiah also blocked the upper outlet of the Gihon spring. ~4|He channelled the water down to the west side of the city of David. ~5
In this way the water was kept for the city and kept away from the enemy.''',
'''The Bible tells us how King Hezekiah got the city of Jerusalem ready for an attack.
King Sennacherib of Assyria had come, and Hezekiah saw that he meant to attack Jerusalem. ~1
Hezekiah talked with his officials and his warriors, and they decided to block off the water from the springs outside the city. ~2|Many people helped him. ~3|They stopped up all the springs and the stream that flowed through the land. ~3|"Why should the kings of Assyria come and find plenty of water?" they said. ~3
The Bible also tells us what Hezekiah did with the water of one spring in particular.|He blocked the upper outlet of the Gihon spring. ~4|Then he channelled the water down to the west side of the city of David. ~5
In this way the water that the city needed was kept inside its reach, and the water that an enemy would need was kept out of it.''',
'''The Bible tells us how King Hezekiah got the city of Jerusalem ready for an attack, and the facts are short but clear.
King Sennacherib of Assyria had come with his army, and Hezekiah saw that Sennacherib meant to attack Jerusalem. ~1
The king did not act alone.|He talked with his officials and his warriors, and they decided to block off the water from the springs outside the city. ~2|Many people helped him. ~3|They stopped up all the springs and the stream that flowed through the land. ~3|"Why should the kings of Assyria come and find plenty of water?" they said. ~3|Their words show what the plan was for: an army in a dry land would find it hard to stay.
The Bible also tells us what Hezekiah did with the water of one spring in particular.|He blocked the upper outlet of the Gihon spring. ~4|Then he channelled the water down to the west side of the city of David. ~5|The word “channelled” means that he sent the water along a path that he had made for it.
In this way the water that the city needed was kept inside its reach, and the water that an enemy would need was kept out of it.''',
['Report: topic sentence first, then facts. No archaeological background is used; the text keeps to 2 Chronicles 32:2-4 and 32:30. [Verify archaeological background before adding any.]','Narrator and hedged: “the facts are short but clear”, “Their words show what the plan was for: an army in a dry land would find it hard to stay” and “In this way…” comment on the verses.','Vocabulary: “channelled” is defined in Level C (“sent the water along a path that he had made for it”).','Not stated: how long the work took or how the water was moved. The text says only that he “channelled” it (32:30).'],
[('R','Which king came to attack Jerusalem?','Sennacherib',[('Hezekiah','true-but-irrelevant'),('Pharaoh','not-in-text'),('Nebuchadnezzar','not-in-text')],[1],['Sennacherib'],['TD1']),
('LI','Why did Hezekiah and his people block the springs outside the city?','So the enemy would not find plenty of water',[('So the city would have no water','opposite'),('So they could make a new road','not-in-text'),('So the springs could be cleaned','not-in-text')],[2,3],['plenty of water','block'],['CS5.1']),
('CI','How did Hezekiah make sure the city still had water?','He sent the water of the Gihon spring down into the city',[('He dug a well in the market','not-in-text'),('He asked the enemy to share theirs','opposite'),('He built a dam outside the walls','not-in-text')],[4,5],['Gihon','channelled','west side'],['CS5.3']),
('C&E','Why does the writer give the people’s words in quotation marks?','To show what they said and why they did it',[('To show that the writer is angry','wrong-tone'),('To give the king’s orders','not-in-text'),('To make the report longer','not-in-text')],[3],['Why should the kings'],['TF5.3']),
('I&I','What is the main idea of this report?','Hezekiah got the city ready by controlling the water',[('Assyria had the largest army','not-in-text'),('Springs are hard to block','not-in-text'),('Jerusalem was built next to a river','not-in-text')],[2,3,4,5],['water'],['CS6.2'])])

PS=T('w04-quiz-passover','How to Prepare the Passover Meal','procedural',['Exodus 12:1-11'],
['On the tenth day of the month each household was to take a lamb','The lamb was to be a year-old male with no defect','They were to keep it until the fourteenth day and then kill it at twilight','They were to put some of its blood on the sides and tops of the doorframes','They were to eat the meat roasted that night with bitter herbs and bread made without yeast','They were to eat in haste, dressed ready to travel, with belt, sandals and staff','They were not to leave any until morning'],
'''Here is how the Lord told the people to prepare the Passover meal.
Step 1: On the tenth day of the month, each household takes a lamb. ~1
Step 2: The lamb must be one year old. ~2|It must be a male with nothing wrong with it. ~2
Step 3: Keep the lamb until the fourteenth day. ~3|Then, at twilight, kill it. ~3
Step 4: Take some of the blood. ~4|Put it on the sides and the top of the door frame. ~4
Step 5: That night, eat the meat roasted over the fire. ~5|Eat it with bitter herbs and bread made without yeast. ~5
Step 6: Eat in haste, which means quickly. ~6|Be dressed ready to travel, with your belt on, your sandals on and your staff in your hand. ~6
Step 7: Do not leave any until morning. ~7''',
'''Here is how the Lord told the people of Israel to prepare the Passover meal, step by step.
First, on the tenth day of the month, each household was to take a lamb. ~1
Next, they were to choose carefully.|The lamb had to be a year-old male, and it must have no defect, which means nothing wrong with it. ~2
Then they were to keep the lamb until the fourteenth day of the month. ~3|At twilight the whole community was to kill it. ~3
After that, they were to take some of the blood and put it on the sides and tops of the door frames of the houses where they ate. ~4
That night they were to eat the meat roasted over the fire, together with bitter herbs and bread made without yeast. ~5
They were to eat it in haste, that is, in a hurry, with their belt on, their sandals on their feet and their staff in their hand. ~6
Last of all, they were not to leave any of it until morning. ~7''',
'''Here is how the Lord told the people of Israel to prepare the Passover meal, step by step.
First, on the tenth day of the month, each household was to take a lamb. ~1|A family that was too small for a whole lamb could share with its nearest neighbour.
Next, they were to choose carefully.|The lamb had to be a year-old male, and it must have no defect, which means nothing wrong with it. ~2
Then they were to keep the lamb until the fourteenth day of the month. ~3|At twilight, the whole community of Israel was to kill it. ~3
After that, they were to take some of the blood and put it on the sides and tops of the door frames of the houses where they ate. ~4
That night they were to eat the meat roasted over the fire, together with bitter herbs and bread made without yeast. ~5|They were not to eat it raw, or boiled in water.
They were to eat it in haste, that is, in a hurry, with their belt on, their sandals on their feet and their staff in their hand, ready to travel at any moment. ~6
Last of all, they were not to leave any of it until morning. ~7|If any was left over, it was to be burned. ~7
Each step had to be done in its order, and the order was part of the instruction.''',
['Procedural: the steps follow Exodus 12:3-11 in order, with Step numbers (Level A) and First, Next, Then, After that, Last of all (Levels B and C).','Detail: sharing a lamb with a neighbour (12:4) and burning leftovers (12:10) appear in Level C only; the questions do not depend on them.','Vocabulary: “haste” is defined at every level (“quickly”, “in a hurry”) for the vocabulary question; “defect” is defined in B.','Narrator: “Each step had to be done in its order, and the order was part of the instruction” comments on the structure.','Restraint: the reason for the blood on the doorframes (12:13) is outside the passage and left out.'],
[('R','How old was the lamb to be?','One year old',[('Eight days old','not-in-text'),('Three years old','not-in-text'),('Ten years old','word-match')],[2],['one year old','year-old'],['TD1']),
('LI','What does “haste” mean in the instruction to eat “in haste”?','In a hurry',[('In silence','not-in-text'),('In a large group','not-in-text'),('In a circle','not-in-text')],[6],['haste','quickly','in a hurry'],['V5.1','V6.1']),
('LI','Why were the people to eat with their sandals on and their staff in their hand?','They had to be ready to leave quickly',[('They were going to a feast','not-in-text'),('They were going to dance','not-in-text'),('The ground was wet','not-in-text')],[6],['sandals','staff','ready to travel'],['CS5.1']),
('CI','What had to be done to the lamb before it was eaten that night?','It was kept until the fourteenth day, killed at twilight and roasted',[('It was sold at the market','not-in-text'),('It was washed in a river','not-in-text'),('It was given to the priests','not-in-text')],[3,5],['fourteenth','twilight','roasted'],['CS5.3']),
('C&E','Why does the writer use words such as “first”, “next” and “then”?','To show the order of the steps',[('To show the writer is excited','wrong-tone'),('To make the passage sound like a poem','not-in-text'),('To show the steps are not important','opposite')],[1,2,3,4],['Step','First','Next','Then'],['TF5.1'])])

WD=T('w04-quiz-widow','Flour and Oil that Did Not Run Out','explanation',['1 Kings 17:8-16'],
['The Lord told Elijah to go to Zarephath, where a widow would give him food','At the town gate Elijah saw a widow gathering sticks and asked her for water and bread','She said she had only a handful of flour and a little oil, and was gathering sticks to make a last meal for herself and her son','Elijah told her not to be afraid, to make him a small cake first, and said the flour and oil would not run out until the Lord sent rain','The widow did as Elijah said','The flour was not used up and the oil did not run dry'],
'''The Lord told Elijah to go to a town called Zarephath. ~1|He said a widow there would give him food. ~1|A widow is a woman whose husband has died.
Elijah came to the gate of the town. ~2|He saw a widow gathering sticks. ~2|"Please bring me some water and some bread," he said. ~2
"I only have a handful of flour and a little oil," she said. ~3|"I am gathering sticks to make a last meal for my son and me." ~3
"Do not be afraid," said Elijah. ~4|"Make a small cake for me first. Then make one for you and your son." ~4|"The jar of flour will not be used up, and the oil will not run dry, until the Lord sends rain." ~4
The widow did what Elijah said. ~5
The jar of flour was not used up. ~6|The oil did not run dry. ~6|There was food every day for Elijah, for the widow and for her son. ~6''',
'''The Lord told Elijah to go to the town of Zarephath. ~1|He said that a widow there, a woman whose husband had died, would give him food. ~1
When Elijah came to the town gate, he saw a widow gathering sticks. ~2|He called to her. "Would you bring me a little water in a jar, and a piece of bread?" ~2
"I only have a handful of flour in a jar, and a little oil in a jug," she said. ~3|"I am gathering a few sticks to make a last meal for myself and my son. After we have eaten it, we shall die." ~3
"Do not be afraid," said Elijah. ~4|"Go and do as you have said, but first make a small cake for me and bring it to me, and then make something for yourself and your son." ~4|"For the Lord says, ‘The jar of flour will not be used up and the jug of oil will not run dry until the day the Lord sends rain.’" ~4
The widow went away and did as Elijah told her. ~5
And it was so.|The jar of flour was not used up, and the jug of oil did not run dry. ~6|There was food every day for Elijah, for the widow and for her son. ~6''',
'''The Lord told Elijah to go to the town of Zarephath, in the land of Sidon. ~1|He said that a widow there, a woman whose husband had died, had been told to give him food. ~1
When Elijah came to the town gate, he saw a widow gathering sticks. ~2|He called to her.|"Would you bring me a little water in a jar, so that I may drink, and a piece of bread?" ~2
It was not an easy request to make of someone who had so little.|"I swear that I have no bread," she said. ~3|"I only have a handful of flour in a jar, and a little oil in a jug. ~3|I am gathering a few sticks to make a last meal for myself and my son. After we have eaten it, we shall die." ~3
"Do not be afraid," said Elijah. ~4|"Go and do as you have said, but first make a small cake for me from what you have, and bring it to me, and then make something for yourself and your son." ~4|"For the Lord says, ‘The jar of flour will not be used up and the jug of oil will not run dry until the day the Lord sends rain on the land.’" ~4
The widow must have thought hard about it.|Then she went away and did as Elijah told her. ~5
And it was so.|The jar of flour was not used up, and the jug of oil did not run dry, just as the Lord had said. ~6|There was food every day for Elijah, for the widow and for her son. ~6|The cause was the word of the Lord; the effect was a meal that did not end.''',
['Explanation: the passage ties the Lord’s word (cause) to the unused flour and oil (effect). Signal words: first, then, until, so.','Vocabulary: “widow” is defined at every level (“a woman whose husband has died”) for the vocabulary question.','Hedged: “The widow must have thought hard about it” and “It was not an easy request to make of someone who had so little” are comments, not stated.','Background: the land of Sidon is from 17:9 (Zarephath “which belongs to Sidon”).','Not stated: how long the food lasted, beyond “until the day the Lord sends rain” (17:14); 17:15 says “many days”.'],
[('R','What did the widow say she had left?','A handful of flour and a little oil',[('A basket of bread','not-in-text'),('A jar of water and a jug of milk','not-in-text'),('A field of corn','not-in-text')],[3],['handful of flour','little oil'],['TD1']),
('LI','What was a “widow”?','A woman whose husband had died',[('A woman who baked bread','not-in-text'),('A woman who lived in a town gate','word-match'),('A woman who had no children','not-in-text')],[1],['widow','whose husband'],['V5.1']),
('LI','Why was the widow gathering sticks?','To make a last meal for herself and her son',[('To build a fence round her house','not-in-text'),('To make a gift for Elijah','not-in-text'),('To mend a roof','not-in-text')],[3],['sticks','last meal'],['CS5.1']),
('LI','Why did Elijah tell the widow not to be afraid?','She thought she had very little food left',[('She was afraid of the Lord','opposite'),('She did not know Elijah','true-but-irrelevant'),('She had lost her way','not-in-text')],[3,4],['afraid','last meal'],['CS5.1']),
('CI','What does the passage show about what happened to the flour and oil?','They did not run out, as the Lord had said',[('They ran out after a day','opposite'),('They were taken by someone else','not-in-text'),('They turned into stone','not-in-text')],[4,6],['not be used up','did not run dry'],['CS5.3'])])

CH=T('w04-quiz-chariots','Pharaoh’s Chariots Set Out','report',['Exodus 14:6-9'],
['Pharaoh had his chariot made ready and took his army with him','He took six hundred of the best chariots and all the other chariots of Egypt, with officers over every one','The Lord let Pharaoh’s heart become hard, and he chased the Israelites, who were marching out boldly','All Pharaoh’s horses and chariots, his horsemen and his army chased after Israel','They overtook the Israelites as they camped by the sea, near Pi Hahiroth, opposite Baal Zephon'],
'''This report tells what the Bible says about Pharaoh’s army.
Pharaoh had his chariot made ready. ~1|He took his army with him. ~1
He took six hundred of the best chariots. ~2|He took all the other chariots of Egypt too. ~2|Officers were in charge of every one. ~2
The Lord let Pharaoh’s heart become hard. ~3|So Pharaoh chased the Israelites. ~3|They were marching out boldly, without fear. ~3
All Pharaoh’s horses and chariots chased after them. ~4|His horsemen and his army went too. ~4
They overtook the Israelites, which means they caught up with them. ~5|The Israelites were camping by the sea, near a place called Pi Hahiroth. ~5''',
'''This report tells what the Bible says about Pharaoh’s army.
Pharaoh had his chariot made ready, and he took his army with him. ~1
He took six hundred of the best chariots, and all the other chariots of Egypt as well, with officers in charge of every one. ~2
The Lord let Pharaoh’s heart become hard, so he chased the Israelites, who were marching out boldly, without fear. ~3
All Pharaoh’s horses and chariots, his horsemen and his army went after them. ~4
They overtook the Israelites, which means they caught up with them. ~5|The Israelites were camping by the sea, near Pi Hahiroth, opposite Baal Zephon. ~5''',
'''This report tells what the Bible says about Pharaoh’s army, and it lists its parts one by one.
First, Pharaoh himself.|He had his chariot made ready, and he took his army with him. ~1
Second, the chariots.|He took six hundred of the best chariots, and all the other chariots of Egypt as well, with officers in charge of every one. ~2
Third, why the army set out.|The Lord let Pharaoh’s heart become hard, so he chased the Israelites, who were marching out boldly, without fear. ~3
Fourth, the whole force.|All Pharaoh’s horses and chariots, his horsemen and his army went after them. ~4|Listing them in this way shows how large and powerful the army was.
Last, where the Israelites were found.|They overtook the Israelites, which means they caught up with them. ~5|The Israelites were camping by the sea, near Pi Hahiroth, opposite Baal Zephon. ~5''',
['Report: a list of the parts of Pharaoh’s force, from Exodus 14:6-9.','Vocabulary: “overtook” and “boldly” are defined or shown at every level.','Narrator: “Listing them in this way shows how large and powerful the army was” and “it lists its parts one by one” comment on the structure.','Background note: source needed: none used. The place names are from 14:9; their location is not described.'],
[('R','How many of the best chariots did Pharaoh take?','Six hundred',[('Sixty','word-match'),('Six thousand','word-match'),('Sixteen','word-match')],[2],['six hundred'],['TD1']),
('LI','What does “overtook” mean in this report?','Caught up with',[('Ran away from','opposite'),('Argued with','not-in-text'),('Looked after','not-in-text')],[5],['overtook','caught up'],['V5.1']),
('LI','What does the word “boldly” tell us about how the Israelites were marching?','They were marching with courage',[('They were marching in the dark','not-in-text'),('They were marching in fear','opposite'),('They were marching slowly','not-in-text')],[3],['boldly','without fear'],['CS5.1']),
('LI','Why did Pharaoh take so many chariots and horsemen?','He wanted to make sure he could catch the Israelites',[('He wanted to hold a parade','not-in-text'),('He wanted to protect Egypt’s fields','not-in-text'),('He wanted to give gifts to Israel','opposite')],[1,2,3,4],['chased','army'],['CS5.1']),
('C&E','Why does the writer list the horses, chariots, horsemen and army one by one?','To show how large and powerful the force was',[('To make the report funnier','wrong-tone'),('To show the writer is afraid','wrong-tone'),('To hide the number of chariots','opposite')],[2,4],['horses','chariots','horsemen'],['TF5.3'])])

# --- lengthening: extra paragraphs with no anchor facts (comment on structure, definitions, hedged or narrator lines) ---
def add(t,l,*paras):
    n=sum(len(p) for p in t['levels'][l])
    for para in paras:
        out=[]
        for s in para.split('|'):
            n+=1; out.append({'id':f's{n}','text':s.strip(),'facts':[]})
        t['levels'][l].append(out)
add(R1,'A',"These are the facts the Bible gives about the fish and the city.|We can find each one in the book of Jonah.")
add(R1,'B',"These facts come from three different places in the book of Jonah.|The fact about the fish comes from the first chapter.|The fact about Jonah going to Nineveh comes from the third chapter.|The facts about the people and animals come from the last chapter.|A report puts facts like these together, so that a reader can find them in one place.","This report uses only what the Bible says.|It does not guess how the fish swallowed Jonah or what Jonah saw inside it.")
add(R1,'C',"Taken together, these facts suggest three things.|First, the Lord was in control of what happened to Jonah, because it was the Lord who sent the great fish.|Second, Nineveh was a very large place, which is why the book mentions how long it took to cross.|Third, the book ends with a question about the city, so the last fact in this report is really the Lord’s own reason for sending Jonah there.","This report uses only what the Bible says.|It does not guess how the fish swallowed Jonah or what Jonah saw inside it.")
add(J,'C',"Notice how each step begins with a word such as first, next, then, after that or finally.|These words tell the reader the order of the steps.")
add(A1,'A',"The Bible gives these facts about the ark.|We can see them together in the diagram.")
add(A1,'B',"The diagram shows these facts together.|The drawing is not to scale, so it shows the order of the decks and the place of the door, but not the exact size.|The words in bold are the ones a reader may need to look up: gopher wood, pitch, cubits and decks.")
add(A1,'C',"Reports like this often give measurements, and the measurements here are worth comparing.|The ark was 300 cubits long and only 50 cubits wide, so it was six times as long as it was wide.|It was 30 cubits high, which is a little more than half of its width.|These numbers describe a very long, low shape, more like a great box than a ship.","The report also leaves some things out.|It does not say how the rooms were arranged or how the ark was steered.|Where the Bible does not say, a report should say so too.")
add(M,'B',"Each step happened because of the one before it.")
add(M,'C',"Looking at the chain of events, each part has a reason.|The people could eat because the manna fell.|They could take only what they needed because the Lord set a rule.|They had to hurry in the morning because the sun melted the flakes.|And they gathered twice as much on the sixth day because of the Sabbath.")
add(H,'B',"The report gives the facts in the order that things happened.|First comes the danger, then the plan, then the work that was done.|Putting facts in order helps a reader see why each step was taken.|Each fact answers a question.")
add(H,'C',"This report is short, but it answers four questions a reader might ask.|Who was coming?|King Sennacherib of Assyria.|What did Hezekiah decide?|To block the water outside the city.|Who helped?|Many people.|What did he do with the water of the Gihon spring?|He channelled it to the west side of the city of David.|A good report makes these answers easy to find.|It does not say how long the work took.")
add(PS,'B',"Each step comes after the one before it, so the order matters.|A person who skipped a step would not be following the Lord’s instructions.")
add(PS,'C',"The instructions are written in a way that makes them easy to follow.|Each step begins with a word that shows the order, and each one tells the reader what to do.|The last step is written as a warning: nothing was to be left until morning.|A warning is often written as a rule, so that nobody can mistake it for a suggestion.")
add(CH,'A',"This is what the report tells us.")
add(CH,'B',"A report gives facts, and it gives them clearly.|This report has five facts.|They are about Pharaoh, his chariots, his reason for chasing the Israelites, the whole force and the place where the Israelites were found.|A reader can find each one quickly.|The report does not tell the Israelites’ side of the story.|That comes in other parts of Exodus.|The report uses the word “all” several times, so the reader can see that the whole of Egypt’s force was involved.")
add(CH,'C',"A report gives facts, and it gives them clearly.|This report has five facts.|They are about Pharaoh, his chariots, his reason for chasing the Israelites, the whole force and the place where the Israelites were found.|A reader can find each one quickly.|The report does not tell the Israelites’ side of the story.|That comes in other parts of Exodus.","It helps to picture the scene.|Hundreds of chariots with their officers, rows of horses, riders on horseback and soldiers on foot, all moved together across the dust of the desert.|Whoever stood by the sea would have seen the dust long before they heard the wheels.|The report ends with the two groups close together, and the sea at the back of the Israelites.|This is why the story that follows is so dramatic.")


add(CH,'B',"Each of these facts can be checked in the text of Exodus.")

# --- write, validate, review page ------------------------------------------------------
traps={'word-match','one-fact','opposite','true-but-irrelevant','wrong-tone','not-in-text','too-extreme'}
days={'d1':[E1],'d2':[R1],'d3':[J],'d4':[A1],'d5':[M],'quiz':[H,PS,WD,CH]}
errors=[];page=['<!doctype html><meta charset="utf-8"><title>Week 4 review</title><body style="font:18px/1.6 system-ui;max-width:44rem;margin:auto">']
for k,ts in days.items():
    json.dump(ts,open(f'../content/w04-{k}.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
    for t in ts:
        for l,(lo,hi) in {'A':(110,180),'B':(190,300),'C':(280,450)}.items():
            S=[s for p in t['levels'][l] for s in p]; n=sum(len(s['text'].replace('**','').split()) for s in S)
            print(t['id'],l,n)
            if not lo<=n<=hi: errors.append(f"{t['id']} {l}: {n} words")
            for f in t['anchorFacts']:
                if not any(f in s['facts'] for s in S): errors.append(f"{t['id']} {l}: missing {f}")
            sep='<br>' if t['genre']=='poem' else ' '
            page.append(f"<h2>{html.escape(t['title'])} ({l})</h2>"+''.join('<p>'+sep.join(f"<sup>{s['id'][1:]}</sup>{html.escape(s['text']).replace('**','')}" for s in p)+'</p>' for p in t['levels'][l]))
        page.append('<ul>'+''.join(f'<li>{html.escape(x)}</li>' for x in t['ledger'])+'</ul><p>Checked against Scripture by: ________ on ______</p>')
        for q in t['questions']:
            o=q['options']
            if len(o)!=4 or sum(bool(x.get('correct')) for x in o)!=1 or any(not x.get('correct') and x.get('trap') not in traps for x in o): errors.append(q['id']+': bad options')
            for l in 'ABC':
                ids={s['id'] for p in t['levels'][l] for s in p}; sp=q['evidence'].get(l,{}).get('spans')
                if not sp or any(x['sentence'] not in ids for x in sp): errors.append(f"{q['id']} {l}: no evidence")
open('../review-week3.html','w',encoding='utf8').write(''.join(page))
qq=[q for t in (H,PS,WD,CH) for q in t['questions']]
from collections import Counter; print('quiz mix',Counter(q['type'] for q in qq),len(qq))
print('\n'.join(errors) or 'Validator passed')
raise SystemExit(bool(errors))
