# Week 3 content: words, figurative language and poetry. Same format as week1.py. Sentences split by "|", a trailing ~1,2 tags anchor facts.
import json,random,html,sys
sys.path.insert(0,'.')
SM={'R':['TD1'],'LI':['CS5.1'],'CI':['CS5.3'],'I&I':['CS6.1'],'C&E':['TF5.2']}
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
    return {'id':id,'title':title,'genre':genre,'scripture':scr,'headings':headings,'week':3,'reviewed':None,'anchorFacts':{f'F{i}':x for i,x in enumerate(facts,1)},'levels':lv,'ledger':ledger,'questions':out,**extra}

V1=['V5.1'];V2=['V5.1','V6.1']
W1=T('w03-sea-01','Between the Walls of Water','narrative',['Exodus 14:5-22'],
['Pharaoh changed his mind and chased Israel with six hundred chariots','The Israelites saw the army, were terrified and cried out to the Lord and to Moses','Moses told them not to be afraid, to stand still, and that the Lord would fight for them','The Lord told Moses to lift his staff and stretch his hand over the sea','The cloud moved behind Israel, bringing darkness to the Egyptians and light to Israel','Moses stretched out his hand, and a strong east wind drove the sea back all night until the ground was dry','The Israelites went through the sea with a wall of water on each side'],
'''Pharaoh changed his mind. ~1|He sent his army to chase Israel. ~1|They pursued the people, which means they chased them. ~1|Six hundred chariots rushed after them. ~1
The Israelites saw the army coming. ~2|They were terrified, so they cried out to the Lord. ~2|"Why did you bring us out here to die?" they asked Moses. ~2
"Do not be afraid," said Moses. ~3|"Do not run away. Be still. The Lord will fight for you." ~3
The Lord told Moses to lift up his staff, the long stick he carried. ~4|"Hold your hand over the sea," said the Lord. ~4
The cloud moved behind Israel. ~5|It stood between them and the army. ~5|It was dark for the Egyptians, but it gave light to Israel. ~5
Moses held out his hand. ~6|A strong east wind blew all night. ~6|The sea was pushed back. ~6|There was dry ground! ~6
The people walked through the sea. ~7|There was a wall of water on their right. ~7|There was a wall of water on their left. ~7''',
'''Pharaoh changed his mind.|"What have we done?" he said. "We have let our workers go!" ~1
So he made ready his chariot and gathered his army, and he pursued the Israelites, that is, he chased after them. ~1|He took six hundred of his best chariots. ~1
When the Israelites looked up and saw the dust of the army behind them, they were terrified. ~2|They were so afraid that they cried out to the Lord. ~2|"Was there no room to bury us in Egypt?" they said to Moses. ~2|"Why did you bring us out here to die?" ~2
"Do not be afraid," said Moses. ~3|"Do not run away. Stand still and see how the Lord will save you today. The Lord will fight for you, and you need only be still." ~3
Then the Lord said to Moses, "Lift up your staff and stretch your hand over the sea." ~4|The staff was the long wooden stick that Moses always carried. ~4|"Then the Israelites will walk through on dry ground." ~4
The cloud that had gone ahead of Israel now moved behind them. ~5|It stood between the Israelites and the Egyptians. ~5|To the Egyptians it brought darkness, but to the Israelites it brought light. ~5
Moses stretched out his hand over the sea. ~6|All night the Lord drove the water back with a strong east wind. ~6|By morning there was dry land. ~6
So the Israelites went through the middle of the sea. ~7|There was a wall of water on their right hand and a wall of water on their left. ~7''',
'''There are few sounds more alarming than an army coming up behind you, and the Israelites heard it.
Pharaoh had changed his mind about letting them go.|"What have we done?" he asked his servants. "We have let Israel leave our service!" ~1|So he made ready his chariot, gathered his army and pursued the Israelites, which is to say, he hunted them down, taking six hundred of his finest chariots with him. ~1
The Israelites looked up and saw the dust of the Egyptians rising behind them. ~2|They were terrified: they were so frightened that they cried out to the Lord, and then turned on Moses. ~2|"Was it because there were no graves in Egypt that you brought us here to die in the wilderness?" they said. ~2
Moses answered them calmly.|"Do not be afraid," he said. "Do not run away, and do not give up. Stand still, and watch how the Lord will save you today. The Lord will fight for you, and you need only be still." ~3
Then the Lord said to Moses, "Lift up your staff, the long wooden stick that you carry, and stretch your hand over the sea, and the water will divide, so that the Israelites may go through on dry ground." ~4
Meanwhile the pillar of cloud, which had been leading the way, moved round behind the people and stood between them and the Egyptians. ~5|It was a strange cloud: to the Egyptians it brought darkness, but to the Israelites it gave light. ~5
Moses stretched out his hand over the sea.|All night the Lord drove the water back with a strong east wind, until the ground was dry. ~6
So the Israelites went into the sea on dry ground. ~7|On their right hand rose a wall of water, and on their left hand rose another. ~7''',
['Narrator: “There are few sounds more alarming…” and “It was a strange cloud” comment on the story.','Sensory: “the dust of the Egyptians rising” and “moved round behind” add picture to 14:9-10, 19.','Context clues planted for Monday: pursued (definition), terrified (cause), staff (example), “be still” (contrast with “run away”).','Restraint: the number of the Egyptian dead is not mentioned here; the passage ends with the crossing.','Not stated: “By morning there was dry land” (Levels A and B) joins 14:21-22; the verses say the wind blew all night.'],
[('LI','What does “pursued” mean in this text?','Chased',[('Welcomed','opposite'),('Escaped from','opposite'),('Waited for','not-in-text')],[1],['pursued','chase'],V1),
('LI','Why did the Israelites cry out to the Lord?','They were very frightened',[('They were very tired','not-in-text'),('They were very hungry','not-in-text'),('They were very proud','opposite')],[2],['terrified','afraid','frightened'],V1),
('LI','What was a staff?','A long wooden stick that Moses carried',[('A flag that Israel followed','not-in-text'),('A tent that Moses slept in','not-in-text'),('A sword that Moses held','word-match')],[4],['staff','stick'],V1),
('LI','What did Moses mean by “be still”?','Stay calm and do not run away',[('Be quiet and go to sleep','not-in-text'),('Stand and fight','opposite'),('Stop and eat','not-in-text')],[3],['still','run away'],V2),
('CI','How did the cloud help Israel?','It kept the army back by giving light to Israel and darkness to the Egyptians',[('It carried the people over the sea','not-in-text'),('It gave the people food','not-in-text'),('It led the army away','opposite')],[5],['cloud','darkness','light'],['CS5.3'])])

W2=T('w03-sea-02','The Sea Closes','narrative',['Exodus 14:23-31'],
['The Egyptians chased Israel into the sea with horses, chariots and horsemen','Early in the morning the Lord threw the Egyptian army into disorder','The wheels of the chariots stuck so that they could hardly drive','The Egyptians said they must flee because the Lord was fighting for Israel','The Lord told Moses to stretch out his hand, and the water returned over the army','Not one of the Egyptian army was left','The Israelites had walked through on dry ground, unharmed, with a wall of water on each side','The people saw the Lord’s great power and trusted him and Moses'],
'''The Egyptians rushed into the sea after Israel. ~1|They had horses, chariots and horsemen. ~1
Early in the morning the Lord looked at the army. ~2|The army fell into disorder. ~2|Everyone was mixed up. Nothing was in its right place. ~2
The wheels of the chariots stuck. ~3|It was hard to drive. ~3
"Let us run away from Israel!" cried the Egyptians. ~4|"The Lord is fighting for them!" ~4
The Lord said to Moses, "Stretch out your hand over the sea." ~5|Moses did, and the water returned. ~5|It came back to where it had been. ~5|It flowed over the chariots and horsemen. ~5
Not one of the army was left. ~6
But the Israelites had walked through the sea on dry ground. ~7|They were unharmed. They were not hurt at all. ~7|There was a wall of water on each side. ~7
The people saw how great the Lord’s power was. ~8|They trusted him, and they trusted Moses. ~8''',
'''The Egyptians went after Israel into the sea, every one of Pharaoh’s horses, chariots and horsemen. ~1
Early in the morning the Lord looked down on the Egyptian army and threw it into disorder. ~2|There was confusion everywhere, and nothing was where it should be. ~2
The wheels of their chariots stuck, so that they could hardly drive. ~3
"Let us flee from the Israelites!" cried the Egyptians. ~4|"The Lord is fighting for them against us!" ~4
Then the Lord said to Moses, "Stretch out your hand over the sea, so that the water may flow back over the Egyptians." ~5|Moses stretched out his hand, and at daybreak the sea returned to its place, coming back where it had been. ~5|The water flowed back and covered the chariots and horsemen, the whole army of Pharaoh that had followed Israel. ~5
Not one of them was left. ~6
But the Israelites had walked through on dry ground, with a wall of water on their right and a wall of water on their left. ~7|They had come through unharmed, without a scratch. ~7
When the people saw the great power of the Lord against the Egyptians, they feared the Lord and put their trust in him and in his servant Moses. ~8''',
'''It is one thing to follow a road, and another to find that the road is closing behind you.|The Egyptians had plunged into the sea after Israel, every one of Pharaoh’s horses, chariots and horsemen. ~1
Then, in the early morning, the Lord looked down on the Egyptian army and threw it into disorder. ~2|Nothing was where it should be, and the ranks that had been so orderly a moment before were mixed together in confusion. ~2
The wheels of their chariots stuck fast, so that they could hardly drive. ~3|"Let us flee from the Israelites!" the Egyptians cried. ~4|"The Lord is fighting for them against us!" ~4
Then the Lord said to Moses, "Stretch out your hand over the sea, so that the water may flow back over the Egyptians, over their chariots and their horsemen." ~5|Moses stretched out his hand, and as day broke the sea returned to its place, coming back to where it had been before. ~5|The Egyptians were running toward it, but the water flowed back and covered the chariots and horsemen, the whole army of Pharaoh that had followed Israel into the sea. ~5|Not one of them was left. ~6|Over the sea where the army had been there was a great stillness, and the only sound was the water settling back into its bed.
Yet the Israelites had gone through the middle of the sea on dry ground, with a wall of water on their right hand and a wall of water on their left. ~7|They had come through unharmed, without so much as a scratch. ~7
The people saw the great power that the Lord had used against the Egyptians, and they feared the Lord, and they put their trust in him and in his servant Moses. ~8''',
['Narrator: “It is one thing to follow a road…” comments on the story.','Restraint: the verses say the Egyptians were thrown into the sea and not one survived; the passage states this once and gives no detail (14:27-28).','Words with parts for Tuesday: disorder (dis- + order), unharmed (un- + harm + -ed), returned (re- + turn + -ed).','Not stated: that the Egyptians “were running toward” the sea is from 14:27 (“the Egyptians fled against it”).'],
[('LI','What does “disorder” mean in this text?','Confusion, with nothing in its right place',[('A large and shiny army','not-in-text'),('A strong, tidy line','opposite'),('A loud shout','not-in-text')],[2],['disorder','confusion','mixed'],V2),
('LI','What does “unharmed” mean about the Israelites?','They were not hurt',[('They were not fed','not-in-text'),('They were not able to walk','opposite'),('They were not brave','not-in-text')],[7],['unharmed','scratch','hurt'],V2),
('LI','What happened when the sea “returned” to its place?','The water came back to where it had been',[('The sea moved to a new place','opposite'),('The sea became deeper','not-in-text'),('The sea turned to dry land','opposite')],[5],['returned','came back','coming back'],V1),
('LI','Why did the Egyptians say they must flee?','They saw the Lord was fighting for Israel',[('They had run out of food','not-in-text'),('They could not find Pharaoh','not-in-text'),('They thought Israel’s army was bigger','word-match')],[4],['flee','run away','fighting'],['CS5.1']),
('CI','Why did the Israelites trust the Lord and Moses at the end?','They had seen what the Lord did to the Egyptians at the sea',[('Moses gave them a feast','not-in-text'),('Pharaoh had asked them to come back','opposite'),('The cloud told them to','true-but-irrelevant')],[5,6,8],['power','trust','feared'],['CS5.3'])])

K=T('w03-carmel-01','Fire on Mount Carmel','narrative',['1 Kings 18:20-29'],
['Ahab gathered all Israel and the prophets of Baal on Mount Carmel','Elijah asked how long they would halt between two opinions, and the people said nothing','Elijah was the only prophet of the Lord left, while Baal had four hundred and fifty','Elijah proposed a test: two bulls on altars with no fire, and the God who answered with fire would be God','The prophets of Baal called on Baal from morning until noon, but there was no answer','They danced around the altar','At noon Elijah made fun of them, saying their god might be busy, away or asleep','They shouted louder until evening, but there was no voice and no answer'],
'''King Ahab gathered all Israel on Mount Carmel. ~1|The prophets of Baal were there too. ~1
Elijah stood before the people. ~2|"How long will you halt between two opinions?" he asked. ~2|"If the Lord is God, follow him. If Baal is God, follow him." ~2|The people said nothing. ~2
"I am the only prophet of the Lord left," said Elijah. ~3|"But Baal has four hundred and fifty prophets." ~3
"Let us have a test," said Elijah. ~4|"Get two bulls. Each side will put one on an altar, with no fire." ~4|"The God who answers with fire is the true God." ~4|"Good!" said the people. ~4
The prophets of Baal prepared their bull. ~5|They called on Baal from morning until noon. ~5|"O Baal, answer us!" they cried. ~5|But there was no voice. ~5|Nobody answered. ~5
They danced around the altar. ~6
At noon Elijah made fun of them. ~7|"Shout louder!" he said. ~7|"Maybe Baal is busy. Maybe he is away. Maybe he is asleep!" ~7
They shouted louder. ~8|They went on until the evening. ~8|There was no voice and no answer. ~8''',
'''King Ahab sent word through all Israel and gathered the people on Mount Carmel, along with the prophets of Baal. ~1
Elijah came forward and stood before them all.|"How long will you halt between two opinions?" he asked. ~2|"If the Lord is God, follow him. But if Baal is God, then follow him." ~2|The people did not say a word. ~2
"I am the only prophet of the Lord left," said Elijah, "but Baal has four hundred and fifty prophets." ~3
"Here is a test," he said. ~4|"Let us have two bulls. The prophets of Baal will take one and put it on their altar, and I will take the other and put it on mine, but neither of us will light a fire." ~4|"Then you call on the name of your god, and I will call on the name of the Lord. The God who answers with fire is the true God." ~4|"That is a good plan," the people answered. ~4
So the prophets of Baal took their bull and prepared it. ~5|From morning until noon they called, "O Baal, answer us!" ~5|But there was no voice, and nobody answered. ~5|All the while they danced around the altar they had made. ~6
At noon Elijah began to make fun of them. ~7|"Shout louder!" he said. "Surely he is a god! Maybe he is thinking, or busy, or away on a journey. Maybe he is asleep and must be woken up!" ~7
So they shouted louder, and they went on and on until the time of the evening sacrifice. ~8|But there was no voice, and nobody answered, and nobody paid any attention. ~8''',
'''Some days have a moment that decides everything, and on Mount Carmel that moment had arrived.
King Ahab had sent word through all Israel, and the people had gathered on the mountain, together with the prophets of Baal. ~1
Elijah walked out in front of them all and spoke.|"How long will you halt between two opinions?" he asked. ~2|"If the Lord is God, follow him; but if Baal is God, then follow him." ~2|Nobody in that great crowd said a single word. ~2
"I am the only prophet of the Lord that is left," said Elijah, "but Baal has four hundred and fifty prophets." ~3|It must have looked like a very unequal contest.
"Here is a test," he went on. ~4|"Let two bulls be given to us. The prophets of Baal may choose one and prepare it, and lay it on the wood, but put no fire under it. I will prepare the other and lay it on the wood in the same way, and put no fire under it. Then you call on the name of your god, and I will call on the name of the Lord, and the god who answers by fire, he is God." ~4|And all the people answered, "It is well spoken." ~4
So the prophets of Baal took their bull and prepared it, and from morning until noon they called, "O Baal, answer us!" ~5|There was no voice, and no one answered. ~5|And all the while they leaped about the altar that they had made. ~6
By noon Elijah was mocking them.|"Cry aloud!" he said. "He is a god, after all! Perhaps he is deep in thought, or busy, or on a journey. Perhaps he is asleep, and must be woken up!" ~7
They shouted louder, and they went on raving until the time of the evening sacrifice. ~8|Still there was no voice, no answer, and no one who paid attention. ~8''',
['Narrator: “Some days have a moment that decides everything” and “It must have looked like a very unequal contest” comment on the story (the second is hedged).','Idiom: “halt between two opinions” appears at every level in the same wording for Wednesday’s idiom question.','Restraint: the verse about the prophets of Baal cutting themselves (18:28) is left out at all levels.','Tone: Elijah’s remarks at noon (18:27) are mockery; the text calls it mocking, and the Level A line “made fun of them” says the same.'],
[('LI','What does “halt between two opinions” mean?','To be unable to decide between two choices',[('To stop and sit down','word-match'),('To agree with both sides','opposite'),('To argue loudly','not-in-text')],[2],['halt','two opinions'],['V6.2']),
('R','How many prophets of Baal were there?','Four hundred and fifty',[('Four hundred','word-match'),('Forty-five','word-match'),('Only one','opposite')],[3],['four hundred and fifty'],['TD1']),
('LI','Why did Elijah suggest the test with fire?','To show clearly which God was real',[('To warm the people up','not-in-text'),('To cook a meal for the crowd','not-in-text'),('To keep the prophets of Baal busy','not-in-text')],[4],['fire','true God','test'],['CS5.1']),
('LI','What was Elijah doing when he said Baal might be asleep?','Making fun of the prophets of Baal',[('Praying quietly for them','wrong-tone'),('Asking them for help','wrong-tone'),('Telling them the truth about Baal’s habits','wrong-tone')],[7],['asleep','mock','fun'],['CS5.1']),
('CI','What does the story show about the prophets of Baal’s calling?','They called for hours, but nothing answered',[('They stopped when Elijah spoke','opposite'),('Baal answered them quietly','opposite'),('They gave up at noon','opposite')],[5,6,8],['no voice','nobody answered','evening'],['CS5.3'])])

P1=T('w03-fire-01','The Fire Fell','poem',['1 Kings 18:30-39'],
['Elijah called the people near and mended the broken altar of the Lord','He took twelve stones, one for each tribe of Israel','He dug a trench round the altar, and laid the wood and the bull on it','Water was poured three times over the offering and the wood, until the trench was full','At the time of the evening sacrifice Elijah prayed that all would know the Lord was God','Fire fell and burned up the offering, the wood, the stones and the dust, and licked up the water in the trench','The people fell on their faces and said, "The Lord, he is God!"'],
'''The altar of the Lord lay broken. ~1|Elijah called, "Come near!" ~1|He built it up with careful hands ~1|while all the folk drew near. ~1
He took twelve stones, one for each tribe. ~2|They stood like twelve brothers in a row. ~2|He dug a trench around the altar ~3|and set the wood below. ~3
He laid the bull upon the wood. ~3|"Pour water!" Elijah said. ~4|They poured it once, they poured it twice, ~4|they poured it a third time too, ~4|till the water filled the trench ~4|and soaked the wood right through. ~4
The evening hour was coming. ~5|The sky was a held breath. ~5|Elijah prayed, "Lord, answer me, ~5|so all may know you are God." ~5
Then fire fell down from heaven! ~6|It burned the bull and wood. ~6|It burned the stones and dust. ~6|The fire licked up the water, ~6|and the trench was dry. ~6
The people fell upon their faces. ~7|"The Lord, he is God!" they said. ~7|"The Lord, he is God!" ~7''',
'''The altar of the Lord lay broken, ~1|its stones were scattered round. ~1|Elijah called the people near ~1|and mended it with his own hands. ~1
He gathered twelve stones from the ground, ~2|one for each tribe of Israel, ~2|and they stood like twelve brothers in a row, ~2|the sons of Jacob, side by side. ~2
He dug a trench around the altar, ~3|he heaped the wood up high, ~3|he cut the bull and laid it down, ~3|and all the crowd stood by. ~3
"Fill four jars with water," he said, ~4|"and pour it on the wood!" ~4|They poured it once, they poured it twice, ~4|they poured it a third time too, ~4|till water ran around the stones ~4|and filled the trench right through. ~4
The evening hour came slowly. ~5|The sky was a held breath. ~5|Elijah stepped up to the altar ~5|and prayed, "Lord God, hear me, ~5|so that this people will know ~5|that you are God indeed." ~5
Then down came fire from heaven! ~6|It burned the bull and the wood, ~6|it burned the stones and the dust, ~6|and the fire licked up the water ~6|that filled the trench below. ~6
The people fell on their faces. ~7|"The Lord, he is God!" they cried. ~7|"The Lord, he is God!" ~7''',
'''The altar of the Lord lay broken, ~1|its stones tumbled and torn, ~1|and Elijah said to the watching crowd, ~1|"Come close to me," and mended it by hand. ~1
Then he gathered twelve stones from the ground, ~2|one for every tribe of Israel, ~2|and they stood like twelve brothers in a row, ~2|the sons of Jacob, shoulder to shoulder. ~2
He dug a trench around the altar, ~3|wide enough to sow with seed, ~3|and he piled the wood, and cut the bull, ~3|and laid it on the wood, and waited. ~3
"Fill four jars with water," he said, ~4|"and pour it on the offering and the wood!" ~4|They poured it once, and they poured it twice, ~4|and they poured it a third time too, ~4|till the water ran down round the altar ~4|and filled the trench to the brim. ~4
No spark could live in that drenched wood. ~4|No flame could have crept in. ~4
The evening hour crept slowly in. ~5|The sky was a held breath, ~5|the crowd was a held breath, ~5|and Elijah came forward and prayed: ~5|"Lord, God of Abraham, Isaac and Israel, ~5|let it be known this day that you are God, ~5|and that I have done all this at your word." ~5
Then, from the silence, fire fell! ~6|It burned the bull and the wood, ~6|it burned the stones and the dust, ~6|and the fire licked up the water ~6|that lay in the trench below. ~6|and nothing was left but blackened stone. ~6
No one spoke, and no one moved. ~6|The smoke rose slowly, grey and thin, ~6|above the place where the altar stood. ~6
The people stared, and then they fell, ~7|each one, upon his face. ~7|"The Lord, he is God!" they cried. ~7|"The Lord, he is God!" ~7''',
['Narrator: “No spark could live in that drenched wood” comments on why the soaking matters; the verses do not say why Elijah did it.','Figurative language added by the poet: simile “like twelve brothers”, metaphor “the sky was a held breath”, personification “the fire licked up the water”. The verses (18:38) say the fire “licked up” the water; the figures of speech are the poet’s.','Sensory: “crept slowly in”, “shoulder to shoulder”.','Poem: the added lines about the smoke, the silence and the blackened stone are the poet’s imagery. 18:38 lists what the fire burned up.','Variant note: the “four jars” and the three pourings are from 18:33-34; the amount of water is not stated.'],
[('LI','What does the simile “like twelve brothers” suggest about the stones?','They belonged together as one family',[('They were all the same size','not-in-text'),('They were arguing with each other','opposite'),('They were very heavy','true-but-irrelevant')],[2],['twelve brothers','twelve stones'],['TF5.2']),
('LI','What does the metaphor “the sky was a held breath” show?','Everyone was waiting tensely',[('The sky was empty and clear','opposite'),('It was a windy evening','not-in-text'),('The people were asleep','opposite')],[5],['held breath','evening'],['TF5.2']),
('C&E','Why does the poet say “the fire licked up the water”?','To make the fire seem alive and hungry',[('To show the fire was small','opposite'),('To explain how animals drink','not-in-text'),('To show the water was dirty','not-in-text')],[6],['licked'],['TF5.2']),
('R','How many stones did Elijah take?','Twelve',[('Four','word-match'),('Three','word-match'),('Seven','not-in-text')],[2],['twelve'],['TD1']),
('CI','How does the poem show that the Lord’s answer was unmistakable?','The fire burned everything, even the water',[('The wood caught fire from a spark','opposite'),('Elijah lit the fire himself','opposite'),('The people lit torches','not-in-text')],[4,6],['licked','burned','water'],['CS5.3'])])

P2=T('w03-walls-01','Walls of Water','poem',['Exodus 14'],
['The Egyptians chased behind the Israelites while the sea lay in front, and the people were frightened','Moses told the people not to be afraid because the Lord would fight for them','Moses stretched out his hand, and a strong wind blew all night','The sea parted, and the people had dry ground with walls of water on both sides','The people crossed over, and the cloud stood behind them','The water came back and the Egyptian army was gone','The people saw the Lord’s great power and trusted him'],
'''The Egyptians chased behind them. ~1|The sea lay in front. ~1|The people were trapped and frightened. ~1|They cried, "What shall we do?" ~1
"Do not be afraid," said Moses. ~2|"The Lord will fight for you." ~2
Moses stretched his hand out wide. ~3|A strong wind blew all night. ~3|The sea held its breath. ~3
Then it parted left and right. ~4|The sea was a road, ~4|and walls of water stood on either side. ~4
The people walked through on dry ground, ~5|like children running home. ~5|The cloud stood behind them, ~5|between them and the foe. ~5
The Egyptians followed after. ~6|The water rushed back. ~6|The army was gone. ~6
The people saw the Lord’s great power. ~7|They trusted him and Moses. ~7|Their fear was over now. ~7''',
'''The Egyptians came thundering behind them. ~1|The sea lay in front, wide and deep. ~1|The people stood trapped on the shore, ~1|and they cried out in fear. ~1|The wind was silent, and the night was dark. ~1
"Do not be afraid," said Moses. ~2|"Stand still, and you will see. ~2|The Lord will fight for you today, ~2|and you need only be still." ~2
Moses stretched his hand over the water, ~3|and a strong east wind blew all night. ~3|The sea held its breath, ~3|and the waves leaned back to listen. ~3|The night went on, and the waves stood waiting. ~3
Then the sea was split in two. ~4|The sea was a road, ~4|a road of dry and shining ground, ~4|with walls of water on each side. ~4
The people hurried down the road, ~5|like children running home. ~5|The great cloud shifted round behind them ~5|and stood between them and their foe. ~5
The Egyptians drove into the sea, ~6|but the walls leaned in again. ~6|The water rushed back to its place, ~6|and the army was gone. ~6
The people stood upon the shore. ~7|They saw the Lord’s great power, ~7|and they put their trust in him ~7|and in Moses, his servant. ~7''',
'''The Egyptians came thundering behind them, ~1|wheels and hooves and shouting, ~1|and the sea lay wide in front, ~1|dark and deep and cold. ~1|The people were trapped on the shore, ~1|and they cried out in terror, ~1|"Have you brought us out here to die?" ~1
"Do not be afraid," said Moses. ~2|"Stand still, and you will see ~2|how the Lord will save you today. ~2|The Lord will fight for you, ~2|and you need only be still." ~2
Then Moses stretched his hand over the water, ~3|and a strong east wind began to blow. ~3|It blew all through the night. ~3|The sea held its breath, ~3|and the waves leaned back to listen. ~3
At last the sea was split in two. ~4|The sea was a road, ~4|a road of dry and shining ground, ~4|with walls of water on each side, ~4|standing tall and still like watchers. ~4
The people hurried down the road, ~5|like children running home. ~5|The great cloud shifted round behind them ~5|and stood between them and their foe, ~5|dark to the Egyptians, bright to Israel. ~5
The cloud was a wall as well, ~5|a wall of dark for the Egyptians, ~5|a wall of light for Israel, ~5|so that all night long the two armies ~5|never came near to one another. ~5
The Egyptians drove into the sea, ~6|but the walls leaned in again. ~6|The water rushed back to its place, ~6|and when the morning light had come, ~6|the great army was gone. ~6
The people stood upon the shore ~7|and saw the Lord’s great power, ~7|and the fear that had held them like a chain ~7|fell away, and they trusted him, ~7|and Moses, his servant. ~7|The sea lay quiet in the morning sun, ~7|as if nothing had happened there. ~7''',
['Poem: the poem, not Scripture, carries the figurative language: metaphor “the sea was a road”, personification “the sea held its breath”, simile “like children running home”. The verses give no such comparisons.','Sensory and imagined: “the waves leaned back to listen”, “standing tall and still like watchers”, “wheels and hooves and shouting” are the poet’s pictures.','Restraint: the Egyptians’ end is stated in one line (“the army was gone”), with no detail (14:27-28).','Poem: the added stanza about the cloud as a wall is the poet’s picture of 14:19-20, which says the cloud stood between the camps so that “the one came not near the other all night”.','Same events as Monday’s and Tuesday’s texts; students already know the story, so the questions focus on how the poem is written.'],
[('LI','What does the metaphor “the sea was a road” show?','The sea became a path for the people to walk on',[('The sea was full of traffic','not-in-text'),('The sea was far away','opposite'),('The sea was very noisy','not-in-text')],[4],['road','dry'],['TF5.2']),
('LI','What mood do the opening lines create?','Fear and danger',[('Peace and calm','opposite'),('Joy and laughter','opposite'),('Boredom and sleepiness','not-in-text')],[1],['trapped','frightened','cried'],['TF5.2']),
('C&E','Why does the poet say “the sea held its breath”?','To make the sea seem alive and waiting',[('To show the sea was cold','not-in-text'),('To show the people were swimming','opposite'),('To explain how the wind blew','true-but-irrelevant')],[3],['held its breath','wind'],['TF5.2']),
('R','What blew all night?','A strong east wind',[('A storm of sand','not-in-text'),('A cold north wind','word-match'),('The Egyptian horns','not-in-text')],[3],['wind'],['TD1']),
('CI','How does the poem show that the people’s feelings changed?','They were frightened at first and trusted the Lord at the end',[('They were calm at first and fearful at the end','opposite'),('They were angry at first and sleepy at the end','not-in-text'),('They stayed afraid all the way through','opposite')],[1,7],['afraid','frightened','trust'],['CS5.3'])])

QR=T('w03-quiz-ravens','The Ravens at the Brook','poem',['1 Kings 17:1-6'],
['Elijah told King Ahab that no rain or dew would fall until he said so','The Lord told Elijah to go east and hide by the brook Cherith','Elijah would drink from the brook','The Lord told the ravens to bring him food there','Elijah did as the Lord said and stayed by the brook','The ravens brought bread and meat every morning and every evening'],
'''Elijah spoke to King Ahab. ~1|"No rain will fall," he said. ~1|"No dew will wet the ground ~1|until I say the word." ~1
Then the Lord spoke to Elijah. ~2|"Go east," he said, "and hide. ~2|Hide by the brook called Cherith, ~2|east of the Jordan’s side. ~2
"You will drink from the brook. ~3|I have told the ravens to come. ~4|They will bring you food." ~4
Elijah did just as he was told. ~5|He went and stayed by the brook. ~5|The brook sang as it ran along, ~5|and Elijah sat and looked. ~5
Morning came, and ravens came ~6|with bread and meat to eat. ~6|Evening came, and ravens came ~6|with more to eat. ~6
Elijah drank from the cool, clear brook. ~3|The brook sang all day long. ~3''',
'''Elijah went to King Ahab. ~1|"There will be no rain," he said, ~1|"and not a drop of dew, ~1|until I give the word." ~1
Then the Lord said to Elijah, ~2|"Leave this place, and hide. ~2|Go east, and find the brook called Cherith, ~2|east of the Jordan’s side. ~2
"You will drink from the brook. ~3|And I have told the ravens ~4|to feed you there each day." ~4
It was a quiet place, a hidden place, ~2|with water running over stones. ~2|No one would find him there, ~2|and he was not alone. ~5
Elijah did just as the Lord said. ~5|He went and stayed beside the brook, ~5|and the brook sang as it hurried by, ~5|over its stones, all the way. ~5
Each morning, the ravens came, ~6|black wings against the sky, ~6|with bread and meat in their beaks, ~6|and they laid it down and left. ~6
And each evening, the ravens came again ~6|with bread and meat once more. ~6|Elijah ate his fill, ~6|and drank from the cool, clear brook. ~3
So the days went by, ~6|one after another, ~6|with the brook to drink from ~3|and the ravens every dawn, ~6|and the Lord kept his word. ~6''',
'''Elijah walked into the palace of King Ahab, ~1|and he spoke without a bow: ~1|"There will be no dew, and no rain, ~1|for years, unless I say so." ~1
Then the word of the Lord came to him: ~2|"Leave this place, and turn toward the east, ~2|and hide by the brook called Cherith, ~2|east of the Jordan’s flowing side. ~2
"You will drink from the brook, ~3|and I have told the ravens ~4|that they must feed you there." ~4
It was a hidden place, a quiet place, ~2|with water running over stones, ~2|and no one from the palace ~2|would think to look for him there. ~2
Now Elijah might have wondered ~5|how ravens, of all the birds, ~5|could ever be trusted with a meal. ~5|But he did just as the Lord had said. ~5|He went, and stayed beside the brook, ~5|and the brook sang as it hurried by, ~5|over its stones, all the way. ~5
Each morning, the ravens came, ~6|black wings against the sky, ~6|with bread and meat in their beaks, ~6|and they laid it down and left. ~6|And each evening, they came again, ~6|with bread and meat once more. ~6
So Elijah ate his fill, ~6|and drank from the cool, clear brook, ~3|and waited for the word of the Lord ~5|in a place the king did not know. ~5
The days went by like beads on a string, ~6|and each day was the same: ~6|the water, the wings, the bread and the meat, ~6|and the Lord who kept his word. ~6
And the brook, the brook, it never tired, ~5|but sang its quiet song, ~5|as if it too were glad to serve ~5|the Lord who sent it on its way, ~5|and Elijah listened as he ate. ~5''',
['Poem: the poem carries the figurative language. “The brook sang” is the poet’s personification; 17:5-6 say only that he stayed by the brook and drank from it.','Hedged: “Elijah might have wondered how ravens… could ever be trusted” is not stated.','Not stated: that Elijah hid because the king might be angry. 17:3 says “hide yourself”; the question asks for an inference.','Poem: the lines about the quiet hidden place, the days going by “like beads on a string” and the brook that “never tired” are the poet’s imagery, not stated in the verses.','Detail: “east of the Jordan” is from 17:3-5 (the brook Cherith “before the Jordan”). [Please verify the location wording.]'],
[('R','Where did the Lord tell Elijah to hide?','By the brook Cherith',[('By the river Jordan','word-match'),('In a cave','not-in-text'),('In the king’s palace','opposite')],[2],['Cherith','brook'],['TD1']),
('LI','Why did the Lord tell Elijah to hide?','Elijah had told Ahab the rain would stop, and the king might be angry',[('The ravens needed a nest','not-in-text'),('Elijah was lost in the desert','not-in-text'),('The brook was about to dry up','not-in-text')],[1,2],['hide','no rain','dew'],['CS5.1']),
('LI','What does it show that the ravens came every morning and evening?','The Lord provided for Elijah every day',[('The ravens were lonely','not-in-text'),('Elijah was very hungry','not-in-text'),('The brook was dry','opposite')],[6],['Each morning','morning','evening','each evening'],['CS5.1']),
('CI','What can you tell about how Elijah responded to the Lord’s word?','He trusted it and did as he was told',[('He argued and then left','opposite'),('He ignored the instructions','opposite'),('He asked the ravens for money','not-in-text')],[2,5],['did just as','as he was told','stayed'],['CS5.3']),
('C&E','Why does the poet say “the brook sang”?','To make the water seem alive and cheerful',[('To show the brook was noisy and annoying','wrong-tone'),('To tell us birds were singing','word-match'),('To show that Elijah was singing','not-in-text')],[5],['sang'],['TF5.2'])])

QL=T('w03-quiz-loaves','The Boy’s Lunch','poem',['John 6:1-13'],
['A great crowd followed Jesus up a hillside','Jesus asked where to buy bread, and Philip said that wages for many months would not be enough','Andrew found a boy with five barley loaves and two small fish and wondered what they were among so many','Jesus had the people sit down on the grass, about five thousand men','Jesus gave thanks and shared out the bread and fish, and everyone had as much as they wanted','Twelve baskets of leftovers were gathered'],
'''A big crowd followed Jesus ~1|up a hill, to hear and to see. ~1
"Where can we buy bread?" asked Jesus. ~2|"For all these people to eat?" ~2|"Not even a whole year’s wages ~2|would buy enough," said Philip. ~2
But Andrew found a boy ~3|with five small loaves and two fish. ~3|"What are they among so many?" he said. ~3
"Make the people sit," said Jesus. ~4|The grass was a green table. ~4|Five thousand men sat down. ~4
Jesus gave thanks for the food. ~5|He shared out the bread and the fish. ~5|Everyone had as much as they wanted. ~5
"Gather up the pieces," said Jesus. ~6|They filled twelve baskets full. ~6|It all began with a boy’s small lunch. ~6''',
'''A great crowd followed Jesus ~1|up the hillside, to hear and to see. ~1|It was springtime, and the hills were green, ~1|and the feast of Passover was near. ~1
"Where can we buy bread," asked Jesus, ~2|"for all these people to eat?" ~2|Philip shook his head and said, ~2|"Wages for many months ~2|would not buy enough for each to have a bite." ~2
But Andrew had found a boy ~3|with five small barley loaves and two little fish. ~3|"But what are they among so many?" he asked. ~3
"Make the people sit down," said Jesus, ~4|and the grass was a green table, ~4|and five thousand men sat down upon it, ~4|and the sun was warm above them, ~4|and the crowd grew still. ~4
Then Jesus took the loaves and gave thanks, ~5|and shared out the bread and the fish, ~5|and everyone had as much as they wanted. ~5
Hands passed the bread along the rows, ~5|and the little fish went round, ~5|until every person had enough, ~5|and no one went away hungry. ~5
"Gather up the pieces that are left," said Jesus, ~6|"so that nothing is wasted." ~6|They filled twelve baskets with the scraps. ~6|And it had all begun with a boy’s small lunch. ~6''',
'''A great crowd was following Jesus, ~1|up the hillside, to hear and to see, ~1|for they had watched him heal the sick, ~1|and they wanted to be near him. ~1|It was springtime, and the hills were green, ~1|and the feast of Passover was near. ~1
"Where can we buy bread," Jesus asked Philip, ~2|"for all these people to eat?" ~2|Philip shook his head. ~2|"Wages for many months ~2|would not buy enough for each to have a bite." ~2|Philip did the sum and sighed. ~2|It could not be done. ~2
But Andrew, his brother Peter’s friend, ~3|had found a boy among the crowd ~3|with five small barley loaves and two little fish. ~3|"But what are they among so many?" he asked. ~3
"Make the people sit down," said Jesus, ~4|and the grass was a green table, ~4|and the people settled down upon it, ~4|about five thousand men, ~4|with the women and children besides, perhaps. ~4|It was a hillside in the springtime, soft and green, ~4|and the whole crowd grew still and quiet. ~4
Then Jesus took the loaves and gave thanks, ~5|and shared out the bread and the fish, ~5|and everyone had as much as they wanted. ~5|No one was left hungry. ~5
Hands passed the bread along the rows, ~5|and the little fish went round, ~5|until every person had enough, ~5|and no one went away hungry. ~5
"Gather up the pieces that are left," said Jesus, ~6|"so that nothing is wasted." ~6|They filled twelve baskets with the scraps ~6|from five loaves and two small fish. ~6
Twelve baskets, and a story ~6|to tell for ever after: ~6|how a boy’s small gift, once given, ~6|was more than enough for all. ~6|And it had all begun with a boy’s small lunch. ~6''',
['Poem: the poem carries the figurative language. “The grass was a green table” is the poet’s metaphor.','Hedged: “with the women and children besides, perhaps” is hedged. John 6:10 counts only the men.','Not stated: that the boy offered his lunch willingly. John 6:9 says only that he had it; the last line (“a boy’s small lunch”) is the poet’s summary.','Detail: “wages for many months” stands for “two hundred denarii” in 6:7. [Please verify the conversion.]','Background: “for they had watched him heal the sick” is from 6:2, and “springtime… the feast of Passover was near” is from 6:4.','Poem: “Philip did the sum and sighed” and “Hands passed the bread along the rows” are the poet’s imagery.'],
[('R','How many loaves did the boy have?','Five',[('Two','word-match'),('Twelve','true-but-irrelevant'),('Seven','not-in-text')],[3],['five','five small','five loaves'],['TD1']),
('LI','Why did Andrew doubt the boy’s food would be enough?','There were far too many people for so little food',[('The boy would not share it','not-in-text'),('The food was bad','not-in-text'),('Jesus had already eaten','not-in-text')],[3,4],['among so many','so many'],['CS5.1']),
('LI','What does the metaphor “the grass was a green table” suggest?','The people were ready to be fed, like guests at a meal',[('The people were eating the grass','word-match'),('There was a real table on the hill','opposite'),('The grass was cut into squares','not-in-text')],[4],['green table','sit'],['TF5.2']),
('LI','What does “wages” mean in this poem?','Money paid for work',[('A kind of bread','not-in-text'),('Food shared at a feast','not-in-text'),('A crowd of workers','word-match')],[2],['wages','buy'],['V5.1']),
('I&I','What is the main message of the poem?','A small gift can be used to do great things',[('Boys should not carry their lunch','not-in-text'),('Crowds are hard to feed','true-but-irrelevant'),('Barley bread is the best bread','not-in-text')],[3,5,6],['boy','lunch','twelve baskets'],['CS6.1'])])

QN=T('w03-quiz-net','The Full Nets','narrative',['Luke 5:1-11'],
['A crowd pressed round Jesus by the Lake of Gennesaret, and he taught from Simon’s boat','Jesus told Simon to put out into deep water and let down his nets','Simon said they had worked all night and caught nothing, but they would do it at Jesus’s word','They caught so many fish that the nets began to tear','They called to their partners in the other boat, and both boats began to sink','Simon Peter fell at Jesus’s knees and said, "Go away from me, Lord, I am a sinful man"','Jesus said, "Do not be afraid; from now on you will catch people"','They left everything and followed Jesus'],
'''A crowd pushed close to Jesus. ~1|He was standing by the lake. ~1|Two empty boats lay at the edge. ~1|Jesus got into one. ~1|It belonged to Simon. ~1|Jesus taught the people from the boat. ~1
When he had finished, he spoke to Simon. ~2|"Go out into the deep water," he said. ~2|"Let down your nets." ~2
"Master, we worked all night," said Simon. ~3|"We caught nothing." ~3|"But because you say so, I will do it." ~3
They let down the nets. ~4|They caught so many fish that the nets began to tear! ~4
Simon waved to his partners in the other boat. They were the men who fished with him. ~5|They came and filled both boats. ~5|The boats began to sink. ~5
Simon Peter fell at the feet of Jesus. ~6|"Go away from me, Lord," he said. ~6|"I am a sinful man." ~6
"Do not be afraid," said Jesus. ~7|"From now on you will catch people." ~7
They brought the boats to the shore. ~8|They left everything. ~8|They followed Jesus. ~8''',
'''One morning a crowd was pressing so close to Jesus that he had little room to stand by the Lake of Gennesaret. ~1|He saw two boats at the water’s edge, with the fishermen washing their nets. ~1|He stepped into the one that belonged to Simon, and asked him to push out a little way. ~1|Then he sat down and taught the people from the boat. ~1
When he had finished speaking, he said to Simon, "Put out into the deep water, and let down your nets for a catch." ~2
"Master," Simon answered, "we have worked all night long and have caught nothing. ~3|But because you say so, I will let down the nets." ~3
When they had done so, they caught such a great number of fish that their nets began to tear. ~4
They signalled to their partners in the other boat to come and help. ~5|They came, and they filled both boats so full that the boats began to sink. ~5
When Simon Peter saw it, he fell down at the knees of Jesus. ~6|"Go away from me, Lord," he said, "for I am a sinful man!" ~6
But Jesus said to Simon, "Do not be afraid. ~7|From now on you will catch people." ~7
So they brought their boats to the shore, and they left everything, and they followed Jesus. ~8''',
'''It is hard to teach when a crowd is pressing in on you, and Jesus found that the people were crowding him so close to the Lake of Gennesaret that he had hardly any room to stand. ~1|He saw two boats at the water’s edge, with the fishermen washing their nets. ~1|He stepped into the one that belonged to Simon, and asked him to push out a little from the shore, and then he sat down and taught the crowd from the boat. ~1
When he had finished speaking, he said to Simon, "Put out into the deep water, and let down your nets for a catch." ~2
Simon might well have rolled his eyes.|He was a fisherman, and he knew his lake.|"Master," he answered, "we have worked hard all night long and have caught nothing. ~3|But because you say so, I will let down the nets." ~3
When they had done so, they caught such a great number of fish that their nets began to tear. ~4
They signalled to their partners in the other boat to come and help them. ~5|They came, and they filled both boats so full that the boats began to sink. ~5
Simon Peter saw what had happened, and he fell down at the knees of Jesus. ~6|"Go away from me, Lord," he said, "for I am a sinful man!" ~6
But Jesus said to Simon, "Do not be afraid. ~7|From now on you will catch people." ~7
So they brought their boats back to land. ~8|And then these men, who had just taken the biggest catch of their lives, left everything, and followed Jesus. ~8|It was a morning that none of them would forget.|Nothing in their lives would be quite the same again.''',
['Narrator: “It is hard to teach when a crowd is pressing in on you” and “who had just taken the biggest catch of their lives” comment on the story.','Vocabulary clue added for the quiz: Level A says “They were the men who fished with him”, which defines “partners” (B and C say “come and help”).','Hedged: “Simon might well have rolled his eyes” is not stated; 5:5 says only that Simon explained the night’s work and then agreed.','Sensory: “washing their nets” is in 5:2.','Not stated: how the fishermen felt about Jesus. The questions ask for an inference from what they did.'],
[('R','What had Simon and his crew caught all night?','Nothing',[('A few small fish','not-in-text'),('A net full of fish','opposite'),('Two boats','word-match')],[3],['nothing','caught nothing'],['TD1']),
('LI','Why did Simon let down his nets even though he was tired?','He trusted Jesus’s word',[('He wanted to show the crowd his skill','not-in-text'),('He was afraid of the crowd','not-in-text'),('He had seen fish near the boat','not-in-text')],[3],['because you say so','say so'],['CS5.1']),
('LI','Who were Simon’s “partners” in the other boat?','Men who worked with him',[('Strangers who wanted a ride','not-in-text'),('Men who were fishing against him','opposite'),('Soldiers who guarded the lake','not-in-text')],[5],['partners','come and help','fished with'],['V5.1']),
('LI','What did Jesus mean by “you will catch people”?','Peter would help people follow him',[('Peter would use bigger nets','word-match'),('Peter would stop being a fisherman and become a cook','not-in-text'),('Peter would find lost swimmers','not-in-text')],[7],['catch people'],['V6.2','CS5.1']),
('CI','What does the end of the story show about how the fishermen felt about Jesus?','They respected him enough to leave everything and follow him',[('They were afraid of him and ran away','opposite'),('They wanted to sell their fish','not-in-text'),('They wanted to keep their boats','opposite')],[6,8],['left everything','followed','Go away'],['CS5.3'])])

QB=T('w03-quiz-basket','The Escape in the Basket','narrative',['Acts 9:23-25'],
['After many days a group of people plotted to kill Saul','Saul learned of the plot','They watched the city gates day and night in order to kill him','His disciples took him by night','They lowered him in a basket through an opening in the wall'],
'''Saul had been telling people in the city of Damascus about Jesus. ~
Some of them were very angry. ~1|They made a plan to kill him. ~1
Saul heard about the plan. ~2
The angry men watched the city gates. ~3|They watched day and night. ~3|They wanted to kill Saul when he came out. ~3
Saul’s friends were his disciples. ~4|They helped him. ~4|One night they took him to the city wall. ~4|It was a dark night, and everything was quiet.
There was an opening in the wall. ~5|They found a big basket. ~5|They lowered Saul down in the basket. ~5|Saul went down, down, down, ~5|and he was safe on the ground outside the wall. ~5''',
'''Saul had been telling people in the city of Damascus that Jesus is the Son of God. ~|Many of them were amazed, but others were angry. ~
After many days had passed, a group of them made a plan to kill him. ~1|But Saul found out about the plan. ~2|He must have known how dangerous the city had become.
Damascus was a walled city, and a man could only leave it by the gates.|They were watching the gates of the city, day and night, so that they could kill him when he came out. ~3|It must have seemed that Saul was trapped.
So one night his disciples, the friends who followed him, took him. ~4|They went quietly, so that no one would hear. ~4|They led him to the wall of the city, where there was an opening. ~5|They had a large basket ready, and they lowered Saul through the opening in the wall, down to the ground outside. ~5|Down he went, slowly, past the stones of the wall, until his feet touched the ground. ~5|It was a dark and quiet night.|He was safe, thanks to his friends.|Perhaps the watchers at the gates never knew.''',
'''It is hard to hide a man in a city that has only a few gates, and the people of Damascus had found that out.
Saul had been telling the people of Damascus that Jesus is the Son of God. ~|Many were amazed, but others were angry. ~
After many days had passed, a group of them made a plan to kill him. ~1|But their plan became known to Saul. ~2|He may well have wondered what to do next.
It was a serious plan.|Damascus was a walled city, and a man could only leave it by the gates.|They were watching the gates of the city, day and night, so that they could kill him if he came out. ~3
There would have been no way for a man to walk out through a gate unseen.|But Saul’s friends were resourceful.|Sometimes the best plan is the quietest one.
So one night his disciples, the friends who followed him, took him. ~4|They went quietly, so that no one would hear them. ~4|They led him to the wall of the city, where there was an opening. ~5|There they had a large basket ready, and they lowered Saul through the opening in the wall, down to the ground outside. ~5
Imagine hanging in a basket in the dark, with the wall rising above you and the ground somewhere far below.|Down he went, slowly, past the stones of the wall, until his feet touched the ground.|It was a dark and quiet night.|Nobody shouted, nobody ran, and not a word was spoken.|He was safe, because his friends had thought of something that the watchers had not.|Perhaps the men at the gates, who were waiting so carefully, never knew he had gone.''',
['Narrator: “It is hard to hide a man in a city that has only a few gates” and “But Saul’s friends were resourceful” comment on the story.','Vocabulary clue added for the quiz: “his disciples, the friends who followed him” (Levels B and C) and “Saul’s friends were his disciples” (Level A) define “disciples”.','Context: the sentences about Saul telling the people of Damascus about Jesus are from Acts 9:20-22, just before the passage. They are not anchor facts.','Hedged: “Perhaps the men at the gates… never knew he had gone” is not stated.','Sensory: “Imagine hanging in a basket in the dark” and “Down he went, slowly, past the stones of the wall” are the narrator’s pictures. “Damascus was a walled city” is background from 9:24-25 (gates and wall).','Hedged: “He may well have wondered what to do next” and “It must have seemed that Saul was trapped” are not stated.'],
[('LI','Why did Saul’s friends take him out at night?','The gates were watched, so they needed to get him out unseen',[('They wanted to go to a party','not-in-text'),('The gates were closed for the night','true-but-irrelevant'),('Saul was afraid of the dark','not-in-text')],[3,4],['night','gates','watched'],['CS5.1']),
('LI','Who were Saul’s “disciples”?','The friends who followed him',[('The men who watched the gates','opposite'),('The people who wanted to hurt him','opposite'),('The guards of the wall','opposite')],[4],['disciples','friends who followed'],['V5.1','V6.1']),
('LI','What does the disciples’ action show about how they saw Saul?','They cared about keeping him safe',[('They wanted to get rid of him','opposite'),('They were angry with him','opposite'),('They wanted to test his strength','not-in-text')],[4,5],['disciples','lowered'],['CS5.1']),
('CI','What does the story show about the plot against Saul?','It was serious, but it was beaten by a quiet plan',[('It was a joke that no one took seriously','opposite'),('It was stopped by the king','not-in-text'),('It was never really planned','opposite')],[1,3,5],['plan','kill','lowered'],['CS5.3']),
('I&I','Which statement is best supported by the whole text?','Saul escaped because other people helped him',[('Saul escaped by himself','opposite'),('Saul was never in danger','opposite'),('The men at the gate found him','opposite')],[4,5],['disciples','lowered','took him'],['CS6.1'])])

# A question that was swapped after the quiz was in use gets a new id, so results saved earlier stay valid.
RENAME={'w03-quiz-loaves-q04': 'w03-quiz-loaves-q04v', 'w03-quiz-net-q03': 'w03-quiz-net-q03v', 'w03-quiz-basket-q02': 'w03-quiz-basket-q02v'}
for _t in (QR,QL,QN,QB):
    for _q in _t['questions']: _q['id']=RENAME.get(_q['id'],_q['id'])

# --- write, validate, review page ------------------------------------------------------
traps={'word-match','one-fact','opposite','true-but-irrelevant','wrong-tone','not-in-text','too-extreme'}
days={'d1':[W1],'d2':[W2],'d3':[K],'d4':[P1],'d5':[P2],'quiz':[QR,QL,QN,QB]}
errors=[];page=['<!doctype html><meta charset="utf-8"><title>Week 3 review</title><body style="font:18px/1.6 system-ui;max-width:44rem;margin:auto">']
for k,ts in days.items():
    json.dump(ts,open(f'../content/w03-{k}.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
    for t in ts:
        for l,(lo,hi) in {'A':(110,180),'B':(190,300),'C':(280,450)}.items():
            S=[s for p in t['levels'][l] for s in p]; n=sum(len(s['text'].split()) for s in S)
            print(t['id'],l,n)
            if not lo<=n<=hi: errors.append(f"{t['id']} {l}: {n} words")
            for f in t['anchorFacts']:
                if not any(f in s['facts'] for s in S): errors.append(f"{t['id']} {l}: missing {f}")
            sep='<br>' if t['genre']=='poem' else ' '
            page.append(f"<h2>{html.escape(t['title'])} ({l})</h2>"+''.join('<p>'+sep.join(f"<sup>{s['id'][1:]}</sup>{html.escape(s['text'])}" for s in p)+'</p>' for p in t['levels'][l]))
        page.append('<ul>'+''.join(f'<li>{html.escape(x)}</li>' for x in t['ledger'])+'</ul><p>Checked against Scripture by: ________ on ______</p>')
        for q in t['questions']:
            o=q['options']
            if len(o)!=4 or sum(bool(x.get('correct')) for x in o)!=1 or any(not x.get('correct') and x.get('trap') not in traps for x in o): errors.append(q['id']+': bad options')
            for l in 'ABC':
                ids={s['id'] for p in t['levels'][l] for s in p}; sp=q['evidence'].get(l,{}).get('spans')
                if not sp or any(x['sentence'] not in ids for x in sp): errors.append(f"{q['id']} {l}: no evidence")
open('../review-week3.html','w',encoding='utf8').write(''.join(page))
qq=[q for t in (QR,QL,QN,QB) for q in t['questions']]
from collections import Counter; print('quiz mix',Counter(q['type'] for q in qq),len(qq))
print('\n'.join(errors) or 'Validator passed')
raise SystemExit(bool(errors))
