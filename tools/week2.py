# Week 2 content: local inference in stories. Same format as week1.py. Sentences split by "|", a trailing ~1,2 tags anchor facts.
import json,random,html,sys
sys.path.insert(0,'.')
SM={'R':['TD1'],'LI':['CS5.1'],'CI':['CS5.3'],'I&I':['CS6.1']}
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
        out.append({'id':f'{id}-q{i:02}','passage':id,'type':ty,'strands':more[0] if more else (smap.get(ty,SM[ty]) if isinstance(smap,dict) else smap),'stem':stem,'options':opts,'evidence':ev,'levelsAvailable':list('ABC')})
    return {'id':id,'title':title,'genre':genre,'scripture':scr,'headings':headings,'week':2,'reviewed':None,'anchorFacts':{f'F{i}':x for i,x in enumerate(facts,1)},'levels':lv,'ledger':ledger,'questions':out,**extra}

G=T('w02-gideon-01','Gideon and the Shrinking Army','narrative',['Judges 7:1-8'],
['Gideon’s army camped at the spring of Harod with Midian in the valley','The Lord said Gideon had too many men','The Lord did not want Israel to boast that their own strength had saved them','Gideon let the frightened men go home, leaving ten thousand','The Lord said there were still too many and sent them to the water','Three hundred men lapped water from their hands, but the rest knelt to drink','The Lord said he would save Israel with the three hundred','Gideon sent the others home and kept the three hundred'],
'''Gideon and his army camped by the spring of Harod. ~1|The enemy camp lay in the valley below. ~1
Then the Lord spoke to Gideon. ~2|"You have too many men," he said. ~2|"Israel might boast. They might say, ‘We won by our own strength.’" ~3
So Gideon spoke to his men. ~4|"Anyone who is afraid may go home," he said. ~4|Twenty-two thousand men left. ~4|Ten thousand stayed. ~4
"There are still too many," said the Lord. ~5|"Take them down to the water." ~5
Gideon watched how the men drank. ~6|Most men knelt down and put their faces in the water. ~6|But three hundred men scooped water in their hands and lapped it up. ~6
"I will save you with the three hundred," said the Lord. ~7
Gideon sent the other men home. ~8|He kept the three hundred. ~8''',
'''Gideon and all his men camped beside the spring of Harod, and below them, in the valley to the north, lay the camp of Midian. ~1
But the Lord had a surprise for Gideon.|"You have too many men," he said. ~2|"If I give Midian into your hands now, Israel will boast. They will say, ‘Our own strength has saved us.’" ~3
So Gideon made an announcement: anyone who was trembling with fear could go home. ~4|Twenty-two thousand men turned and left, and only ten thousand stayed. ~4
The tents on the hillside must have looked much emptier now.|Surely that was enough?|No. "There are still too many," said the Lord. ~5|"Bring them down to the water, and I will test them for you there." ~5
At the water Gideon watched carefully.|Most of the men knelt down and drank with their faces close to the stream. ~6|But three hundred scooped the water into their hands and lapped it up. ~6
Then the Lord said, "With these three hundred I will save you." ~7|It was not what any soldier would have expected to hear.
So Gideon sent the rest of Israel home, and kept only the three hundred. ~8|Three hundred men against a valley full of Midianites!''',
'''Armies like to be big, and Gideon’s was big enough to be proud of.|Early in the morning he led it to the spring of Harod and set up camp, while out of sight, in the valley to the north below the hill of Moreh, lay the army of Midian. ~1
Then the Lord said something that no general wants to hear.|"You have too many men," he told Gideon. ~2|"If I give Midian into your hands like this, Israel will boast and say that their own strength has saved them." ~3
So Gideon announced to the whole camp that anyone who was trembling with fear might turn round and go home. ~4|Twenty-two thousand did so at once, and only ten thousand were left. ~4
Surely ten thousand was small enough!|But the Lord said, "There are still too many. Take them down to the water, and I will sort them out for you there." ~5
It was a strange kind of test, and Gideon must have wondered what it could possibly prove.
Most of the men knelt down and drank with their mouths close to the stream. ~6|Three hundred, however, cupped the water in their hands and lapped it from there. ~6|"With the three hundred who lapped I will save you," said the Lord, "and give Midian into your hand." ~7
So Gideon sent every other man back to his tent. ~8|He kept the three hundred, who took the food and the trumpets of the rest. ~8
For an army that had once been so large, it was a very small band that now stood on the hill above the valley.|Nobody there could have said how a battle was to be won by so few, but the Lord had made his promise, and his promise did not depend on numbers.''',
['Narrator: “Surely that was enough?”, “Armies like to be big” and “something that no general wants to hear” comment on the story.','Hedged: “Gideon must have wondered” is not stated in the text.','Sensory: “faces close to the stream” and “cupped the water in their hands” describe the drinking in the text (7:5-6).','Not stated: that the men who left were “afraid” is given in the text (Gideon’s offer, 7:3); the numbers 22,000 and 10,000 are from 7:3.'],
[('LI','Why did the Lord say Gideon had too many men?','So Israel could not boast that they won alone',[('Because there was not enough food at the spring','not-in-text'),('Because the Midianites had already run away','not-in-text'),('Because Gideon wanted a bigger army','opposite')],[3],['boast','strength']),
('R','How many men stayed after the frightened men went home?','Ten thousand',[('Twenty-two thousand','true-but-irrelevant'),('Three hundred','true-but-irrelevant'),('Thirty-two thousand','not-in-text')],[4],['Ten thousand','ten thousand']),
('LI','Why did twenty-two thousand men go home?','Gideon said anyone who was afraid could leave',[('The Lord sent them away','true-but-irrelevant'),('They had lost an earlier battle','not-in-text'),('They wanted to drink at the spring','word-match')],[4],['afraid','fear']),
('LI','Why did Gideon take the men down to the water?','The Lord used it to choose which men to keep',[('The men needed a rest','not-in-text'),('The enemy was camped there','word-match'),('Gideon wanted to wash the army','not-in-text')],[5,6,7],['water','test']),
('CI','What does the story show about how the Lord wanted Israel to win?','By trusting him and not a big army',[('By having the biggest army','opposite'),('By fighting without any rest','not-in-text'),('By hiding from the enemy','not-in-text')],[3,7],['boast','save'])])

J=T('w02-jars-01','The Night of the Jars','narrative',['Judges 7:15-22'],
['Gideon heard the dream and what it meant, and he worshipped','Gideon divided the three hundred into three companies','Every man had a trumpet and an empty jar with a torch inside','Gideon told them to watch him and do as he did','They came to the edge of the camp just after the guards were changed in the night','They blew the trumpets, smashed the jars and shouted "A sword for the Lord and for Gideon!"','Every man stood in his place round the camp','The Midianites ran away shouting, and the Lord set their swords against each other'],
'''Gideon heard about a dream and what it meant. ~1|He bowed down and thanked God. ~1
Then he split his three hundred men into three groups. ~2|He gave every man a trumpet. ~3|He gave every man an empty jar with a torch inside. ~3
"Watch me," said Gideon. ~4|"Do what I do." ~4
In the dark of night they crept to the edge of the enemy camp. ~5|The guards had just changed. ~5
Then Gideon blew his trumpet. ~6|All the men blew theirs. ~6|They smashed the jars and held up the torches. ~6|"A sword for the Lord and for Gideon!" they shouted. ~6
Every man stood in his place around the camp. ~7
The enemy woke up in a panic. ~8|They ran away, shouting. ~8|The Lord made them turn their swords on each other. ~8''',
'''When Gideon heard the dream and what it meant, he knelt down and worshipped the Lord. ~1|Then he hurried back to the camp. "Get up!" he said. "The Lord has given Midian into your hands."|It was a bold plan, and it needed every man to follow it.
He divided the three hundred men into three companies. ~2|Into every man’s hand he put a trumpet, and an empty jar with a burning torch hidden inside. ~3
"Watch me and do as I do," he told them. ~4|"When I reach the edge of the camp, follow me. When I blow my trumpet, blow yours." ~4
So in the dark of the night, just after the guards had been changed, Gideon and his hundred came to the edge of the enemy camp. ~5
Then it all happened at once.|The trumpets blared. ~6|The jars shattered. ~6|The torches blazed up, and from every side came the shout, "A sword for the Lord and for Gideon!" ~6
Every one of the three hundred stood in his place around the camp. ~7
But the Midianites woke to noise and fire on every side, and they ran, crying out as they fled. ~8|The Lord set every man’s sword against his neighbour. ~8''',
'''Gideon had heard the dream, and he had heard what it meant, and the first thing he did was not to cheer but to kneel down and worship the Lord. ~1|Only then did he go back to the camp. "Get up," he told his men, "for the Lord has given the army of Midian into your hands."
Next he divided the three hundred into three companies. ~2|He put into every man’s hand a trumpet, and also an empty jar with a torch burning inside it. ~3
"Watch me," he said, "and do exactly as I do. When I come to the edge of the camp, follow me. When I blow my trumpet, you must blow yours on every side, and shout, ‘For the Lord and for Gideon!’" ~4
It was the beginning of the middle watch of the night, and the guards had only just been posted, when Gideon and his hundred crept up to the edge of the enemy camp. ~5
Then the dark broke into pieces.|Three hundred trumpets sounded together. ~6|Three hundred jars were smashed, and the torches that had been hidden in them flared up. ~6|The shout rolled across the valley: "A sword for the Lord and for Gideon!" ~6
Everything depended on every man doing his part at exactly the same moment.|Yet the men of Gideon did not rush forward.|Every man stood in his place around the camp, with a torch in one hand and a trumpet in the other. ~7
It was not the kind of attack that anyone could have expected from three hundred men.|It was the Midianites who moved. ~8|Woken by noise and light from every direction, the whole camp ran, shouting as it went. ~8|And the Lord set the swords of the enemy against one another. ~8''',
['Narrator: “Then it all happened at once”, “Then the dark broke into pieces” and “It was the Midianites who moved” are comments on the pace.','Sensory: “the dark of the night”, “blared”, “shattered”, “blazed up” and “rolled across the valley” add sound and light the verses imply but do not describe.','Restraint: the verses after 7:22 (the pursuit) are left out.','Not stated: the Midianites’ feelings. Questions about them ask for an inference from their actions.'],
[('R','What did every man in Gideon’s army carry?','A trumpet and a jar with a torch inside',[('A sword and a shield','not-in-text'),('A trumpet and a sword','one-fact'),('A jar of water and a torch','word-match')],[3],['trumpet','jar']),
('LI','How did Gideon feel about the Lord’s promise?','Thankful and trusting',[('Bored and tired','not-in-text'),('Worried and doubtful','opposite'),('Proud and boastful','opposite')],[1],['worship','knelt','bowed']),
('LI','Why did Gideon tell his men to watch him?','So they could do what he did at the right moment',[('So they would know where the enemy slept','not-in-text'),('Because he wanted to hide from the guards','not-in-text'),('So they could learn to blow trumpets','one-fact')],[4],['watch','do as I do','Do what I do','do exactly']),
('LI','How did the Midianites feel when they woke up?','Frightened and confused',[('Calm and ready to fight','opposite'),('Proud of their victory','opposite'),('Sleepy and bored','not-in-text')],[8],['ran','panic','fled']),
('CI','How does the writer show that the attack was carefully planned?','Gideon gave orders about what to carry and when to blow',[('Gideon fought the guards alone first','not-in-text'),('The men attacked at noon','not-in-text'),('The enemy agreed on the time','not-in-text')],[3,4],['trumpet','watch','blow'])])

D1=T('w02-daniel-01','Daniel Will Not Stop Praying','narrative',['Daniel 6:1-10'],
['King Darius set up a hundred and twenty governors with three leaders over them, and Daniel was one','Daniel did better than the others, and the king planned to put him over the whole kingdom','The other leaders looked for a fault in Daniel but found none, because he was faithful','They said they would only find a charge against him in the law of his God','They talked the king into signing a law that for thirty days no one could pray to anyone but the king, on pain of the lions’ den','Daniel heard the law was signed and went home','He prayed three times a day at windows facing Jerusalem, as he always had'],
'''King Darius ruled a big kingdom. ~1|He chose a hundred and twenty men to rule parts of it. ~1|Over them he put three leaders. ~1|Daniel was one of the three. ~1
Daniel did his work better than all the others. ~2|The king planned to put him over the whole kingdom. ~2
The other leaders wanted to find fault with Daniel. ~3|They found nothing, because Daniel was honest and faithful. ~3
"We will only catch him in the law of his God," they said. ~4
So they went to the king and asked him to sign a new law. ~5|For thirty days, no one could pray to any god or man except the king. ~5|Anyone who did would be thrown to the lions. ~5|The king signed it. ~5
Daniel heard about the law. ~6|He went home. ~6
He had windows that opened toward Jerusalem. ~7|Three times a day he knelt and prayed, just as he always had. ~7''',
'''King Darius, who ruled Babylon, chose a hundred and twenty governors to look after his kingdom, with three presidents above them. ~1|Daniel was one of the three. ~1
Daniel was so good at his work that he stood out from all the rest, and the king planned to set him over the whole kingdom. ~2
The other officials tried to find some fault in the way Daniel did his work, but they could not, because he was faithful and never careless. ~3
"We shall never find a charge against this Daniel," they said, "unless it has to do with the law of his God." ~4
So they crowded into the king’s room and asked him to make a law. ~5|"For thirty days," they said, "anyone who prays to any god or man except you, O king, shall be thrown into the den of lions." ~5|Darius liked the sound of it, and he signed it. ~5
When Daniel learned that the law had been signed, he went home. ~6|In his room the windows faced Jerusalem. ~7|There, three times a day, he knelt and prayed and gave thanks to his God, exactly as he had always done. ~7''',
'''King Darius had a great deal of kingdom to manage, and so he chose a hundred and twenty governors to manage it for him, with three presidents set over them. ~1|Daniel was one of the three. ~1
It was a clever trap, for it used Daniel’s own faithfulness against him.|It soon became clear that Daniel was the best of them all, for he had an excellent spirit, and the king planned to set him over the whole kingdom. ~2
Naturally the other officials did not like this.|They went looking for some fault in the way Daniel ran his affairs, but they found no neglect and no mistake, because he was faithful. ~3
At last they said to one another, "We shall never find a charge against this Daniel unless it concerns the law of his God." ~4
So the whole crowd of them went to the king, and they spoke smoothly.|"May the king live for ever!" they said. ~5|"We all agree that you should make a law: for thirty days, anyone who prays to any god or man except you, O king, shall be thrown into the den of lions." ~5|They did not mention that this would catch Daniel.|Darius, who was pleased to be honoured, put his name to it, and the king signed it. ~5
His enemies could hardly have chosen a better plan.|Anyone watching might have wondered whether Daniel would now pray more quietly, or even stop.|Daniel knew perfectly well what had happened.|When he heard that the law was signed, he went straight home. ~6|There, in his room, the windows stood open toward Jerusalem, and three times a day he knelt, prayed and gave thanks to his God, just as he had always done. ~7''',
['Narrator: “Naturally the other officials did not like this” and “They did not mention that this would catch Daniel” are comments; the verses say they sought a charge (6:4) but do not state their feelings.','Hedged or inferred: “Darius liked the sound of it” and “pleased to be honoured” are inference from 6:7-9, not stated.','Sensory: “spoke smoothly”, “open toward Jerusalem” (6:10).','Reference words: every level contains the exact phrases “the law of his God” and “signed it” for the Wednesday questions.'],
[('LI','In the words “the law of his God”, whose God is meant?','Daniel’s',[('King Darius’s','true-but-irrelevant'),('The officials’','true-but-irrelevant'),('The lions’','not-in-text')],[4],['his God']),
('LI','In “the king signed it”, what is “it”?','The new law about prayer',[('The den of lions','true-but-irrelevant'),('A report about Daniel','not-in-text'),('A letter to Jerusalem','not-in-text')],[5],['signed it','signed']),
('R','For how long did the new law last?','Thirty days',[('Three days','word-match'),('A hundred and twenty days','word-match'),('For ever','not-in-text')],[5],['thirty days','thirty']),
('LI','Why did the officials go to the king?','They wanted a law that would catch Daniel for praying',[('They wanted more land for the king','not-in-text'),('They wanted to thank him for his work','opposite'),('They wanted Daniel’s work to be easier','opposite')],[3,4,5],['law','charge','fault']),
('LI','What does it show that Daniel prayed three times a day after the law was signed?','He kept doing what he had always done',[('He had not heard about the law','opposite'),('He wanted the king to see him','not-in-text'),('He was afraid of the officials','opposite')],[6,7],['three times','always','as he'])],
{'R':['TD1'],'LI':['TD1','CS5.1'],'CI':['CS5.3'],'I&I':['CS6.1']})

D2=T('w02-daniel-02','The Den of Lions','narrative',['Daniel 6:11-23'],
['The officials found Daniel praying and asking God for help','They reminded the king of his law, and he knew it could not be changed','The king was very upset and tried until sunset to save Daniel','The king ordered Daniel put in the den, saying his God would rescue him','A stone was put over the den and sealed with the rings of the king and his nobles','The king went home and would not eat or sleep','At dawn the king hurried to the den and called to Daniel','Daniel said God sent an angel to shut the lions’ mouths because he was innocent','The king was glad, and Daniel was lifted out without a mark because he trusted his God'],
'''The leaders came and found Daniel. ~1|He was praying and asking God for help. ~1
They ran to the king. ~2|"Your law says no one can pray to anyone but you," they said. ~2|"Daniel has broken it." ~2|The king knew the law could not be changed. ~2
The king was very upset. ~3|He tried all day to find a way to save Daniel. ~3|But the sun went down. ~3
At last the king gave the order. ~4|Daniel was put in the den of lions. ~4|"Your God will rescue you," said the king. ~4
A stone was rolled over the door. ~5|The king pressed his ring on it to seal it. ~5
The king went home. ~6|He would not eat. ~6|He could not sleep. ~6
At dawn he ran to the den. ~7|"Daniel!" he called. "Has your God saved you?" ~7
"Yes!" said Daniel. ~8|"God sent his angel. He shut the lions’ mouths. I did nothing wrong." ~8
The king was glad. ~9|Daniel was lifted out. ~9|He was not hurt at all, because he trusted his God. ~9''',
'''The officials came together and found Daniel praying, asking his God for help. ~1
At once they hurried to the king. ~2|"Did you not sign a law," they said, "that anyone who prays to another god or man for thirty days will be thrown to the lions? Daniel has broken it!" ~2|The king knew that a law of that kind could not be changed. ~2
He was very upset. ~3|All day long, until the sun went down, he tried to find some way to save Daniel. ~3
But in the end he had to give the order, and Daniel was put in the den of lions. ~4|"May your God, whom you serve all the time, rescue you," said the king. ~4
A stone was brought and laid over the opening of the den. ~5|The king sealed it with his own ring, and with the rings of his nobles. ~5
Then the king went back to his palace. ~6|He would not eat, he would have no music, and he could not sleep. ~6
At the first light of dawn he got up and hurried to the den. ~7|In a sad voice he called, "Daniel! Has your God been able to save you?" ~7
"O king, live for ever!" Daniel answered. ~8|"My God sent his angel and shut the lions’ mouths. I was found innocent, and I have done you no wrong." ~8
The king was overjoyed, and Daniel was lifted out of the den. ~9|There was not a mark on him, because he had trusted his God. ~9''',
'''The officials who had set the trap did not need to wait long.|They gathered outside Daniel’s house and found him on his knees, praying and asking his God for help. ~1
At once they hurried to the king.|"Did you not sign a law," they asked, "that anyone who prays to any god or man for thirty days, except to you, shall be thrown into the den of lions? Daniel has broken it!" ~2|The king knew only too well that a law of the Medes and Persians could not be changed. ~2
He was greatly upset, and for the rest of that day, until the sun went down, he worked to find some way of rescuing Daniel. ~3
But the officials returned and reminded him of the law, and the king had no choice.|He gave the order, and Daniel was brought and put into the den of lions. ~4|"May your God, whom you serve all the time, rescue you," said the king. ~4
A stone was dragged across the mouth of the den, and the king sealed it with his own ring and with the rings of his nobles, so that nothing could be changed. ~5
Then he went back to his palace and passed the night without food or music, and sleep would not come to him. ~6
At the first light of dawn he got up and hurried to the den. ~7|In a voice full of sorrow he called out, "Daniel, servant of the living God, has your God been able to save you?" ~7
The answer came from inside the den.|"O king, live for ever! My God sent his angel and shut the lions’ mouths, so that they have not hurt me, because I was found innocent before him. And before you, O king, I have done nothing wrong." ~8
The king was overjoyed.|He gave orders that Daniel be lifted out of the den, and when he was lifted out there was not a mark on him, because he had trusted his God. ~9''',
['Narrator: “The officials who had set the trap did not need to wait long” comments on the story.','Sensory: “dragged across the mouth of the den”, “in a voice full of sorrow”, “At the first light of dawn”.','Not stated: the king’s reasons for fasting. The text reports the facts (6:18), and questions ask the student to infer why.','Restraint: the fate of the officials (6:24) is left for the Friday recount.'],
[('LI','Why was the king upset when the officials spoke to him?','He saw the law would trap Daniel and could not be changed',[('He had forgotten who Daniel was','not-in-text'),('He wanted the officials punished at once','not-in-text'),('He thought Daniel had insulted him','opposite')],[2,3],['could not be changed','upset']),
('LI','What did the king hope when he spoke to Daniel before the stone was put in place?','That Daniel’s God would save him',[('That the lions would not be hungry','not-in-text'),('That Daniel would say sorry','not-in-text'),('That the officials would forgive Daniel','not-in-text')],[4],['rescue','God']),
('LI','Why did the king not eat or sleep that night?','He was worried about Daniel',[('He was angry at the lions','not-in-text'),('He was afraid of the officials','not-in-text'),('He was busy with his guests','opposite')],[3,6],['not eat','sleep','food']),
('LI','Why did the king hurry to the den at dawn?','He hoped Daniel was still alive',[('He wanted to feed the lions','not-in-text'),('He had forgotten to seal the stone','not-in-text'),('He wanted to question the officials','not-in-text')],[6,7],['hurried','ran','dawn']),
('LI','Why was Daniel unhurt, according to the story?','God sent an angel to shut the lions’ mouths',[('The lions were not hungry','not-in-text'),('The stone kept the lions away','true-but-irrelevant'),('The king rescued him','opposite')],[8,9],['angel','innocent','trusted'])])

R=T('w02-daniel-03','A Morning at the Den','recount',['Daniel 6:19-28'],
['The king got up at first light and hurried to the den','He called to Daniel in a sad voice, asking if his God had saved him','Daniel answered that God sent an angel to shut the lions’ mouths','The king was overjoyed, and Daniel was lifted out without a wound','The king ordered the men who had accused Daniel to be put in the den','The king wrote to all the peoples that they should respect Daniel’s God, the living God who lasts for ever','Daniel did well while Darius was king'],
'''The king got up very early. ~1|He ran to the den of lions. ~1
"Daniel!" he called in a sad voice. ~2|"Has your God saved you?" ~2
"Yes, O king," said Daniel. ~3|"God sent his angel. The angel shut the lions’ mouths." ~3
The king was filled with joy. ~4|Daniel was lifted out of the den. ~4|There was not a mark on him. ~4
Then the king gave an order. ~5|The men who had spoken against Daniel were put in the den. ~5
The king wrote a letter to everyone in his kingdom. ~6|"Show respect for Daniel’s God," he wrote. ~6|"He is the living God, and he lasts for ever." ~6
After that Daniel did well. ~7|He did well all the time Darius was king. ~7''',
'''It had been a long night for the king.|At the first light of dawn he got up and hurried to the den of lions. ~1
In a sad voice he called out, "Daniel, servant of the living God, has your God, whom you serve all the time, been able to save you?" ~2
"O king, live for ever!" answered Daniel. ~3|"My God sent his angel, and the angel shut the lions’ mouths, so they have not hurt me. I was found innocent before him, and I have done you no wrong, O king." ~3
The king was overjoyed. ~4|He gave orders for Daniel to be lifted out, and there was not a scratch on him, because he had trusted his God. ~4
Then the king gave another order. ~5|The men who had accused Daniel were brought and put in the den instead. ~5
After that, King Darius wrote to all the peoples of every nation and language in his kingdom. ~6|"May peace be yours in full measure," he began. ~6|"I make a law that in every part of my kingdom people must respect and fear the God of Daniel. He is the living God, and he lasts for ever." ~6|"He rescues and he saves," the king wrote, "and he has saved Daniel from the lions." ~6
And Daniel did well all through the reign of Darius, and through the reign of Cyrus the Persian after him. ~7''',
'''If you had been in Babylon on the morning after the night in the den, you would have seen a king who had hardly slept.|At the first light of dawn he got up and hurried to the den of lions. ~1
In a voice full of sorrow, he called out, "Daniel, servant of the living God, has your God, whom you serve all the time, been able to save you?" ~2
The answer came at once.|"O king, live for ever!" said Daniel. ~3|"My God sent his angel, and the angel shut the lions’ mouths, so that they have not hurt me. I was found innocent before him, and before you also, O king, I have done no harm." ~3
The king was overjoyed.|At his command Daniel was lifted out of the den, and when they looked at him there was not a wound to be found, because he had trusted in his God. ~4
Then the king gave another command.|The men who had accused Daniel were brought and put into the den in his place. ~5
Afterwards, King Darius wrote to every nation and language in his kingdom.|"May peace be yours in full measure," he began. ~6|"I make a law that in all my kingdom people must tremble before the God of Daniel and respect him. For he is the living God, and he lasts for ever. His kingdom will never be destroyed, and his rule will have no end." ~6|"He rescues and he saves," the king wrote. "He does signs and wonders in heaven and on earth, and he has saved Daniel from the power of the lions." ~6
It is worth noticing how much had changed in a single night.|A king who had signed one law was now writing another, and this one honoured the God of the man he had nearly lost.
So it was that Daniel did well, not only in the days of King Darius, but afterwards, in the reign of Cyrus the Persian. ~7''',
['Narrator: “It had been a long night for the king”, “If you had been in Babylon on the morning after…” and “It is worth noticing how much had changed in a single night” comment on the story. “A king who had hardly slept” draws on 6:18, outside this passage.','Sensory: “At the first light of dawn”, “a voice full of sorrow”.','Restraint: the verses about the accusers’ families and what the lions did (6:24) are left out at all levels. Only the order to put the accusers in the den is kept (Level A: “spoken against”).','Hedged: none. The king’s joy is stated in 6:23.'],
[('R','What did the king do at first light?','Hurried to the den',[('Sent his servants to the den','one-fact'),('Called the officials to the palace','not-in-text'),('Wrote a new law','true-but-irrelevant')],[1],['first light','dawn','early']),
('LI','What does the way the king called to Daniel tell us?','He was worried Daniel might not have lived',[('He was angry with Daniel','opposite'),('He was bored with waiting','not-in-text'),('He wanted to hear Daniel pray','not-in-text')],[2],['sad','sorrow']),
('LI','Why did the king write to all the peoples?','He wanted them to respect Daniel’s God',[('He wanted them to visit Babylon','not-in-text'),('He wanted them to bring gifts to Daniel','not-in-text'),('He wanted them to stop praying','opposite')],[6],['respect','living God','fear']),
('I&I','Priya says the king was a cruel ruler who did not care about Daniel. Sam says the king cared about Daniel. Whose view is better supported by this text?','Sam’s, because the king hurried to the den and was overjoyed',[('Priya’s, because the king gave an order about the accusers','true-but-irrelevant'),('Priya’s, because Daniel was in the den','true-but-irrelevant'),('Sam’s, because the king sealed the stone','not-in-text')],[1,2,4],['hurried','overjoyed','sad','joy']),
('I&I','Which statement is best supported by the whole text?','The king came to honour the God of Daniel',[('The king was still angry with Daniel at the end','opposite'),('Daniel left Babylon after the morning','not-in-text'),('The lions were taken away at dawn','not-in-text')],[3,6],['living God','respect','angel'])],
{'R':['TD1'],'LI':['CS5.1'],'CI':['CS5.3'],'I&I':['CS6.1','IC5.2']})

Q1=T('w02-quiz-saul','David Spares Saul','narrative',['1 Samuel 24:1-17'],
['Saul went after David with three thousand chosen men','Saul went into a cave where David and his men were hidden deep inside','David’s men said the Lord had given Saul into David’s hand','David crept up and cut off a corner of Saul’s robe','David’s heart troubled him, and he said he must not harm the Lord’s chosen king','David stopped his men from attacking Saul','David called to Saul from outside the cave and held up the piece of robe to show he meant no harm','Saul wept and said David was better than he was'],
'''King Saul took three thousand men to hunt for David. ~1
Saul went into a cave. ~2|He did not know that David and his men were hiding deep inside. ~2
"Today the Lord has given your enemy to you," whispered David’s men. ~3
David crept up quietly. ~4|He cut off a corner of Saul’s robe. ~4|Saul did not notice.
Then David felt bad. ~5|"I must not hurt the king," he said. ~5|"The Lord chose him." ~5
David told his men to stay back. ~6|He did not let them touch Saul. ~6
Saul left the cave. ~7|David came out and called, "My king!" ~7|He bowed low and held up the piece of robe. ~7|"I could have hurt you," he said. "But I did not." ~7
Saul wept. ~8|"You are a better man than I am," he said. ~8''',
'''Saul, the king of Israel, took three thousand of his best soldiers to hunt for David in the wilderness. ~1
On the way he came to a cave, and he went inside.|He did not know that David and his men were hiding at the very back. ~2
"This is the day the Lord told you about," whispered David’s men. "He has given your enemy into your hand." ~3
David crept up in the dim light and quietly cut off a corner of Saul’s robe. ~4|Saul never noticed.
But afterwards David’s heart troubled him. ~5|"The Lord forbid that I should harm the king," he said. ~5|"The Lord himself chose him." ~5
With those words David held back his men, and he would not let them attack Saul. ~6
When Saul had gone out of the cave, David followed him and called, "My lord the king!" ~7|He bowed low to the ground and held up the piece of robe. ~7|"Look," he said, "I cut off a corner of your robe, but I did not kill you. See that I mean no harm." ~7
Saul lifted up his voice and wept. ~8|"You are more righteous than I am," he said. ~8''',
'''It was no small thing for a king to go out hunting a single man, and yet Saul set out with three thousand of the finest soldiers in Israel to find David in the wilderness. ~1
Along the way he came to a cave and, thinking of nothing but a little privacy, went inside.|He had no idea that David and his men were sitting in the shadows at the very back. ~2
You can imagine what David’s men whispered to him.|"This is the day the Lord spoke of," they said. "He has given your enemy into your hand, so do to him as you please." ~3
David crept forward over the stones and, with great care, cut off a corner of Saul’s robe. ~4|The king never noticed.
It might have seemed a small triumph, but it troubled David at once.|"The Lord forbid," he said, "that I should do such a thing to my master, the Lord’s own chosen king." ~5|With those words he held back his men, and he would not allow them to rise up against Saul. ~6
When Saul had left the cave and gone on his way, David stepped out behind him and called, "My lord the king!" ~7|Saul looked round, and David bowed himself to the ground.|Then he held up the piece of robe. ~7|"See," he said, "the Lord gave you into my hand in the cave, and I cut off only this. I could have harmed you, but I did not. Know that there is no wrong in my hands." ~7
For a moment the king was silent.|Then he lifted up his voice and wept. ~8|"You are more righteous than I," he said, "for you have treated me well, when I have treated you badly." ~8''',
['Narrator: “It was no small thing for a king…” and “You can imagine what David’s men whispered” comment on the story.','Hedged: “thinking of nothing but a little privacy” (a plausible reason for entering a cave; 24:3 says “to cover his feet”).','Sensory: “dim light”, “over the stones”, “in the shadows”.','Restraint: Saul’s later words about the kingdom (24:20) and David’s oath (24:21-22) are left out.'],
[('R','How many men did Saul take with him to hunt for David?','Three thousand',[('Twenty thousand','not-in-text'),('Three hundred','word-match'),('Thirty','word-match')],[1],['three thousand','Three thousand']),
('LI','Why did David feel troubled after he cut the robe?','He felt he should not treat the king that way',[('He had cut his own hand','not-in-text'),('He was afraid Saul had seen him','opposite'),('His men were angry with him','not-in-text')],[4,5],['troubled','must not','forbid']),
('LI','Why did David hold up the piece of robe?','To show he could have harmed Saul but did not',[('To prove he was a good tailor','not-in-text'),('To ask Saul to buy it','not-in-text'),('To make his men laugh','not-in-text')],[7],['robe','held up']),
('LI','What does “crept” mean in this passage?','Moved slowly and quietly',[('Ran quickly and loudly','opposite'),('Jumped over a wall','not-in-text'),('Stood very still','opposite')],[4],['crept','quietly','with great care'],['V5.1']),
('CI','What does Saul’s weeping suggest about how he saw David at the end?','He knew David had treated him better than he deserved',[('He thought David was weak','opposite'),('He was sad that the cave was cold','not-in-text'),('He wanted to hunt David again','opposite')],[7,8],['wept','righteous','better'])],
{'R':['TD1'],'LI':['CS5.1'],'CI':['CS5.3'],'I&I':['CS6.1']})

Q2=T('w02-quiz-jacob','Jacob Wrestles at the River','narrative',['Genesis 32:22-32'],
['In the night Jacob took his family across the ford of the Jabbok','Jacob sent everything he had across and was left alone','A man wrestled with Jacob until daybreak','The man could not win and touched Jacob’s hip so that it was put out of joint','The man asked to be let go because day was breaking, but Jacob would not let go unless he was blessed','The man gave Jacob the new name Israel, because he had struggled with God and with people and won','Jacob called the place Peniel, saying he had seen God face to face and his life was spared','The sun rose as Jacob left, limping'],
'''One night Jacob got up. ~1|He took his wives and children across the river. ~1
He sent everything he had across too. ~2|Then Jacob was alone. ~2
A man came and wrestled with him. ~3|They wrestled all night until the sun came up. ~3
The man could not win. ~4|He touched Jacob’s hip, and it was put out of joint. ~4
"Let me go," said the man. "The day is breaking." ~5|"I will not let you go until you bless me," said Jacob. ~5
"What is your name?" asked the man. "Jacob," he said. ~6|"Now your name is Israel," said the man. ~6|"You have struggled with God and with people, and you have won." ~6
Jacob called the place Peniel. ~7|"I have seen God face to face," he said, "and I am still alive." ~7
The sun rose as he left. ~8|Jacob was limping. ~8''',
'''During the night Jacob rose and took his two wives and his eleven children across the ford of the river Jabbok. ~1|He sent over everything else that he owned, and he was left alone. ~2|Jacob’s family must have waited anxiously on the far side of the river.
Then a man came and wrestled with him in the dark, and they struggled until the break of day. ~3
When the man saw that he could not win, he touched Jacob’s hip, and the hip was put out of joint as they wrestled. ~4
"Let me go," said the man, "for day is breaking." ~5|But Jacob answered, "I will not let you go unless you bless me." ~5
"What is your name?" asked the man.|"Jacob," he said.
"Your name will no longer be Jacob," said the man. ~6|"It will be Israel, because you have struggled with God and with people, and you have won." ~6
So Jacob called the place Peniel, which means the face of God. ~7|"I have seen God face to face," he said, "and yet my life has been spared." ~7
The sun rose as he passed on, and Jacob went limping because of his hip. ~8''',
'''Some nights are longer than others, and Jacob’s was one of the longest.|He got up in the dark and led his two wives, his servants and his eleven children across the ford of the river Jabbok. ~1|Then he sent over everything else that he owned, so that he himself was left alone on the far side. ~2
He was not alone for long.|A man came out of the darkness and wrestled with him, and the two of them struggled on and on until the first grey light of day. ~3|Nobody saw that fight but the two of them, and the river rushing past in the dark.
When the man saw that he could not overcome Jacob, he reached out and touched the socket of his hip, and it was put out of joint as they wrestled. ~4
"Let me go," said the man, "for day is breaking." ~5|Yet Jacob, with his hip hurting and his strength nearly spent, held on.|"I will not let you go," he said, "unless you bless me." ~5
"What is your name?" asked the man.|"Jacob," he answered.
"Your name will no longer be Jacob," said the man. ~6|"You shall be called Israel, because you have struggled with God and with people and have won." ~6
Jacob then asked the man’s name, but the man only said, "Why do you ask my name?" and blessed him there.
So Jacob named the place Peniel, which means the face of God. ~7|"I have seen God face to face," he said, "and yet my life has been spared." ~7
The sun rose over him as he passed on, and he went on his way limping because of his hip. ~8|It was a night that Jacob would never forget.''',
['Narrator: “Some nights are longer than others” comments on the story.','Sensory: “in the dark”, “first grey light of day”, “hip hurting and his strength nearly spent” (the last is inferred from 32:25).','Hedged: none.','Not stated: who the man was. The text calls him “a man” and Jacob says he saw God (32:30). Questions use the text’s wording.'],
[('R','What did the man do to Jacob’s hip?','He touched it, and it was put out of joint',[('He bandaged it','not-in-text'),('He kicked it','not-in-text'),('He pulled Jacob across the river','true-but-irrelevant')],[4],['hip','touched']),
('LI','Why did Jacob refuse to let the man go?','He wanted the man to bless him',[('He wanted to know the way','not-in-text'),('He was afraid of the dark','not-in-text'),('He wanted to finish crossing the river','not-in-text')],[5],['bless','will not let']),
('LI','Why was Jacob given a new name?','Because he had struggled with God and with people and won',[('Because he had crossed the river','true-but-irrelevant'),('Because he had hurt his hip','true-but-irrelevant'),('Because the man did not like his old name','not-in-text')],[6],['Israel','struggled']),
('CI','What does Jacob’s naming of the place Peniel show about how he saw the night?','He believed he had met God',[('He thought it was only a dream','opposite'),('He wanted to forget the place','opposite'),('He was angry with the man','not-in-text')],[7],['face to face','Peniel']),
('I&I','Which statement about Jacob is best supported by the whole text?','He kept holding on even though he was hurt',[('He gave up when his hip hurt','opposite'),('He wanted to cross the river alone','not-in-text'),('He ran away at daybreak','opposite')],[3,4,5,8],['held on','will not let','limping'])],
{'R':['TD1'],'LI':['CS5.1'],'CI':['CS5.3'],'I&I':['CS6.1']})

Q3=T('w02-quiz-axe','The Floating Axe Head','narrative',['2 Kings 6:1-7'],
['The group of prophets said their place was too small and decided to build a bigger one by the Jordan','Elisha agreed and went with them','While one man was cutting down a tree, his iron axe head fell into the water','The man cried out that it had been borrowed','Elisha asked where it fell, and the man showed him the place','Elisha cut a stick, threw it in, and the iron floated','Elisha told the man to lift it out, and he reached out and took it'],
'''The prophets had a problem. ~1|Their place was too small. ~1|"Let us build a bigger house by the Jordan," they said. ~1
Elisha said yes. ~2|He went with them. ~2
At the river the men took their axes and began to cut down trees.|The sound of chopping rang along the bank.
One man was swinging his axe. ~3|The iron head flew off and fell into the water. ~3
"Oh no, sir!" he cried. ~4|"It was borrowed!" ~4
"Where did it fall?" asked Elisha. ~5|The man showed him the place. ~5
Elisha cut a stick. ~6|He threw it into the water. ~6|The iron floated! ~6
"Lift it out," said Elisha. ~7|The man reached out and picked it up. ~7''',
'''A group of prophets came to Elisha with a problem.|"The place where we live is too small for us," they said. ~1|"Let us go to the Jordan, cut down logs, and build a bigger house there." ~1
"Go," said Elisha, and when they asked him to come with them, he agreed. ~2|No doubt they were glad to have him with them.
At the river the men set to work felling trees.|Building a house is hard work, and every pair of hands was needed.|All along the bank the sound of chopping rang out.
But as one man swung his axe, the iron head flew off the handle and splashed into the water. ~3|The man must have stared at the ripples in dismay.
"Oh, sir!" he cried. ~4|"It was borrowed!" ~4|A borrowed tool is a heavy thing to lose, because it belongs to someone else.
"Where did it fall?" asked Elisha. ~5|The man showed him the place. ~5
Then Elisha cut off a stick and threw it into the water at that spot. ~6|And the iron floated! ~6|Iron does not float, and it was a sight no one there could have expected.
"Lift it out," said Elisha. ~7|So the man put out his hand and took it. ~7''',
'''Every house is too small sooner or later, and the group of prophets who gathered round Elisha had reached that day.|"Look," they said, "the place where we live with you is too small for us. Let us go to the Jordan, where every man can fetch a log, and let us build a bigger place to live in." ~1
"Go," said Elisha, and when one of them asked him to come too, he agreed. ~2|No doubt they were glad to have him with them.
So they went to the Jordan and set to work, felling trees along the bank.|It must have been a busy sight: men hauling logs, calling to one another, and the whole bank ringing with the sound of axes.|But as one man swung his axe, the iron head flew off the handle and plunged into the water. ~3|"Oh, sir!" he cried, in dismay. ~4|"It was borrowed!" ~4|A borrowed tool is a heavy thing to lose, for it belongs to someone else and must be paid for.
There was no hope of finding an axe head in a river.|Yet Elisha said calmly, "Where did it fall?" ~5|The man showed him the place. ~5|He may well have pointed with a shaking hand, and perhaps the other men stopped their work to watch.
Then Elisha cut off a stick and threw it in at that spot. ~6|And the iron floated! ~6|Iron does not float, and every man there knew it.
"Lift it out," said Elisha. ~7|The man put out his hand and took it. ~7|Nothing more is said about it, but you can be sure the axe was returned. And one small problem, on one ordinary day by the river, had been put right.''',
['Narrator: “Every house is too small sooner or later” and “you can be sure the axe was returned” comment on the story. The second is not in the text and is marked as the narrator’s remark.','Hedged: “There was no hope of finding an axe head in a river”, “It must have been a busy sight” and “perhaps the other men stopped their work to watch” are comments, not stated facts.','Sensory: “plunged into the water”, “along the bank”.','Not stated: that the man was upset beyond “Alas, master! It was borrowed!” (6:5). The questions ask about why.'],
[('R','What fell into the water?','The iron head of an axe',[('A log','word-match'),('A stick','word-match'),('A borrowed boat','not-in-text')],[3],['iron head','axe']),
('LI','Why did the man cry out that the axe was borrowed?','He would have to replace it for the owner',[('He wanted to give it back as a present','not-in-text'),('He had forgotten whose it was','opposite'),('He had borrowed it for too long','not-in-text')],[4],['borrowed']),
('LI','Why did the group of prophets want to build a new house?','Their old place was too small for them',[('They wanted to live further from Elisha','opposite'),('The old house had burned down','not-in-text'),('They needed to be near the Jordan for water','not-in-text')],[1],['too small','small']),
('LI','What does it tell us that the man put out his hand and took the axe head?','It was now floating within his reach',[('It had landed on the bank','opposite'),('Elisha had thrown it back','not-in-text'),('The river had dried up','not-in-text')],[6,7],['floated','put out','reached']),
('I&I','Which statement is best supported by the whole text?','Elisha helped with a problem that seemed small',[('Elisha was angry that the axe was borrowed','not-in-text'),('The prophets did not need a bigger house','opposite'),('The man found the axe head himself','opposite')],[4,5,6],['borrowed','floated','Where did it fall'])],
{'R':['TD1'],'LI':['CS5.1'],'CI':['CS5.3'],'I&I':['CS6.1']})

Q4=T('w02-quiz-naaman','Naaman and the River','narrative',['2 Kings 5:1-14'],
['Naaman was a commander of the army of Aram, a great man, but he had a skin disease','A young Israelite girl who served his wife said the prophet in Samaria could heal him','The king of Aram sent Naaman with a letter and gifts','Elisha sent a messenger to tell Naaman to wash seven times in the Jordan','Naaman was angry and went away, because he expected Elisha to come out and wave his hand over the place','His servants asked if he would have done a hard thing, so why not do an easy one','Naaman dipped seven times in the Jordan, and his skin became clean like a young boy’s'],
'''Naaman was a great soldier. ~1|He was the commander of the army of Aram. ~1|But he had a bad skin disease. ~1
A young girl from Israel worked for his wife. ~2|She had been taken far from her home. ~2|"There is a prophet in Samaria," she said. ~2|"He could heal my master." ~2
The king of Aram sent Naaman to Israel. ~3|He sent a letter and many gifts. ~3
Naaman came to Elisha’s door. ~4|Elisha did not come out. ~4|A servant said, "Wash seven times in the river Jordan." ~4
Naaman was angry and went away. ~5|"I thought Elisha would come out and wave his hand over me," he said. ~5
His servants spoke kindly. ~6|"If he had asked you to do something hard, you would have done it," they said. ~6|"This is easy! Just wash." ~6
So Naaman went down to the Jordan. ~7|He dipped himself seven times. ~7|His skin was clean, like a young boy’s. ~7''',
'''Naaman was a great man. ~1|He was the commander of the army of Aram, and the king thought highly of him. ~1|But Naaman had a skin disease. ~1
In his house worked a young girl from Israel, who had been taken captive in a raid. ~2|She served Naaman’s wife.|"If only my master would go to the prophet in Samaria," she said. ~2|"He would heal him." ~2
When the king of Aram heard this, he sent Naaman to Israel with a letter and a great many gifts. ~3
Naaman came with his horses and his chariots to the door of Elisha’s house. ~4|But Elisha did not come out.|Instead he sent a messenger, who said, "Go and wash seven times in the river Jordan, and you will be clean." ~4
Naaman was furious, and he turned and went away. ~5|"I thought he would surely come out," he said, "and stand and call on his God, and wave his hand over the place." ~5
But his servants came near and spoke to him.|"My father," they said, "if the prophet had asked you to do some great thing, would you not have done it? So how much more, when he says to you only, ‘Wash and be clean’?" ~6
So Naaman went down to the Jordan and dipped himself seven times, just as Elisha had said. ~7|His skin became clean, like the skin of a young boy. ~7''',
'''Naaman had everything that a man could want, except one thing.|He was the commander of the army of Aram, a great man and a favourite of his king, but he had a skin disease, and no one could cure it. ~1
In his household there was a young girl from Israel, who had been carried off in a raid and now served Naaman’s wife. ~2|"If only my master could meet the prophet in Samaria," she said. ~2|"He would heal him of his disease." ~2
When the king of Aram heard this, he sent Naaman off to Israel at once, with a letter and a great many gifts. ~3
Naaman arrived with his horses and chariots at the door of Elisha’s house, and waited.|Elisha did not come out.|Instead he sent a messenger with a short message: "Go and wash seven times in the river Jordan, and your flesh will be made new, and you will be clean." ~4
Naaman was furious, and he turned and went away in a rage. ~5|"I thought that he would surely come out to me," he said, "and stand and call on the name of his God, and wave his hand over the place." ~5
It might have ended there, but Naaman had sensible servants.|They came up to him and said, "My father, if the prophet had told you to do some great thing, would you not have done it? How much more, then, when he says only, ‘Wash and be clean’?" ~6
That was a question that deserved an answer, and Naaman gave it by going down to the Jordan.|He dipped himself seven times, just as the man of God had said. ~7|And his skin became new, like the skin of a young boy, and he was clean. ~7''',
['Narrator: “Naaman had everything that a man could want, except one thing” and “That was a question that deserved an answer” comment on the story.','Sensory: “with his horses and chariots”, “in a rage”.','Not stated: the girl’s feelings about being taken captive. The text only says she was a captive (5:2).','Background note: “skin disease” is used for the condition the older translations call leprosy; this word covers several conditions. [Please verify.]'],
[('R','Where did Elisha tell Naaman to wash?','In the river Jordan',[('In a spring near the king’s palace','not-in-text'),('In the river of Samaria','word-match'),('In a bowl at his door','not-in-text')],[4],['Jordan','wash']),
('LI','What was a “commander”?','A leader of an army',[('A servant in a house','not-in-text'),('A prophet of Israel','word-match'),('A maker of letters','not-in-text')],[1],['commander','army'],['V5.1']),
('LI','Why was Naaman angry at Elisha’s message?','He expected Elisha to come out and make a show of healing him',[('He did not want to be clean','opposite'),('He thought the Jordan was too far away','not-in-text'),('He had not brought any gifts','not-in-text')],[5],['angry','furious','expected','thought']),
('LI','What did the servants mean by their question about doing a hard thing?','Washing in the river was easy, so he should do it',[('Naaman should wait for a better prophet','opposite'),('Naaman should go home','opposite'),('Naaman should fight the prophet','not-in-text')],[6],['hard','great thing','easy','Wash']),
('CI','What changed Naaman’s mind about washing in the river?','His servants’ advice that the task was easy',[('The king’s letter','true-but-irrelevant'),('The young girl’s story','true-but-irrelevant'),('Elisha coming out to him','opposite')],[5,6,7],['servants','spoke','dipped'])],
{'R':['TD1'],'LI':['CS5.1'],'CI':['CS5.3'],'I&I':['CS6.1']})

# A question that was swapped after the quiz was in use gets a new id, so results saved earlier stay valid.
RENAME={'w02-quiz-saul-q04': 'w02-quiz-saul-q04v', 'w02-quiz-naaman-q02': 'w02-quiz-naaman-q02v'}
for _t in (Q1,Q2,Q3,Q4):
    for _q in _t['questions']: _q['id']=RENAME.get(_q['id'],_q['id'])

# --- write, validate, review page -----------------------------------------------------------
traps={'word-match','one-fact','opposite','true-but-irrelevant','wrong-tone','not-in-text','too-extreme'}
days={'d1':[G],'d2':[J],'d3':[D1],'d4':[D2],'d5':[R],'quiz':[Q1,Q2,Q3,Q4]}
errors=[];page=['<!doctype html><meta charset="utf-8"><title>Week 2 review</title><body style="font:18px/1.6 system-ui;max-width:44rem;margin:auto">']
for k,ts in days.items():
    json.dump(ts,open(f'../content/w02-{k}.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
    for t in ts:
        for l,(lo,hi) in {'A':(110,180),'B':(190,300),'C':(280,450)}.items():
            S=[s for p in t['levels'][l] for s in p]; n=sum(len(s['text'].split()) for s in S)
            print(t['id'],l,n)
            if not lo<=n<=hi: errors.append(f"{t['id']} {l}: {n} words")
            for f in t['anchorFacts']:
                if not any(f in s['facts'] for s in S): errors.append(f"{t['id']} {l}: missing {f}")
            page.append(f"<h2>{html.escape(t['title'])} ({l})</h2><p>"+' '.join(f"<sup>{s['id'][1:]}</sup>{html.escape(s['text'])}" for s in S)+'</p>')
        page.append('<ul>'+''.join(f'<li>{html.escape(x)}</li>' for x in t['ledger'])+'</ul><p>Checked against Scripture by: ________ on ______</p>')
        for q in t['questions']:
            o=q['options']
            if len(o)!=4 or sum(bool(x.get('correct')) for x in o)!=1 or any(not x.get('correct') and x.get('trap') not in traps for x in o): errors.append(q['id']+': bad options')
            lens=sorted(len(x['text']) for x in o)
            if max(len(x['text']) for x in o if x.get('correct'))>=lens[-1] and lens[-1]-lens[-2]>25: errors.append(q['id']+': correct option much longer')
            for l in 'ABC':
                ids={s['id'] for p in t['levels'][l] for s in p}; sp=q['evidence'].get(l,{}).get('spans')
                if not sp or any(x['sentence'] not in ids for x in sp): errors.append(f"{q['id']} {l}: no evidence")
open('../review-week2.html','w',encoding='utf8').write(''.join(page))
qq=[q for t in (Q1,Q2,Q3,Q4) for q in t['questions']]
from collections import Counter; print('quiz mix',Counter(q['type'] for q in qq),len(qq))
print('\n'.join(errors) or 'Validator passed')
raise SystemExit(bool(errors))
