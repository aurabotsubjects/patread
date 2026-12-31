# Week 8 content: author's purpose, opinion and persuasion. Run from the tools folder: python3 week8.py
import json,random,html
exec(open('week6.py',encoding='utf8').read().split("\nV=")[0].replace("'week':6","'week':8"))
V=['V5.1','CS5.1']
VH=['V6.1','V5.1']
THEME=['CS6.3','IC6.3']
VIEW=['CA5.1','CS6.3']
WHY=['TF5.3','TF6.2']
FIT=['TF6.1','CA5.1']
PERS=['TF6.4','TF6.2','TF5.3']

# --- Monday -----------------------------------------------------------------
L1=T('w08-nehemiah-01','Opinion: Nehemiah Was Right to Build with Trowel and Sword','opinion',['Nehemiah 4:7-23'],
['Enemies were very angry that the wall was being repaired and planned to fight','Nehemiah and the people prayed and set a watch day and night','The workers grew tired and there was much rubble','Nehemiah set guards at the low and open places, in family groups with weapons','Half worked while half held weapons, and builders wore swords','A trumpeter stayed by Nehemiah, and the people were to rally to the sound','Nehemiah told the people not to be afraid and said God would fight for them','The work on the wall went on'],
'''This is an opinion. It is what one writer thinks.
I think Nehemiah was right.
Nehemiah was leading the people as they built the wall of Jerusalem. |Their enemies were very angry and planned to fight them. ~1
Some people might say, "Stop building and just fight!" |But then the wall would never be finished.
Others might say, "Just build and do not worry." |That would not be safe.
Nehemiah did two things. |First, the people prayed and set guards. ~2|He put families with swords and spears at the low places. ~4
Then half of the men worked and half held weapons. ~5|Each builder wore a sword. ~5
A man with a trumpet stayed beside Nehemiah. ~6|If it blew, everyone would run to help. ~6
The people were tired, and there was a lot of rubble. ~3|But Nehemiah told them, "Do not be afraid. Remember the Lord." ~7
The work went on. ~8|That is why I believe his plan was a wise one.''',
'''This is an opinion piece. It tells you what one writer thinks, and you are free to disagree.
In my view, Nehemiah made exactly the right choice on the wall of Jerusalem.
His enemies were furious that the gaps were being filled, and they plotted to come and fight. ~1|Meanwhile the builders were worn out, and there was still a great deal of rubble. ~3
Some would say he should have put down the tools and marched out to battle. |I disagree, because a wall that is never finished protects nobody.
Others might say he should have trusted God and simply carried on building. |Yet Nehemiah did trust God: the people prayed, and they also set a watch day and night. ~2
Surely that is the sensible way. |He placed families with swords, spears and bows at the lowest and most open places. ~4|After that, half of his servants worked while the other half held the weapons, and every builder wore a sword at his side. ~5
Best of all, he kept a trumpeter beside him, so that a scattered people could rush together wherever danger came. ~6
Who could ask for more from a leader? |He also gave them courage, telling them that God would fight for them. ~7|And the work went on. ~8''',
'''What follows is an opinion, not Scripture: one writer's judgement about a hard decision, which you are welcome to challenge.
I am convinced that when Nehemiah chose both the trowel and the sword, he chose rightly. |I shall give my reasons, and then you must judge whether they are strong enough.
Consider what he faced. His enemies, enraged that the broken places in the wall of Jerusalem were being filled, conspired to attack and throw the city into confusion. ~1|His own people, carrying heavy loads through heaps of rubble, felt their strength fading. ~3
It is tempting to say that a bold leader would have abandoned the building and met the enemy head on. |I cannot agree, for every day spent away from the wall was a day on which the city stood open.
Equally, someone might argue that a man who prayed had no need of spears. |Nehemiah evidently thought otherwise, because in the same breath, so to speak, the people prayed to their God and set a watch against their enemies day and night. ~2
Faith and good sense, it seems to me, are not rivals. |He stationed families with their swords, spears and bows wherever the defences were weakest, ~4|and from then on half of his servants laboured while half stood armed, and each builder worked with a sword at his side. ~5
Most cleverly of all, he kept a trumpeter close beside him, so that workers spread far apart along the wall could gather in a moment at the point of danger. ~6
A lesser leader might have left them to their fears. |Nehemiah told them not to be afraid, and assured them that God would fight for them. ~7|The result speaks for itself: the work continued. ~8''',
['Opinion piece written for this lesson. Every judgement (“right”, “wise”, “sensible”, “most cleverly”) is the writer’s own, not Scripture, and the title and first line say so.','The other views (“Stop building and just fight”, “Just build”) are imagined to be answered. No one in the text proposes them.','Events: Nehemiah 4:7-23. Speech in A and B follows the World English Bible closely or in plain words.','Added: “a wall that is never finished protects nobody” and “the city stood open” are the writer’s reasoning.','Nehemiah 4:15 says God brought the enemies’ plan to nothing; this piece does not discuss that verse.'],
[('LI','What is the writer’s opinion about Nehemiah?','His plan of working and guarding was right',[('He should have stopped building to go and fight','opposite'),('He should have built without setting any guards','opposite'),('He was wrong to let a trumpeter stand by him','opposite')],[1,4,5,8],['guards','weapons','trowel','sword','work','plan'],['CA5.1','CS5.1']),
('I&I','Which of these is an opinion, not a fact from the story?','Nehemiah chose the best way to lead',[('Half of the servants held weapons','true-but-irrelevant'),('A trumpeter stayed near Nehemiah','true-but-irrelevant'),('The enemies were angry about the wall','true-but-irrelevant')],[1,5,6],['enemies','weapons','trumpeter','trumpet'],VIEW),
('CI','Why does the writer think stopping to fight would be a mistake?','The wall would be left unfinished',[('The enemies had gone back home','not-in-text'),('The people did not own any swords','opposite'),('The trumpet would not be heard','word-match')],[4,5,8],['work','builder'],['CS5.3']),
('I&I','How does the writer present Nehemiah?','As a careful leader who plans well',[('As a fearful man who hides from danger','opposite'),('As a proud man who likes to give orders','wrong-tone'),('As a builder who forgets about his enemies','opposite')],[4,6,7],['placed','put','kept','trumpet','courage','afraid'],['CA5.1','IC6.3']),
('C&E','Why does the writer mention what “some” or “someone” might say?','To answer another view and make their own stronger',[('To show that they cannot make up their own mind','not-in-text'),('To tell the reader what Nehemiah really said aloud','word-match'),('To prove that the enemies were right all along','opposite')],[2,4,5],['prayed','guards','swords'],PERS)])

# --- Tuesday ----------------------------------------------------------------
L2=T('w08-speech-01','Nehemiah’s Speech on the Wall','persuasive',['Nehemiah 4:13-20'],
['Nehemiah set guards in family groups with their weapons at the low, open places','Nehemiah looked, rose up and spoke to the nobles, the rulers and the people','He said, “Don’t be afraid of them!”','He said, “Remember the Lord, who is great and awesome”','He said to fight for their brothers, sons, daughters, wives and houses','He said the work was great and they were far apart on the wall','He said to rally to him at the sound of the trumpet','He said, “Our God will fight for us”'],
'''The enemies of the Jews were planning to attack. |Nehemiah put families with swords, spears and bows behind the low parts of the wall. ~1
Then he looked, stood up and spoke to all the people. ~2
"Do not be afraid of them!" he said. ~3|"Remember the Lord, who is great and awesome. ~4|Fight for your brothers, your sons and daughters, your wives and your homes." ~5
Later he said, "The work is big, and we are far apart. ~6|When you hear the trumpet, rally to us there. ~7|Our God will fight for us." ~8
How did his words help?
First, he named their fear and told them to stop it. |Next, he told them to remember someone greater than their enemies. |Then he named the people they loved. |That gave them a reason to be brave.
He also used the words "we" and "us". |He was not sending them alone. |He was in it with them.''',
'''Trouble was coming, and the people on the wall knew it. |So Nehemiah placed them in family groups, with swords, spears and bows, in the low and open places behind the wall. ~1
Then he looked things over, rose up and spoke to the nobles, the rulers and the people. ~2
"Don't be afraid of them!" he cried. ~3|"Remember the Lord, who is great and awesome, ~4|and fight for your brothers, your sons, your daughters, your wives and your houses!" ~5
Afterwards he added, "The work is great and large, and we are separated on the wall. ~6|Wherever you hear the sound of the trumpet, rally there to us. ~7|Our God will fight for us." ~8
Now notice how the speech works. This part is our comment, not Scripture.
It opens with a command that is short and strong. |Next it turns their eyes away from the enemy and towards the Lord. |Then comes a list: brothers, sons, daughters, wives, houses. |Each word puts another face or place in the listener's mind, until running away seems unthinkable.
Finally, listen for "we" and "us". |Nehemiah does not speak like a man watching from far off. |He speaks like one who shares the danger.''',
'''There are moments when a wall is not enough, and what people need most is a reason to stand behind it. |With enemies plotting an attack, Nehemiah set the people in family groups, armed with swords, spears and bows, in the lowest and most exposed places. ~1
Having looked things over, he rose and addressed the nobles, the rulers and the rest of the people. ~2 |We are not told that he spoke for long, and the words that are recorded are few.
"Don't be afraid of them!" he said. ~3|"Remember the Lord, who is great and awesome, ~4|and fight for your brothers, your sons, your daughters, your wives, and your houses." ~5
He also warned them, "The work is great and large, and we are separated on the wall, far from one another. ~6|Wherever you hear the sound of the trumpet, rally there to us. ~7|Our God will fight for us." ~8
So much for what Nehemiah said. What follows is commentary on how he said it, and it is not part of Scripture.
His first words go straight to the fear, as if he had read it in their faces. |He does not pretend that there is no enemy; instead he sets beside the enemy someone far greater, so that the danger shrinks by comparison.
Notice, too, the steady march of the list, from brothers to houses. |A general word such as "everything" would have passed by their ears, but each named person tugs at the heart.
Most telling of all are the little words "we", "us" and "our". |A leader could easily have said "you" and stayed out of it. |They turn a crowd of frightened families, strung out along the stones, into one company, with their leader inside it and not above it.''',
['Quoted speech: Nehemiah 4:14 and 4:19-20 in the World English Bible (public domain). No new words are put in Nehemiah’s mouth.','Commentary on the speech is marked as the writer’s own and is not Scripture.','Narrator or added: “Trouble was coming…”, “as if he had read it in their faces”, “frightened families”.','Order: the guards are in 4:13 and the first words in 4:14. The trumpet words (4:19-20) come later, after the work had restarted.'],
[('C&E','Why does Nehemiah list brothers, sons, daughters, wives and houses?','To remind people of all they have to protect',[('To count how many people were on the wall','not-in-text'),('To show which families must go home first','opposite'),('To tell the builders who owned each house','word-match')],[5],['brothers','daughters','wives','houses','homes'],PERS),
('C&E','What is the effect of the words “we” and “us”?','The people feel their leader is with them',[('The people feel that only the rulers matter','opposite'),('The people think Nehemiah will do all the work','not-in-text'),('The people believe the enemy is on their side','not-in-text')],[6,7,8],['we','us','Our'],PERS),
('C&E','Why does Nehemiah tell them to remember the Lord?','To show there is someone greater than the enemy',[('To stop them from building until they have prayed','not-in-text'),('To make them forget that they have any enemies','too-extreme'),('To explain why the wall had been broken before','not-in-text')],[3,4],['great','awesome'],PERS),
('LI','What does the word “rally” mean in “rally there to us”?','Come together',[('Run away','opposite'),('Lie down','not-in-text'),('Blow hard','word-match')],[6,7],['trumpet','separated','far apart','come'],V),
('C&E','What was the main purpose of Nehemiah’s words to the people?','To give them courage to stand and defend',[('To entertain them while they rested from work','wrong-tone'),('To inform the enemy of how long the wall was','not-in-text'),('To teach them how to shape and lay the stones','not-in-text')],[3,5,8],['afraid','fight'],FIT)])

# --- Wednesday --------------------------------------------------------------
L3=T('w08-purpose-01','Four Texts, Four Purposes: Jehoshaphat','explanation',['2 Chronicles 20:1-21'],
['A great army from Moab, Ammon and their allies came against Jehoshaphat','Jehoshaphat was alarmed, sought the Lord and proclaimed a fast','People came from all the cities of Judah to seek help','Jahaziel said to go down the next day towards the end of the valley','He said not to be afraid: stand still and see the Lord save them','Messengers brought the news to the king','Jehoshaphat prayed, “We don’t know what to do, but our eyes are on you”','Singers were appointed to go out before the army'],
'''Armies from Moab and Ammon came to fight King Jehoshaphat. ~1|He was alarmed, so he asked the Lord for help and told the people to fast. ~2|People came from every city in Judah. ~3
How to get ready: |1. Go down to meet them tomorrow. ~4|2. Do not be afraid. ~5|3. Take your places and stand still. ~5|4. Watch the Lord save you. ~5
I think Jehoshaphat was wise. |Do you run at trouble without asking for help? |He did not! |He prayed, "We don’t know what to do, but our eyes are on you." ~7|We should all be so honest.
"King! King!" |Men rushed in, puffing. ~6|"A huge army is coming!" ~1,6|The king’s heart thumped. |And what did he send out first? |Not spears, but singers! ~8''',
'''Moab, Ammon and others joined together and came to make war on Jehoshaphat, king of Judah. ~1|The king was alarmed. He set himself to seek the Lord and proclaimed a fast throughout Judah. ~2|People gathered from all the cities of Judah to ask for help. ~3
Orders for tomorrow: |First, go down against them; you will find them at the end of the valley. ~4|Second, do not be afraid or dismayed. ~5|Third, take up your positions and stand still. ~5|Last, see how the Lord saves you. ~5
In my opinion, every leader should copy Jehoshaphat. |Which is braver: to pretend you have a plan, or to admit you have none? |This king stood before his people and said, "We don’t know what to do, but our eyes are on you." ~7|Surely that took real courage, and it is a kind of courage any of us can practise.
The messengers burst in with dust on their sandals. ~6|They could hardly get the words out. |"A great multitude!" they gasped. "Coming against you!" ~1,6|You would expect the king to shout for his sharpest spears. |Instead, when the great day came, who marched out in front? |Singers! ~8''',
'''The people of Moab and Ammon, with others alongside them, came to wage war against Jehoshaphat, king of Judah. ~1|Alarmed by the report, he set himself to seek the Lord and proclaimed a fast throughout his kingdom, ~2|and the people of every city in Judah assembled to seek help. ~3
Instructions for the coming day: |One, go down against the enemy, who will be found at the end of the valley, before the wilderness. ~4|Two, do not give way to fear or dismay. ~5|Three, take your positions and stand still. ~5|Four, watch for the deliverance that the Lord will bring. ~5
It seems to me that Jehoshaphat shows us something that many powerful people forget. |Is it not tempting, when everyone is watching, to act as though you know exactly what to do? |This king did the opposite. |He stood where all could see him, with the whole nation waiting for a clever answer that he did not have. |Before the whole assembly he confessed, "We don’t know what to do, but our eyes are on you." ~7|Any leader who can say that deserves our respect. |We would do well to learn from him the next time a problem is too big for us.
Picture the throne room as the messengers stumble through the doors, grey with dust and short of breath. ~6|The doors bang, the courtiers turn, and every voice in the room falls silent. |"A vast multitude," they pant, "and it is coming for you!" ~1,6|Now, if you were king, what would you place at the head of your army: your tallest warriors, or your swiftest archers? |Jehoshaphat, when the morning came, put the singers there. ~8|Can you hear them, their song going out ahead of all those marching feet?''',
['Four short texts written for this lesson, each with one main purpose: inform, instruct, persuade, entertain.','Text 2 is a set of instructions drawn from Jahaziel’s words (20:15-17). The numbering is ours.','Text 3 is the writer’s opinion, not Scripture.','Text 4 adds lively detail that is not in the text: puffing, dust, gasping, a throne room, the king’s heart thumping, and the question about spears or archers. 20:2 only says that some came and told him.','Quotation: 20:12 in the World English Bible (public domain).'],
[('C&E','What is the main purpose of Text 1?','To inform the reader of what happened',[('To persuade the reader to join an army','not-in-text'),('To make the reader laugh at the king','wrong-tone'),('To instruct the reader in how to fast','word-match')],[1,2,3],['alarmed','fast','war','fight'],FIT),
('C&E','How can you tell that Text 2 is meant to instruct?','It gives orders as steps to follow in turn',[('It tells a joke about the people of Judah','not-in-text'),('It asks the reader what they think of a king','not-in-text'),('It describes how dusty the messengers were','one-fact')],[4,5],['First','Second','Third','One','Two','Three','Four'],FIT),
('C&E','How can you tell that Text 3 is trying to persuade?','It gives a view about what is wise and right',[('The writer counts the cities that sent people','not-in-text'),('The writer describes messengers coming through a door','one-fact'),('The writer lists four orders in number order','one-fact')],[7],['should','opinion','seems to me','Surely','deserves'],PERS),
('C&E','Why does Text 4 use exclamations and spoken words?','To make the scene lively and enjoyable to read',[('To give exact facts about the size of the army','opposite'),('To show the reader the steps to take in battle','one-fact'),('To argue that kings should never trust messengers','not-in-text')],[1,6,8],['Singers','singers','King'],WHY),
('I&I','What do all four texts have in common?','Each tells of Jehoshaphat facing a great army or its threat',[('Each gives the writer’s opinion about what the king did','one-fact'),('Each gives steps that the reader is meant to carry out','one-fact'),('Each tells how the singers felt as they marched out','not-in-text')],[1,2,5,7,8],['army','multitude','war','fight'],['CS6.3','CA6.1'])],
headings=['Text 1','Text 2','Text 3','Text 4'])

# --- Thursday ---------------------------------------------------------------
L4=T('w08-singers-01','Singers Before the Army','narrative',['2 Chronicles 20:1-22'],
['News came that a great multitude was coming against Jehoshaphat','The king was alarmed, sought the Lord and proclaimed a fast','All Judah, with their little ones, stood before the Lord','Jehoshaphat prayed that they had no might and did not know what to do, but their eyes were on God','Jahaziel said not to be afraid, for the battle was not theirs but God’s','The king and the people bowed down and worshipped, and the Levites praised loudly','Early next morning the king told them to believe in the Lord','He appointed singers to go before the army, giving thanks','When they began to sing, the Lord set ambushes and the enemies were struck'],
'''Some people came to King Jehoshaphat with bad news. |"A huge army is coming against you!" ~1
The king was alarmed. |He asked the Lord for help. |He proclaimed a fast, and the news went to all Judah. ~2
The people stood together before the Lord, even the little children. ~3
The king prayed, "We are not strong enough. ~4|We do not know what to do, but our eyes are on you." ~4
Then a man named Jahaziel spoke. |"Do not be afraid," he said. "The battle is not yours, but God’s." ~5
The king bowed with his face to the ground. ~6|Some of the Levites stood and praised God very loudly. ~6
Early next morning, they set out. |"Believe in the Lord your God," said the king. ~7
Then he chose singers to go in front of the army! ~8|They sang, "Give thanks to the Lord, for his love lasts for ever." ~8
When they began to sing, the Lord set a trap for the enemy armies, and they were beaten. ~9''',
'''The news could hardly have been worse. |"A great multitude is coming against you," the king was told. ~1
Jehoshaphat was alarmed. |But the first thing he did was to seek the Lord, and he proclaimed a fast throughout all Judah. ~2
Soon the people were standing before the Lord, with their little ones, their wives and their children. ~3
Before them all the king prayed, "We have no might against this great company. ~4|We don’t know what to do, but our eyes are on you." ~4
Silence? Not for long. |The Spirit of the Lord came upon a Levite named Jahaziel. "Don’t be afraid," he said, "for the battle is not yours, but God’s." ~5
Jehoshaphat bowed his head to the ground, and the people fell down before the Lord. ~6|Then Levites stood up to praise him with an exceedingly loud voice. ~6
Early the next morning, as they went out, the king called, "Believe in the Lord your God!" ~7
And then he did something no one would expect. |He appointed singers to march ahead of the army, saying, "Give thanks to the Lord, for his loving kindness endures for ever." ~8
Just as they began to sing, the Lord set ambushes against the enemy, and the invading armies were struck down. ~9''',
'''Kings who receive terrible news are usually expected to reach for their weapons. |Jehoshaphat, when messengers told him that a great multitude was advancing against him, did nothing of the kind. ~1
He was alarmed, certainly; the story does not hide it. |Being a king did not stop him from feeling afraid. |Yet his fear drove him to seek the Lord, and he proclaimed a fast throughout Judah. ~2
From city after city the people came, until all Judah stood before the Lord, fathers and mothers with their little ones beside them. ~3
There, in front of everyone who was depending on him, the king made an astonishing admission: "We have no might against this great company that comes against us. ~4|We don’t know what to do, but our eyes are on you." ~4
The answer came through Jahaziel, a Levite, upon whom the Spirit of the Lord fell in the middle of the assembly: "Don’t be afraid, for the battle is not yours, but God’s." ~5
Down went the king with his face to the ground, and down went the people in worship, ~6|while Levites rose to praise the Lord at the tops of their voices. ~6
At dawn they marched into the wilderness, and Jehoshaphat urged them, "Believe in the Lord your God." ~7
Then came the strangest order of all. |At the head of the army, where one might look for the sharpest spears, he placed singers, whose song was simply thanks: "for his loving kindness endures for ever." ~8|Think what it must have been like to walk in that front row, with a song for a shield.
Not a blow had been struck by Judah when the singing began, and at that very time the Lord set ambushes against the invaders, so that they were overthrown. ~9''',
['Narrative: 2 Chronicles 20:1-22. Speech follows the World English Bible closely or in plain words. Much of the king’s prayer (20:6-11) and Jahaziel’s directions (20:16-17) are left out.','Narrator: “The news could hardly have been worse”, “Silence? Not for long”, “something no one would expect”, “Kings … are usually expected to…” and “strangest order” are comments.','Added pictures: “From city after city”, “where one might look for the sharpest spears”.','Restraint: the fate of the armies (20:23-24) is not described.','“Not a blow had been struck by Judah” rests on 20:17 and 20:22.'],
[('C&E','Why does the writer include the little ones standing before the Lord?','To show how much was at stake for everyone',[('To explain why the singers were so very young','not-in-text'),('To show that the children would lead the army','not-in-text'),('To tell us that the fast was only for adults','not-in-text')],[3],['little','children'],WHY),
('C&E','Why does the writer quote the words “We don’t know what to do”?','To show the king was honest about needing help',[('To show the king had lost interest in his people','opposite'),('To show the king already had a clever secret plan','opposite'),('To show the king could not hear what was said','word-match')],[4],['know','might'],WHY),
('LI','What does it mean to “proclaim” a fast?','To announce it publicly',[('To eat it up quickly','word-match'),('To keep it a secret','opposite'),('To put it off a while','opposite')],[2],['told all','all Judah','throughout'],V),
('C&E','Why might the writer save the singers until near the end?','To surprise the reader at a key moment',[('To show that singing was not important','opposite'),('To tell us the singers arrived very late','word-match'),('To give the facts in order of their size','not-in-text')],[8],['singers'],['TF5.3','TF6.1']),
('I&I','Which idea does this story most strongly support?','Trust and praise can come before the rescue',[('A large army is the safest thing a king can have','opposite'),('Leaders should hide their fears from everyone','opposite'),('Singing is the best way to pass a long journey','one-fact')],[4,8,9],['eyes','thanks','sing'],THEME)])

# --- Friday -----------------------------------------------------------------
L5=T('w08-wall-01','The Wall Is Finished','recount',['Nehemiah 4:15-23','Nehemiah 6:15-16'],
['When the enemies’ plan came to nothing, everyone returned to work on the wall','Half of Nehemiah’s servants worked and half held weapons','Builders and load carriers worked with a weapon close by, and each builder wore a sword','The trumpeter stayed by Nehemiah and the people were to rally to the sound','They worked from dawn until the stars appeared','People stayed in Jerusalem at night to guard, and did not take off their clothes','The wall was finished in fifty-two days','The surrounding nations were afraid and saw that the work was done by God'],
'''The enemies found out that the Jews knew their plan. |God stopped the plan, and everyone went back to work on the wall. ~1
From then on, half of Nehemiah’s servants worked. |The other half held spears, shields and bows. ~2
The builders wore swords at their sides. ~3|People who carried loads kept a weapon in one hand. ~3
A man with a trumpet stayed by Nehemiah. ~4|If he blew it, the people would run there. ~4
They worked from early morning until the stars came out. ~5
At night, people stayed inside Jerusalem to keep guard. ~6|Nehemiah and his men did not even take off their clothes. ~6
At last the wall was finished! |It took only fifty-two days. ~7
When their enemies heard, they were afraid. ~8|They could see that God had helped do this work. ~8''',
'''The enemies had hoped to take the builders by surprise, but their secret was out. |God brought their plan to nothing, and every worker returned to the wall. ~1
Life there did not go back to normal. |From that day half of Nehemiah's servants did the building, while the other half held spears, shields, bows and coats of mail. ~2
Every builder worked with his sword at his side, ~3|and those who carried loads did the work with one hand and held a weapon in the other. ~3
The man who blew the trumpet stayed beside Nehemiah, ready to call everyone to any spot where trouble came. ~4
The days were long. |They laboured from the first light of morning until the stars appeared. ~5
Even the nights brought little rest. |Workers lodged inside Jerusalem to stand guard, and Nehemiah and his men did not take off their clothes. ~6
Then came the great day. |On the twenty-fifth of the month of Elul, the wall was finished, after just fifty-two days. ~7
When the surrounding nations heard, they were afraid and lost their confidence, for they saw that this work had been done with the help of God. ~8''',
'''A plan that depends on surprise is not much of a plan once everybody knows it. |When Israel's enemies learned that their scheme had been discovered, and God had brought it to nothing, the builders all went back to the wall, each to his own task. ~1|Imagine the relief of picking up a familiar stone again after days of rumour.
Still, nobody behaved as though the danger had passed. |Half of Nehemiah's servants carried on the work, while half stood equipped with spears, shields, bows and coats of mail. ~2
The builders wore their swords even as they laid the stones, ~3|and the carriers, stooped under their burdens, managed the load with one hand and gripped a weapon with the other. ~3|It cannot have been comfortable work, and it was certainly not quick to do with one hand occupied.
Beside Nehemiah stood the trumpeter, for a single blast could gather a scattered workforce to whatever place was threatened. ~4
From the rising of the morning until the stars came out they toiled. ~5|Few of them, one imagines, needed to be told when to sleep.
Nor did darkness release them. |The people stayed within the city to keep watch by night and labour by day, and neither Nehemiah nor those with him so much as took off their clothes. ~6
And then, almost suddenly it must have seemed, it was done: on the twenty-fifth day of Elul, fifty-two days after the work began, the wall stood finished. ~7
The news travelled. |The nations round about, who had expected to watch a failure, grew afraid and were humbled, for they understood that this work had been accomplished with the help of their God. ~8 |A wall of stone was all they could see, yet it told them far more than that.''',
['Recount: Nehemiah 4:15-23, then 6:15-16. Chapters 5 and 6:1-14 come between and are not told here.','Narrator: the opening remark (C), “Life there did not go back to normal”, “The days were long”, “Then came the great day” and “The news travelled” are comments.','Added or hedged: “stooped under their burdens”, “almost suddenly it must have seemed”, “who had expected to watch a failure” (compare 4:2-3).','Translation note: 4:17 and 4:23 are read in different ways. “Fifty-two days after the work began” follows 6:15.'],
[('R','How long did it take to finish the wall?','Fifty-two days',[('Twenty-five days','word-match'),('Forty-two days','not-in-text'),('Fifty-two weeks','word-match')],[7],['fifty-two']),
('LI','Why did the trumpeter stay close to Nehemiah?','So that workers could be called to danger quickly',[('So that he could play music while they rested','not-in-text'),('So that the enemy would think it was a feast','not-in-text'),('So that Nehemiah could learn to blow the horn','not-in-text')],[4],['trumpet','trumpeter','run','gather','call']),
('I&I','What is the main idea of this recount?','Hard, watchful work got the wall built',[('A trumpet is a useful thing on a wall','one-fact'),('The nations nearby wanted to help build','opposite'),('Builders should never change their clothes','not-in-text')],[2,3,5,7],['work','finished','toiled'],['CS6.2','IC6.3']),
('C&E','Why does the writer tell us they did not take off their clothes?','To show how ready for danger they stayed',[('To show they had no other clothes to wear','not-in-text'),('To show the nights in Jerusalem were cold','not-in-text'),('To show they had stopped caring about work','opposite')],[6],['clothes','guard','watch'],WHY),
('C&E','Why is the ending about the nations a good way to finish?','It shows what the finished wall meant to others',[('It tells us how each stone was put into place','opposite'),('It begins a new story about a different city','not-in-text'),('It explains why the trumpet was made of horn','not-in-text')],[8],['afraid'],['TF6.1','TF5.1'])])

# --- Quiz 8 -----------------------------------------------------------------
Q1=T('w08-quiz-jonah','Opinion: Jonah Should Not Have Run','opinion',['Jonah 1:1-3'],
['The Lord’s word came to Jonah son of Amittai','God told him to go to Nineveh, a great city, and preach against it','The reason was that its wickedness had come up before God','Jonah got up to run away to Tarshish, away from the presence of the Lord','He went down to Joppa and found a ship going to Tarshish','He paid the fare and went down into the ship'],
'''This is what I think. You may think something else.
God spoke to a man called Jonah. ~1|He told him to go to the great city of Nineveh and preach against it. ~2|The people there were doing very wicked things. ~3
But Jonah got up and ran the other way. |He wanted to get to Tarshish, away from the Lord. ~4|He went down to Joppa and found a ship. ~5|He paid his fare and got on board. ~6
I think Jonah was wrong to run.
Maybe the job looked scary. |I would have been scared too! |But being scared is not a good reason to run away from what is right.
Also, the people of Nineveh needed to hear the message. ~3|If no one told them, how could they change?
And can anyone really get away from God? |I do not think so. |Jonah paid money for a trip that could not take him where he wanted to go.
It is better to say, "I am afraid, please help me," than to sail off.''',
'''This is an opinion piece, so weigh the reasons and decide for yourself.
The word of the Lord came to Jonah, son of Amittai. ~1|"Arise," he was told, "go to Nineveh, that great city, and preach against it," ~2|for its wickedness had come up before God. ~3
Jonah did arise. |Unfortunately, he set off to flee to Tarshish, away from the presence of the Lord. ~4|He went down to Joppa, found a ship bound for that place, ~5|paid the fare and climbed down into it. ~6
In my opinion, this was a serious mistake.
You might reply that Nineveh sounded dangerous, and that any sensible person would keep away. |I understand the worry. |However, a message is most needed exactly where things are going badly. ~3|How else would those people ever hear it?
You might also say that Jonah had a right to choose for himself. |He did choose. |But a choice can be free and still be foolish.
Think about the money. Jonah paid a fare to escape from someone who cannot be escaped, or so I believe. |What a waste!
Surely it would have been wiser to stay and say, "I don't want to go. Will you help me?" |Honesty is braver than hiding.''',
'''What follows is one writer's opinion, not part of the Bible, and reasonable readers may weigh it differently.
It began with a call. The word of the Lord came to Jonah, son of Amittai, ~1|bidding him arise, go to the great city of Nineveh and preach against it, ~2|because its wickedness had come up before God. ~3 |There is the whole of the task, and nobody could call it a pleasant one.
Jonah rose at once, which sounds promising until we learn which way he was heading: he meant to flee to Tarshish, out of the presence of the Lord. ~4|Down he went to Joppa, where he found a ship going that way, ~5|and down again into the vessel, having paid his fare. ~6
I maintain that he was badly mistaken, though not for the reason people usually give.
It is easy to call him a coward and leave it there. |Yet which of us would stroll cheerfully into a mighty city to tell it that it was wicked? |Fear is no crime. |Many brave deeds, I suspect, have been done by people whose knees were shaking.
His error, to my mind, was that he carried his fear away instead of bringing it into the open. |A person may argue, plead or confess that he is terrified, and still remain within reach of help. |He may even be refused what he asks, and yet he has stayed to hear the answer. |One who buys a ticket in the opposite direction has made up his mind without a word.
Meanwhile a whole city was left unwarned. ~3|Is that not the heaviest point against him? |His choice did not touch Jonah alone; it touched everyone who was waiting, without knowing it, for someone to come. |You may see it otherwise, and if so, I should like to hear your reasons.''',
['Opinion piece written for the quiz. The judgements are the writer’s, and the first line says so.','Events: Jonah 1:1-3 only. Speech follows the World English Bible closely or in plain words.','The text does not say why Jonah ran; fear is raised only as the writer’s “maybe” or supposition. Jonah 4:2 gives his own reason later, which this piece does not discuss. Please note this for students who know the story.','“Without a word” reflects that 1:1-3 records no reply from Jonah.'],
[('LI','What does the word “flee” or “run” mean here?','To get away',[('To go fishing','true-but-irrelevant'),('To obey quickly','opposite'),('To stay behind','opposite')],[4],['other way','away from','set off','heading'],V),
('I&I','What is the writer’s main point?','Jonah was wrong to run from his task',[('Nineveh was too dangerous to visit','opposite'),('Ships to Tarshish cost a lot of money','one-fact'),('Jonah was right to choose his own way','opposite')],[4],['run','ran','flee','Tarshish'],VIEW),
('C&E','Why does the writer put questions to the reader?','To get the reader thinking and agreeing',[('To ask the reader for facts about ships','not-in-text'),('To show the writer has no opinion at all','opposite'),('To record what Jonah asked the sailors','not-in-text')],[3],['wicked','wickedness'],PERS),
('C&E','Why does the writer admit that the task might frighten anyone?','To seem fair before arguing against Jonah',[('To agree that Jonah did the right thing','opposite'),('To warn readers never to visit Nineveh','not-in-text'),('To change the subject to something else','not-in-text')],[2,3,4],['Nineveh','Tarshish','wicked','wickedness'],PERS),
('CI','What would the writer most likely tell a friend facing a hard job?','Say that you are afraid and ask for help',[('Find a way to get as far off as you can','opposite'),('Pretend that you never heard about the job','opposite'),('Pay somebody to take you on a long journey','word-match')],[4,6],['help','afraid','terrified','Honesty'],['CS5.3','IC6.3'])])

Q2=T('w08-quiz-thanks','Go Back and Say Thank You','persuasive',['Luke 17:11-19'],
['On the way to Jerusalem, ten men with leprosy met Jesus and stood at a distance','They called out, “Jesus, Master, have mercy on us!”','He told them to go and show themselves to the priests','As they went, they were cleansed','One turned back, praising God loudly, and fell at Jesus’ feet to thank him','That man was a Samaritan','Jesus asked where the other nine were'],
'''Have you said thank you today? |Read this story, and then do it!
Jesus was going to Jerusalem. |Ten men with a bad skin disease, called leprosy, saw him. |They stood far away. ~1
"Jesus, Master, have mercy on us!" they shouted. ~2
"Go and show yourselves to the priests," said Jesus. ~3|As they went, they were cleansed. ~4|Their sick skin was clean again. ~4
How happy they must have been! |But only one man turned back. |He praised God loudly. |He fell at Jesus’ feet and thanked him. ~5|He was a Samaritan, someone many people looked down on. ~6
"Were there not ten?" asked Jesus. "Where are the other nine?" ~7
Maybe the nine were busy or excited. We do not know. |But do not be like them! |But a thank you takes only a moment.
So go on. Think of someone who helped you. |Go back and tell them. |You will be glad you did, and so will they.''',
'''When did you last go out of your way to thank somebody? |If you have to think hard, this is for you.
On the road to Jerusalem, ten men with leprosy came to meet Jesus, keeping their distance as such sufferers had to. ~1
"Jesus, Master, have mercy on us!" they called. ~2
He told them to go and show themselves to the priests. ~3|And as they went, they were cleansed. ~4
Imagine the joy! |Yet only one of the ten turned around. |Praising God at the top of his voice, he fell on his face at Jesus' feet and gave him thanks. ~5|And he was a Samaritan, a foreigner from whom many would have expected very little. ~6
Jesus asked, "Weren't ten cleansed? But where are the nine?" ~7
Do not be one of the nine. |Perhaps they were hurrying to their families. That is easy to understand. |Still, a gift this great deserved a moment.
So here is your challenge. Today, pick one person: a parent, a teacher, a friend. |Walk back, look them in the eye and say what you are grateful for. |It costs nothing, and it may mean the world.''',
'''We are all quick to ask and slow to come back. |Before you protest that you are an exception, consider ten men on a road. |Their story is short, but it has a way of catching us out.
As Jesus travelled towards Jerusalem, ten lepers came out to meet him, though they stood at a distance, cut off by their disease from ordinary company. ~1
Lifting their voices, they cried, "Jesus, Master, have mercy on us!" ~2
His reply was brief: they were to go and show themselves to the priests. ~3|Off they went, and on the way they were cleansed of their disease. ~4 |Picture the first man to notice, staring at his own hands, and then the shouting that must have followed.
What would you have done next? |One of them wheeled round, glorifying God in a loud voice, flung himself at the feet of Jesus and thanked him. ~5|This man, the story pointedly adds, was a Samaritan. ~6 |He was the one from whom a crowd might have expected the least.
"Weren't the ten cleansed?" said Jesus. "But where are the nine?" ~7
It is a question that still stings. |I doubt whether the nine were wicked. More likely they were overjoyed, and in a hurry to get their old lives back. |That is precisely the danger: the happier we are with a gift, the faster we may forget the giver. |We rarely decide to be ungrateful. |We simply mean to say thank you later, and later has a habit of never arriving.
Do not let it happen to you. |Think of someone whose help you have been enjoying without a word, and go back to them today. |Gratitude kept to yourself does them no good at all.''',
['Persuasive piece written for the quiz. The advice to the reader is the writer’s, not Scripture.','Events and speech: Luke 17:11-19, World English Bible closely or in plain words. Jesus’ closing words to the man (17:19) are left out.','Added or hedged: “Imagine the joy”, “Perhaps they were hurrying to their families”, “More likely … in a hurry to get their old lives back”. The text does not say why the nine did not return.','Background: that lepers had to keep apart (compare Leviticus 13:46) and that Samaritans were often looked down on (compare John 4:9) comes from outside this passage.'],
[('R','Where did Jesus tell the ten men to go?','To the priests',[('To Jerusalem','word-match'),('To Samaria','word-match'),('To the river','not-in-text')],[3],['priests']),
('LI','What does it mean that the men were “cleansed”?','They were healed of the disease',[('They washed their dusty clothes','word-match'),('They were sent far away again','opposite'),('They were given brand new sandals','not-in-text')],[1,4],['leprosy','disease','skin','clean'],V),
('I&I','What is the writer’s main message to the reader?','Take the time to thank those who help you',[('Keep a long way off from people who are ill','one-fact'),('Visit a priest whenever you are feeling unwell','one-fact'),('Ask for help loudly so that someone hears you','one-fact')],[5,7],['thank','Gratitude','grateful'],THEME),
('C&E','Why does the writer begin by talking to “you”?','To make the reader think about their own life',[('To name one of the ten men in the story','not-in-text'),('To show the story happened to the reader','too-extreme'),('To explain what a Samaritan was called','not-in-text')],[],[],WHY),
('C&E','Why does the writer mention what the nine might have been doing?','To show how easy it is to forget to say thanks',[('To prove that the nine men were very wicked','opposite'),('To tell us which road each of the men went down','not-in-text'),('To argue that the one man should have stayed away','opposite')],[5,7],['one','nine','thanked','thanks'],PERS)])
Q3=T('w08-quiz-joshua','Joshua’s Challenge','persuasive',['Joshua 24:1','Joshua 24:13-27'],
['Joshua gathered all the tribes of Israel at Shechem','He reminded them that God had given them land they had not worked for, cities they had not built and fruit they had not planted','He told them to serve the Lord sincerely and put away other gods','He told them to choose that day whom they would serve','He said, “As for me and my house, we will serve the Lord”','The people said they would serve the Lord, who had brought them out of Egypt','Joshua warned them that this was not an easy promise to keep','They said they were witnesses to their own choice','Joshua set up a large stone under an oak as a witness'],
'''Joshua was now old. |He called all the tribes of Israel together at a place called Shechem. ~1
He told them what God had said. |"I gave you land you did not work for, and cities you did not build. ~2|You eat from vines and olive trees you did not plant." ~2
Then Joshua said, "So serve the Lord truly. |Put away other gods. ~3|Choose today who you will serve. ~4|But as for me and my house, we will serve the Lord." ~5
The people answered, "We will serve the Lord too! |He brought us out of Egypt." ~6
Joshua did not cheer. |"It will not be easy," he warned them. ~7
"No," they said. "We will serve the Lord."
"Then you are witnesses," said Joshua. |"We are witnesses," they said. ~8
Joshua put up a big stone under an oak tree. |It would help them remember their promise. ~9''',
'''Joshua was old, and he had one more thing to say. |He gathered all the tribes of Israel at Shechem. ~1
First he gave them God's own reminder: "I gave you a land on which you had not laboured, and cities which you didn't build. ~2|You eat of vineyards and olive groves which you didn't plant." ~2
"Now therefore," said Joshua, "serve the Lord in sincerity and truth, and put away the other gods. ~3|Choose today whom you will serve. ~4|But as for me and my house, we will serve the Lord." ~5
The people replied at once. |Their answer was loud and sure. |They would never forsake the Lord, they said, for it was he who had brought them out of slavery in Egypt. ~6
You might expect Joshua to be delighted. |Instead he warned them, "You can't serve the Lord lightly, for he is a holy God." ~7
"No," they insisted, "but we will serve the Lord."
"You are witnesses against yourselves," said Joshua, and they agreed: "We are witnesses." ~8
Then he took a great stone and set it up under an oak, so that no one could later pretend that the promise had never been made. ~9''',
'''Leaders who want people to follow them usually make the path sound easy. |Joshua, gathering all the tribes of Israel at Shechem near the end of his life, did something far more daring. ~1|He had led these people for many years, and he knew how easily good intentions fade.
He began with what they had been given, speaking the words of God: a land on which they had not laboured, cities they had not built, ~2|vineyards and olive groves they had never planted. ~2 |It is worth pausing there, for people who live among gifts can soon come to think they earned them all.
Only then did he make his appeal: "Serve the Lord in sincerity and in truth, and put away the gods which your fathers served. ~3|Choose today whom you will serve," ~4|and, without waiting to see which way the crowd would lean, he declared, "but as for me and my house, we will serve the Lord." ~5
The response was swift. Far be it from us, said the people, to forsake the one who brought us up out of Egypt, out of the house of bondage. ~6
A speaker eager for applause would have stopped there. |Joshua did the opposite, telling them bluntly that they were not able to do it, for the Lord was a holy God. ~7 |Imagine the silence that might have followed, and the faces of those who had spoken so quickly.
Stung, perhaps, they would not be put off, and they consented to stand as witnesses against themselves. ~8
Last of all, under an oak, he raised a great stone, a silent hearer of all that had been promised, which would still be standing when the excitement had worn away. ~9 |Words are soon forgotten, but a person walking past that stone might remember, and be made to think again.''',
['Retelling of Joshua 24:1 and 24:13-27. Speech follows the World English Bible closely or in plain words. Verses 2-12 are left out, apart from verse 13, which is part of God’s speech.','Narrator: “Joshua was old, and he had one more thing to say”, “You might expect…”, “Leaders who want people to follow them…”, “A speaker eager for applause…” are comments.','Hedged: “Stung, perhaps”. “So that no one could later pretend” and “when the excitement had worn away” are readings of 24:27.','Background: Joshua’s age is from Joshua 23:1-2 and 24:29.','Translation point: 24:19 (“You can’t serve Yahweh”) is summed up as a warning in A and B.'],
[('LI','What does it mean that Joshua told them to choose?','They must decide whom to serve',[('They must pick a new leader','not-in-text'),('They must select a field to farm','true-but-irrelevant'),('They must find a stone to lift','word-match')],[4],['serve']),
('LI','What does it tell us that the land was one they had not worked for?','It was a gift to them',[('It was poor farming land','not-in-text'),('It still belonged to Egypt','word-match'),('They had paid a high price','opposite')],[2],['gave','given','did not work','not laboured','not built'],VH),
('CI','Why might Joshua have warned them that serving would not be easy?','So that they would think hard before promising',[('So that they would go back to live in Egypt','not-in-text'),('Because he did not want to serve the Lord himself','opposite'),('Because the stone was too heavy for them to move','word-match')],[5,7,8],['warned','easy','lightly','holy','able'],['CS5.3']),
('I&I','What can we tell about Joshua from this text?','He led by stating his own choice openly',[('He waited to see what the crowd would do','opposite'),('He wanted to make the promise seem small','opposite'),('He cared more for olive trees than people','one-fact')],[5],['as for me','me and my house'],THEME),
('I&I','Why did Joshua set up the stone?','To remind the people of what they had promised',[('To mark the spot where a battle had been won','not-in-text'),('To show visitors where the town of Shechem began','word-match'),('To give the people somewhere to rest in the shade','not-in-text')],[8,9],['remember','promise','promised','witnesses'],['CS6.3','CS6.2'])])

Q4=T('w08-quiz-solomon','Solomon’s Great Wisdom','report',['1 Kings 4:29-34'],
['God gave Solomon very great wisdom and understanding, like the sand on the seashore','His wisdom was greater than that of the people of the east and of Egypt','He was wiser than other famous wise men','His fame spread to the nations all around','He spoke three thousand proverbs and his songs numbered one thousand and five','He spoke about trees and plants, from the cedar to the hyssop','He also spoke about animals, birds, creeping things and fish','People of all nations came to hear his wisdom, sent by kings'],
'''Solomon was a king of Israel. |God gave him great wisdom and understanding. |It was as wide as the sand on the seashore. ~1
The people of the east were known for being wise. So was Egypt. |But Solomon was wiser. ~2
He was wiser than all other men, even famous ones like Ethan and Heman. ~3
News about him spread to the nations all around. ~4
Solomon made many wise sayings, called proverbs. |He spoke three thousand of them! |He also had one thousand and five songs. ~5
He could talk about nature too. |He spoke about trees, from the tall cedar to the small hyssop that grows out of a wall. ~6
He spoke about animals, birds, creeping things and fish. ~7
So people came from all nations to hear him. |Kings who had heard of his wisdom sent them. ~8''',
'''This report gathers what one passage of the Bible records about the wisdom of King Solomon. |It tells us where his wisdom came from, how great it was, what he did with it and who came to hear it.
It was a gift. God gave Solomon abundant wisdom and understanding, as vast as the sand on the seashore. ~1
It was unmatched. His wisdom was greater than that of all the people of the east and all the wisdom of Egypt. ~2|He was wiser than all men, including Ethan, Heman, Calcol and Darda, who must have been well known for their cleverness. ~3|As a result, his fame reached the nations all around. ~4
It was productive. He spoke three thousand proverbs, which are short sayings that teach something true, and his songs numbered one thousand and five. ~5
It was wide-ranging. He spoke about plants, from the mighty cedar of Lebanon to the little hyssop that sprouts from a wall. ~6|He also spoke about animals, birds, creeping things and fish. ~7
Finally, it drew visitors from far away. People of all nations came to hear him, sent by kings who had heard about his wisdom. ~8''',
'''Some rulers are remembered for their armies and some for their buildings. |This short report, drawn from the first book of Kings, concerns a different sort of greatness. |It is brief, yet it manages to tell us where this greatness came from, how large it was, what it produced and how far its fame travelled.
Its source is stated first: Solomon's wisdom was something God gave him, and with it an understanding so large that the writer compares it to the sand on the seashore. ~1
Next comes its rank, which the writer shows by comparison. It surpassed the wisdom of all the peoples of the east, and even that of Egypt. ~2|Solomon was wiser than every other man, among them Ethan the Ezrahite, Heman, Calcol and Darda, names which evidently meant something to the first readers. ~3|To be placed above such people was no small praise, much as we might praise a runner by naming the champions left behind.|Small wonder that his reputation spread through the surrounding nations. ~4
Nor did he keep his cleverness to himself. His proverbs numbered three thousand, and his songs a thousand and five. ~5 |A person who read one proverb each day would need more than eight years to reach the end of them.
His curiosity, moreover, seems to have had no favourites. He discussed trees, from the towering cedar of Lebanon down to the humble hyssop growing out of a wall, ~6|and he spoke of beasts, birds, creeping things and fish. ~7 |Great things and small things alike, it appears, were worth his attention.
The final detail is perhaps the most telling: from all nations people travelled to hear him, sent by the kings of the earth. ~8''',
['Report: 1 Kings 4:29-34, World English Bible, closely or in plain words.','Added: the headings-style openings (“It was a gift” and so on) organise the facts. “Solomon was a king of Israel” and the explanation of “proverbs” are background.','Hedged: “must have been well known”, “evidently meant something to the first readers”, “perhaps the most telling”.','Narrator: the opening remark (C) about armies and buildings, and “had no favourites”.'],
[('R','How many songs did Solomon have?','One thousand and five',[('Three thousand','word-match'),('One thousand and fifty','word-match'),('Five thousand','not-in-text')],[5],['songs','thousand']),
('LI','What does it mean that Solomon’s wisdom was greater than Egypt’s?','He was wiser than the wise there',[('He ruled over the land of Egypt','not-in-text'),('He had lived in Egypt for years','not-in-text'),('He owned more sand than Egypt had','word-match')],[2],['wiser','surpassed','greater'],VH),
('CI','What can we work out about Ethan and Heman?','They were famous for being wise',[('They were Solomon’s own sons','not-in-text'),('They wrote down all his songs','word-match'),('They were kings who came to visit','one-fact')],[3],['wiser','famous','cleverness','meant']),
('C&E','Why does the writer give numbers for the proverbs and songs?','To show just how much Solomon created',[('To help the reader sing all the songs','word-match'),('To prove that he was good at counting','not-in-text'),('To list which song was the most loved','not-in-text')],[5],['thousand'],WHY),
('I&I','What is the main idea of this report?','Solomon’s wisdom was great, wide and well known',[('Solomon spent most of his time studying fish','one-fact'),('Egypt had no wise people living in it at all','too-extreme'),('Kings liked to send their people on long journeys','one-fact')],[1,5,8],['wisdom'],['CS6.2','CS6.3'])])

# Questions about the writer's choices are proved by the writer's own sentences.
def proof(text,n,**want):
    q=text['questions'][n-1]
    for l in 'ABC':
        S=[x for p in text['levels'][l] for x in p]
        hit=[]
        for frag in want[l]:
            m=[x for x in S if frag in x['text']]
            assert m,(q['id'],l,frag)
            hit+=[x for x in m if x not in hit]
        hit.sort(key=lambda x:int(x['id'][1:]))
        q['evidence'][l]={'spans':[{'sentence':x['id'],'from':0,'to':-1} for x in hit],'clues':[c for c in want.get('clues',[]) if any(c in x['text'] for x in hit)]}
proof(L1,1,A=['Nehemiah was right','wise one'],B=['exactly the right choice'],C=['chose rightly'],clues=['right','wise','rightly'])
proof(L1,2,A=['wise one'],B=['exactly the right choice','sensible way'],C=['chose rightly','Most cleverly'],clues=['believe','right','sensible','convinced','cleverly'])
proof(L1,4,A=['Nehemiah did two things','wise one'],B=['sensible way','Best of all'],C=['Faith and good sense','Most cleverly'],clues=['wise','sensible','Best','cleverly'])
proof(L1,5,A=['Some people might say','would never be finished','Others might say','would not be safe'],B=['Some would say','I disagree','Others might say','Yet Nehemiah did trust'],C=['It is tempting to say','I cannot agree','someone might argue','thought otherwise'],clues=['might','would say','disagree','tempting','argue'])
proof(L3,3,A=['I think Jehoshaphat','We should all'],B=['every leader should','took real courage'],C=['It seems to me','deserves our respect'],clues=['think','should','opinion','seems','deserves'])
proof(Q1,2,A=['wrong to run'],B=['serious mistake'],C=['badly mistaken','His error'],clues=['wrong','mistake','mistaken','error'])
proof(Q1,3,A=['how could they change'],B=['How else would'],C=['which of us','heaviest point'],clues=[])
proof(Q1,4,A=['job looked scary','scared too','not a good reason'],B=['sounded dangerous','I understand the worry','However, a message'],C=['easy to call him a coward','which of us','Fear is no crime','His error'],clues=['scared','worry','Fear','However'])
proof(Q1,5,A=['please help me'],B=['wiser to stay','Honesty is braver'],C=['bringing it into the open','argue, plead or confess'],clues=['help','Honesty','confess'])
proof(Q2,3,A=['thank you takes','Go back and tell'],B=['deserved a moment','here is your challenge','Walk back'],C=['go back to them today','Gratitude kept'],clues=['thank','grateful','Gratitude'])
proof(Q2,4,A=['Have you said','then do it'],B=['When did you last','this is for you'],C=['quick to ask','Before you protest'],clues=['you','We'])
proof(Q2,5,A=['Maybe the nine'],B=['Perhaps they were hurrying','easy to understand'],C=['More likely','precisely the danger'],clues=['busy','excited','hurrying','hurry','forget'])

# --- write, validate, review page (same checks as Week 7) -------------------
tail=open('week7_more.py',encoding='utf8').read()
tail=tail[tail.index('# --- write, validate, review page'):]
exec(tail.replace('w07-','w08-').replace('Week 7','Week 8').replace('review-week7','review-week8'))
