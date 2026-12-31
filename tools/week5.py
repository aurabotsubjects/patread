# Week 5 content: complex inference. Same format as week4.py. Run from the tools folder: python3 week5.py
import json,random,html,sys
sys.path.insert(0,'.')
SM={'R':['TD1'],'LI':['CS5.1'],'CI':['CS5.3'],'I&I':['CS6.3'],'C&E':['TF5.3']}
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
    return {'id':id,'title':title,'genre':genre,'scripture':scr,'headings':headings,'week':5,'reviewed':None,'anchorFacts':{f'F{i}':x for i,x in enumerate(facts,1)},'levels':lv,'ledger':ledger,'questions':out,**extra}

V=['V5.1','CS5.1']
L1=T('w05-voyage-01','Paul Sails for Rome','narrative',['Acts 27:1-20'],
['Paul and other prisoners were sent by ship to Italy in the care of a centurion named Julius','Julius treated Paul kindly and let him visit his friends at Sidon','The winds were against them and sailing was slow and difficult','At Fair Havens, late in the season, Paul warned that sailing on would bring damage and loss','Julius listened to the ship’s master and owner rather than Paul, and most wanted to sail on to Phoenix','A gentle south wind began to blow, so they thought they had what they wanted and set out','A violent wind struck and the ship was driven along','The crew secured the small boat, strengthened the ship with cables, and threw cargo and then tackle overboard','Neither sun nor stars appeared for many days, and all hope of being saved was lost'],
'''Paul was a prisoner. ~1|He had to go to Italy by ship. ~1|A centurion named Julius was in charge of him. ~1
Julius was kind. At Sidon, he let Paul visit his friends. ~2
The wind blew against the ship, so sailing was slow and hard. ~3
It was late in the year. ~4|At a place called Fair Havens, Paul gave a warning. ~4|"If we sail now, there will be damage and loss," he said. ~4
But Julius listened to the captain and the owner of the ship. ~5|Fair Havens was a bad place to spend the winter, so most wanted to sail on to a harbour called Phoenix. ~5
Then a soft south wind began to blow. ~6|"This is just what we need!" they thought. ~6|So they set out. ~6
Before long, a wild wind roared down. ~7|It pushed the ship along. ~7
The men pulled up the small boat. ~8|They tied strong ropes around the ship. ~8|They threw the cargo and gear into the sea. ~8
For many days there was no sun and no stars. ~9|No one hoped to be saved any more. ~9''',
'''Paul was a prisoner, and he was being sent by ship to Italy. ~1|A centurion named Julius, a Roman officer, was in charge of him and some other prisoners. ~1
Julius treated Paul kindly. ~2|When the ship stopped at Sidon, he let Paul go to his friends so that they could care for him. ~2
From there the winds were against them. ~3|For many days they crept along, until, with great difficulty, they reached a place on the island of Crete called Fair Havens. ~3
By now the sailing season was nearly over, and the sea had become dangerous. ~4|"Sirs," Paul warned them, "I can see that this voyage will bring damage and great loss, to the cargo, the ship and even our lives." ~4
Julius, however, trusted the ship’s master and its owner more than he trusted Paul. ~5|Fair Havens was a poor place to spend the winter, so most of them voted to sail on to the harbour of Phoenix. ~5
Soon a gentle south wind began to blow. ~6|Thinking they had exactly what they wanted, they pulled up the anchor and sailed close along the shore. ~6
Then, without much warning, a violent wind swept down from the island. ~7|The ship could not face it, so the sailors gave way and let it be driven along. ~7
They hauled up the small boat, passed cables round the ship to hold it together, and began to throw the cargo overboard. ~8|On the third day they threw out the ship’s own gear with their hands. ~8
For many days neither sun nor stars appeared. ~9|At last, all hope of being saved was gone. ~9''',
'''Imagine a wooden ship, creaking at its ropes, with the whole wide sea still ahead.|On board was Paul, a prisoner being sent to Italy, along with other prisoners in the care of a centurion named Julius. ~1
Julius seems to have been a fair-minded man, for he treated Paul kindly. ~2|At Sidon, the first stop, he even allowed his prisoner to go ashore to his friends and be looked after. ~2
But the winds were contrary, which means they blew the wrong way. ~3|Day after day the ship laboured along, and only with great difficulty did it come to a place on Crete called Fair Havens. ~3
So much time had slipped away that the season for safe sailing was nearly past. ~4|"Sirs," said Paul, "I perceive that this voyage will be full of harm and heavy loss, not only of the cargo and the ship, but of our lives as well." ~4
The centurion listened, but he gave more weight to the master and the owner of the ship, who surely knew the sea. ~5|Since Fair Havens was no good place to pass the winter, the majority chose to push on to Phoenix, a harbour further along the coast of Crete. ~5
And then, as if to prove them right, a soft wind began to breathe from the south. ~6|"Just what we hoped for," they must have said, and they weighed anchor and set off, hugging the shore. ~6
It did not last.|A tempest of a wind came hurtling down from the land, seized the ship and would not let her face it, so there was nothing to do but be driven wherever it pleased. ~7
Now the sailors fought for every advantage.|They hoisted the small boat aboard, bound cables about the hull to strengthen it, and flung the cargo into the raging water. ~8|By the third day they were heaving the ship’s own tackle over the side. ~8
No sun by day, no stars by night, and the storm still pressing upon them: so it went on for many days, until every last hope of being saved had been taken away. ~9''',
['Narrative: Acts 27:1-20 in the order of the verses. Luke writes as “we”; this retelling uses “they”.','Narrator: “Imagine a wooden ship…”, “as if to prove them right”, “It did not last” and “Now the sailors fought for every advantage” are the storyteller’s comments.','Hedged: “Julius seems to have been a fair-minded man”, “who surely knew the sea” and “they must have said” are inferences; the words “Just what we hoped for” are not a quotation from Scripture (27:13 reports only their thought).','Sensory: “creaking at its ropes”, “raging water”.','Simplified: the stops at Myra, Cnidus and Salmone and the change to a ship of Alexandria (27:5-8) are left out. “The sailing season was nearly over” stands for “the Fast had now already gone by” (27:9).','Translation point: 27:17 also says they lowered a “sea anchor” (other versions “gear”) for fear of sandbars; this is left out.'],
[('LI','What does it mean that the winds were “against” or “contrary” to the ship?','They made the journey slow and hard',[('They made the journey quick and easy','opposite'),('They stopped blowing for many days','not-in-text'),('They blew the ship the whole way across to Italy','opposite')],[3],['against','contrary','wrong way','difficulty','slow'],V),
('LI','Why did Julius not take Paul’s advice?','He trusted the men who ran the ship more',[('He did not like Paul and always treated him badly','opposite'),('He did not hear the warning that Paul gave','not-in-text'),('He wanted to spend the winter at Fair Havens','opposite')],[5],['listened to the captain','trusted','more weight']),
('CI','Why did setting out from Fair Havens seem like a good idea at the time?','The harbour was poor and a gentle wind had come',[('The wind from the south was already strong and wild','opposite'),('Paul had told them that the sea was now safe','opposite'),('The ship had no cargo left and was very light','not-in-text')],[5,6],['bad place','poor place','no good place','soft south wind','gentle south wind','soft wind']),
('CI','What do the sailors’ actions in the storm show?','They were trying everything to save the ship',[('They wanted to make the ship go much faster','not-in-text'),('They only cared about keeping the cargo dry','opposite'),('They had already made up their minds to leave the ship','not-in-text')],[7,8],['ropes','cables','cargo','gear','tackle'],['CS5.3']),
('CI','What does the whole story suggest about Paul’s warning at Fair Havens?','It was wise, because the danger he saw came true',[('It was wrong, because the south wind was gentle','one-fact'),('It was silly, because he was only a prisoner','not-in-text'),('It was too late, because they had already sunk','not-in-text')],[4,6,7,8,9],['warning','warned','damage','harm','wild wind','violent wind','tempest','hope'],['CS6.3'])])

L2=T('w05-storm-01','The Storm and the Angel','recount',['Acts 27:21-38'],
['After a long time without food, Paul stood up and told them to take courage, because no life would be lost, only the ship','Paul said an angel of God told him not to be afraid, that he must stand before Caesar, and that God had given him all who sailed with him','Paul believed God and said they must run aground on an island','On the fourteenth night, the sailors sensed land, measured the depth and found the water getting shallower','They let down four anchors and wished for daylight','Some sailors tried to escape in the small boat, Paul warned the centurion, and the soldiers cut the boat loose','At dawn Paul urged everyone to eat, gave thanks to God, broke bread and ate, and all were encouraged and ate','There were 276 people on board, and after eating they threw the wheat into the sea'],
'''Paul stood up. ~1|"Cheer up!" he said. ~1|"No one will die. Only the ship will be lost." ~1
"Last night an angel from God stood by me," said Paul. ~2|"He told me not to be afraid. I must stand before Caesar, and God will keep all of you safe." ~2
"I believe God," said Paul. ~3|"But we must run onto an island." ~3
On the fourteenth night, the sailors thought land was near. ~4|They let down a line to measure the water. ~4|It was getting less deep. ~4
They dropped four anchors. ~5|Then they wished for morning. ~5
Some sailors tried to get away in the small boat. ~6|Paul told Julius, "If these men do not stay, you cannot be saved." ~6|So the soldiers cut the ropes and let the boat fall. ~6
As day came, Paul asked everyone to eat. ~7|He took bread and thanked God. ~7|He broke it and ate. ~7|Then the others felt braver and ate too. ~7
There were 276 people on the ship. ~8|When they were full, they threw the wheat into the sea to make the ship lighter. ~8''',
'''The storm had raged for days, and the people on board had gone a long time without food.|Then Paul stood up among them. ~1|"You should have listened to me," he said, "but now take courage, because not one of you will lose your life. Only the ship will be lost." ~1
He told them why he was so sure.|"Last night an angel of the God I serve stood by me," said Paul. ~2|"He said, ‘Don’t be afraid, Paul. You must stand before Caesar, and God has given you all those who sail with you.’" ~2
"So cheer up," Paul went on, "for I believe God that it will happen just as I was told. ~3|But we must run aground on an island." ~3
On the fourteenth night, about midnight, the sailors sensed that land was near. ~4|They dropped a weighted line and found the water was twenty fathoms deep, and a little later only fifteen. ~4
Afraid of hitting rocks, they let down four anchors from the back of the ship and wished for daylight. ~5
Some of the sailors then tried to escape, lowering the small boat and pretending to set more anchors. ~6|Paul warned the centurion and the soldiers, "Unless these men stay in the ship, you cannot be saved." ~6|At once the soldiers cut the ropes and let the boat drop away. ~6
Just before dawn, Paul urged them all to eat something. ~7|He took bread, gave thanks to God in front of everyone, broke it and began to eat. ~7|They were all encouraged, and they ate too. ~7
There were 276 people on board. ~8|When they had eaten enough, they made the ship lighter by throwing the wheat into the sea. ~8''',
'''Think how a ship sounds after many days of storm: the groaning timbers, the slap of water, and people worn out, who have gone a long time without food.|Into that misery Paul stood up. ~1|"Sirs, you should have listened to me," he began, "yet now I urge you to take heart, for there will be no loss of life among you, but only of the ship." ~1
How could a prisoner be so certain?|"This very night," he explained, "an angel of the God whose I am, and whom I serve, stood beside me." ~2|The angel had said, "Don’t be afraid, Paul. You must stand before Caesar, and see, God has granted you all who are sailing with you." ~2
Paul did not say that the danger was over.|"I believe God," he declared, "that it will be exactly as I have been told. ~3|Nevertheless, we must be driven aground on some island." ~3
The fourteenth night came.|Around midnight, as the ship was tossed to and fro, the sailors began to suspect that land was close. ~4|They let down a sounding line and measured twenty fathoms, and a little further on, fifteen: the sea floor was rising to meet them. ~4
Fearing rocks in the darkness, they flung out four anchors from the stern and longed for the day. ~5
Not everyone meant to wait.|Some sailors lowered the small boat, pretending that they were about to set anchors from the bow, when really they meant to flee. ~6|Paul saw it and told the centurion and his soldiers that unless those men stayed in the ship, the rest could not be saved. ~6|The soldiers acted at once: they slashed the ropes and let the boat fall away. ~6
As daylight crept nearer, Paul pleaded with them all to eat, for they had taken nothing through fourteen days of waiting. ~7|Then he took bread, thanked God before them all, broke it and began to eat, as calmly as if he sat at a quiet table. ~7|Courage spread from one to another, and they all took food. ~7
Two hundred and seventy-six souls were aboard that ship. ~8|Strengthened by their meal, they heaved the wheat into the sea so that she would ride higher in the water. ~8''',
['Recount: Acts 27:21-38 in the order of the verses.','Narrator: “Think how a ship sounds…”, “How could a prisoner be so certain?”, “Paul did not say that the danger was over” and “Not everyone meant to wait” are comments.','Sensory and figurative: “groaning timbers”, “as calmly as if he sat at a quiet table”, “Courage spread from one to another”, “the sea floor was rising to meet them”.','Inferred: “so that she would ride higher in the water” are the writer’s reading of 27:32 and 27:38.','Units: a fathom is about 1.8 metres, so twenty and fifteen fathoms are roughly 37 and 27 metres (conversion from outside Scripture).','Textual variant: in 27:37 a few early manuscripts give 76 rather than 276. [Please verify against a critical edition.]'],
[('LI','What did Paul mean when he told them to “cheer up” or “take heart”?','They should feel hope again',[('They should sing a loud song','not-in-text'),('They should give up trying','opposite'),('They should go to sleep now','not-in-text')],[1],['Cheer up','take courage','take heart'],V),
('CI','Which sentence best sums up what Paul told the people?','All would live, though the ship would be lost',[('An angel had come and stood beside him in the night','one-fact'),('The ship and everyone on it would reach Rome','opposite'),('They would have to run aground on an island','one-fact')],[1,2,3],['No one will die','lose your life','no loss of life','ship','angel','island'],['CS5.2']),
('LI','What did Paul say would happen if the sailors did not stay on the ship?','The others could not be saved',[('The wheat could not be thrown out','not-in-text'),('The soldiers would row away instead','not-in-text'),('The angel would not come back again','not-in-text')],[6],['saved','stay']),
('LI','Why did the soldiers cut the ropes of the small boat?','To stop the sailors leaving in it',[('To make the ship sail much faster','not-in-text'),('To help the sailors set an anchor','opposite'),('To give Paul a way to get ashore','not-in-text')],[6],['get away','escape','flee','cut','slashed','boat']),
('CI','How do things change for the people from the start of this text to the end?','From going hungry to eating and feeling braver',[('From feeling calm to being too afraid to eat','opposite'),('From sailing safely to being lost in a storm','not-in-text'),('From having one angel to having four anchors','true-but-irrelevant')],[1,7,8],['not eaten','without food','braver','encouraged','Courage','ate'],['CS6.2'])])

L3=T('w05-furnace-01','The King Who Changed His Mind','narrative',['Daniel 3:13-30'],
['The furious king had Shadrach, Meshach and Abednego brought to him and asked if it was true they would not worship his image','He said he would throw them into the furnace and asked what god could save them from his hands','They answered that their God was able to save them, but even if he did not, they would not worship the image','In great anger the king had the furnace heated seven times hotter and had them tied and thrown in','The king was astonished to see four men walking unharmed in the fire, the fourth like a son of the gods','He called them out, calling them servants of the Most High God','Their bodies, hair and clothes were not harmed and they did not even smell of fire','The king praised their God, made a law that no one may speak against him, and gave the three men higher positions'],
'''Angry King Nebuchadnezzar sent for Shadrach, Meshach and Abednego. ~1|"Will you not worship my gold statue?" he asked. ~1
"If you will not bow down to it, you will be thrown into a fiery furnace," he said. ~2|"What god can save you from my hands?" ~2
"Our God can save us," they said. ~3|"But even if he does not, we will not worship your statue." ~3
In a rage, the king had the furnace made seven times hotter. ~4|The three were tied up and thrown in. ~4
Then the king jumped up in shock. ~5|"I see four men walking in the fire!" he said. ~5|"They are not hurt. The fourth looks like a son of the gods." ~5
The king went near the furnace. ~6|"Servants of the Most High God, come out!" he called. ~6
Out they came. ~7|Their hair and clothes were not burnt. They did not even smell of smoke. ~7
Then the king praised their God, who had sent his angel to save them. ~8|He made a law that no one could speak against this God. ~8|He gave the men better jobs. ~8''',
'''King Nebuchadnezzar was in a rage, and he ordered that Shadrach, Meshach and Abednego be brought before him. ~1|"Is it true," he demanded, "that you do not serve my god or worship the golden image I set up?" ~1
He offered them one more chance, and then he made his threat. ~2|If they refused, they would be thrown that very hour into a burning furnace. "And what god can rescue you from my hands?" he asked. ~2
The three did not beg. ~3|"The God we serve is able to deliver us," they said. "But even if he does not, we will not serve your gods or worship your golden image." ~3
The king’s face changed with fury. ~4|He commanded that the furnace be heated seven times hotter than usual, and had the three tied up in their clothes and thrown into it. ~4
Suddenly the king leapt to his feet. ~5|"Didn’t we throw three men into the fire, tied up?" he asked. "Look! I see four men walking about, free and unharmed, and the fourth looks like a son of the gods!" ~5
He went to the mouth of the furnace and shouted, "Shadrach, Meshach and Abednego, servants of the Most High God, come out!" ~6
Out they walked. ~7|The officials crowded round and saw that the fire had not touched their bodies. Not a hair was singed, their clothes were the same, and there was no smell of fire on them. ~7
Then Nebuchadnezzar said, "Blessed be the God of Shadrach, Meshach and Abednego, who has sent his angel to save his servants!" ~8|He made a decree that no one was to speak against their God, and he promoted the three men in the land of Babylon. ~8''',
'''A king who is used to being obeyed does not take kindly to the word no.|Nebuchadnezzar, in rage and fury, had Shadrach, Meshach and Abednego marched before him. ~1|"Is it on purpose," he asked, "that you neither serve my god nor worship the image of gold which I have set up?" ~1
He would give them another chance, he said, but only one. ~2|Bow when the music sounds, or be flung that same hour into the burning fiery furnace, "and who is the god that can deliver you out of my hands?" ~2
It was a question meant to have no answer, yet the three answered it. ~3|Their God, they said, was able to deliver them from the furnace and from the king. ~3|"But even if he does not," they went on, "know this, O king: we will not serve your gods or worship the golden image." ~3
The king’s very face was twisted with anger. ~4|He ordered the furnace stoked seven times hotter than usual, and strong soldiers bound the three, clothes and all, and threw them into the middle of the flames. ~4
Then something happened that no king’s command could explain.|Nebuchadnezzar rose in haste, astonished. ~5|"Look," he cried, "I see four men loose, walking in the midst of the fire, and they are not hurt, and the fourth looks like a son of the gods!" ~5
Now it was the king who came close to the furnace door, and the king who called out. ~6|"Shadrach, Meshach and Abednego, you servants of the Most High God, come out!" ~6
When they stepped from the flames, the governors and counsellors gathered to stare. ~7|The fire had had no power over their bodies: their hair was not singed, their clothes were unchanged, and not even the smell of burning clung to them. ~7
The man who had asked what god could save them now blessed their God, who had sent his angel to rescue servants that trusted him. ~8|He issued a new decree, with a fierce punishment for anyone who spoke against this God, and he promoted the three in the province of Babylon. ~8''',
['Narrative: Daniel 3:13-30 in the order of the verses.','Narrator: “A king who is used to being obeyed…”, “The three did not beg”, “It was a question meant to have no answer”, “something happened that no king’s command could explain” and “Now it was the king who…” are comments that draw out the change in the king.','Sensory: “marched”, “stepped from the flames”, “gathered to stare”.','Restraint: the deaths of the soldiers (3:22) are told in Friday’s text only. The punishment in 3:29 is called “fierce” without its detail.','Translation point: 3:25 reads “a son of the gods” in the World English Bible; the King James Version reads “the Son of God”.'],
[('CI','Why did the king get so very angry?','The three would not obey, even when threatened',[('The music had not been played loudly enough','not-in-text'),('The furnace was not as hot as he had wanted','one-fact'),('The officials had laughed at him in public','not-in-text')],[2,3,4],['will not worship','will not serve','rage','fury','anger'],['CS5.3']),
('LI','What do the words “But even if he does not” show about the three men?','They would stay faithful whatever happened',[('They were quite sure that nothing could ever hurt them','too-extreme'),('They did not believe God was able to help','opposite'),('They were ready to change their minds later','opposite')],[3],['even if he does not','But even if he does not']),
('CI','How does the king change from the start of the story to the end?','He goes from scorning their God to praising him',[('He goes from praising their God to mocking and scorning him','opposite'),('He goes from being angry to being frightened of fire','one-fact'),('He goes from liking the three men to punishing them','opposite')],[1,2,5,6,8],['angry','rage','What god','what god','praised','Blessed','blessed'],['CS6.2']),
('CI','Why did the king call them “servants of the Most High God”?','He had seen them kept safe in the fire',[('They had told him to use that title','not-in-text'),('He had heard the music play once more','not-in-text'),('They had agreed to worship his statue','opposite')],[5,6,7],['four men','unharmed','not hurt','Most High God'],['CS5.3']),
('I&I','What is the main message of this story?','Trusting God can matter more than a king’s command',[('A very hot furnace is a dangerous place for anyone','one-fact'),('Kings should always be obeyed without question','opposite'),('Important jobs are given to people who wait','not-in-text')],[3,5,7,8],['God','trusted'],['CS6.3'])])

L4=T('w05-wreck-01','The Wreck on Malta','narrative',['Acts 27:39-44','Acts 28:1-6'],
['At daylight they did not know the land, but saw a bay with a beach and tried to run the ship onto it','The ship ran aground; the front stuck fast and the back broke up in the waves','The soldiers wanted to kill the prisoners, but the centurion, wishing to save Paul, stopped them','Those who could swim went first and the rest floated on planks and pieces of the ship, and all reached land safely','They learned the island was Malta, and the islanders kindly lit a fire because of the rain and cold','As Paul put sticks on the fire, a viper came out and fastened on his hand','The islanders thought he must be a murderer who would not be allowed to live','Paul shook the snake into the fire and was not harmed','After watching a long time and seeing nothing bad happen, they changed their minds and said he was a god'],
'''No one knew what land they saw at daybreak. ~1|But they saw a bay with a beach. ~1|They tried to sail the ship onto it. ~1
The ship hit the bottom. ~2|The front stuck fast. ~2|The waves began to break up the back. ~2
The soldiers wanted to kill the prisoners, so none could swim away. ~3|But Julius wanted to save Paul, so he stopped them. ~3
Swimmers jumped in first. ~4|The others held on to bits of the ship. ~4|All got safely to land. ~4
The island was Malta. ~5|The people there were very kind. ~5|It was cold and rainy, so they lit a fire. ~5
Paul picked up some sticks and put them on the fire. ~6|A poisonous snake came out and held on to his hand. ~6
"This man must be a murderer," the people said. ~7|"He got away from the sea, but now he is being punished." ~7
Paul shook the snake off into the fire. ~8|He was not hurt. ~8
They watched for a long time. ~9|Nothing bad happened. ~9|So they changed their minds and said he was a god. ~9''',
'''When daylight came, the sailors did not recognise the land, but they noticed a bay with a sandy beach and decided to run the ship onto it. ~1
They cut the anchors loose, hoisted a small sail and headed for the shore. ~1|But the ship struck a place where two currents met. The front jammed fast, while the pounding waves began to break the back apart. ~2
The soldiers planned to kill the prisoners, in case any should swim off and escape. ~3|The centurion, however, wanted to save Paul, so he stopped them. ~3
He ordered those who could swim to jump overboard first. ~4|The rest followed on planks and pieces of the ship, and so every single person reached land safely. ~4
Only then did they learn that the island was called Malta. ~5|The islanders were unusually kind: since it was raining and cold, they lit a fire and welcomed everyone. ~5
Paul gathered a bundle of sticks and laid it on the flames. ~6|The heat drove out a viper, which fastened itself on his hand. ~6
"No doubt this man is a murderer," the islanders whispered to each other. "He escaped the sea, but Justice will not let him live." ~7
Paul simply shook the creature off into the fire and suffered no harm. ~8
They waited for him to swell up or drop dead. ~9|After a long time, when nothing happened, they changed their minds completely and said that he was a god. ~9''',
'''Morning showed them a coast that nobody could name. ~1|What they could make out was a bay with a beach, and they resolved, if it could be done, to drive the ship ashore there. ~1
Casting off the anchors, loosing the rudder ropes and raising the foresail to the wind, they made straight for the sand. ~1|But the vessel ran aground where two seas met; her bow stuck and would not budge, and her stern began to shatter under the violence of the waves. ~2
In the confusion, the soldiers proposed killing the prisoners, so that none could swim away. ~3|The centurion would not allow it, because he was determined to save Paul. ~3
Instead, he commanded the swimmers to leap overboard first and strike out for land, while the others came after on planks and wreckage. ~4|The ship was lost, yet every person aboard came safely to shore, just as Paul had said they would. ~4
The island, they now discovered, was Malta. ~5|Its people showed the soaked strangers uncommon kindness, kindling a fire against the rain and the cold. ~5
Picture Paul, fresh from the sea, not resting but gathering sticks for that fire. ~6|As he laid the bundle on the flames, a viper, roused by the heat, shot out and clung to his hand. ~6
The islanders saw the creature dangling there and drew their own conclusion. ~7|"This man must be a murderer," they said. "The sea could not take him, but Justice has not allowed him to live." ~7
Paul, however, shook the snake into the fire and was none the worse for it. ~8
They kept their eyes on him, expecting him to swell or suddenly fall dead. ~9|The minutes stretched on and nothing of the kind occurred, until they swung from one opinion to its opposite and declared that he was a god. ~9''',
['Narrative: Acts 27:39-44 and 28:1-6 in the order of the verses.','Narrator: “Picture Paul…”, “drew their own conclusion” and “just as Paul had said they would” (the last refers to 27:22-26).','Sensory: “soaked strangers”, “pounding waves”, “The minutes stretched on”.','Added wording: “whispered” in Level B; the text says only that they said it to one another. “Sandy” describes the beach and is not in the verse.','Note: the islanders’ two opinions (murderer, then god) are their own words; the passage does not say either is true.','Note: “Justice” in 28:4 is a name the islanders used for a power that punishes wrongdoers (explanation from outside Scripture).'],
[('LI','Why did the soldiers want to kill the prisoners?','So that no prisoner could swim off and escape',[('Because the prisoners had wrecked the ship','not-in-text'),('Because there would not be enough food on the island','not-in-text'),('Because the prisoners could not swim to land','opposite')],[3],['escape','swim away','swim off']),
('CI','What does the story show about Julius?','He protected Paul, even when his soldiers wanted otherwise',[('He told everyone to stay on the broken ship','not-in-text'),('He cared more about the ship than about the people','not-in-text'),('He always let his soldiers do whatever they wanted to do','opposite')],[3,4],['save Paul','stopped','would not allow','swim','swimmers'],['CS5.3']),
('LI','Why did the islanders think at first that Paul was a murderer?','They thought the snake on his hand was his punishment',[('He told them about something bad he had done','not-in-text'),('The soldiers had told them that he had killed someone','not-in-text'),('He had thrown a snake into their warm fire','true-but-irrelevant')],[6,7],['snake','viper','creature','murderer']),
('CI','Why did the islanders change their minds about Paul?','What they expected to happen to him did not happen',[('He shook the snake off into the burning fire','one-fact'),('He had gathered sticks to help them with the fire','one-fact'),('The centurion told them that Paul was a good man','not-in-text')],[7,8,9],['not hurt','no harm','none the worse','Nothing','nothing','changed their minds','swung'],['CS5.3']),
('CI','What made the people’s kindness especially welcome to those from the ship?','They had come from the wreck into rain and cold',[('The island had a beach that was good for ships','one-fact'),('Paul’s hand was hurt and he had to be carried','not-in-text'),('The soldiers had promised to pay for the fire','not-in-text')],[2,4,5],['cold','rain','safely'],['CS5.3'])])

L5=T('w05-furnace-02','Three Men and a Furnace','narrative',['Daniel 3:1-12','Daniel 3:19-25'],
['King Nebuchadnezzar made a gold image sixty cubits high and six cubits wide and set it up on the plain of Dura','He gathered all his officials to its dedication','A herald announced that when the music played, everyone must fall down and worship it, or be thrown into a burning furnace','When the music sounded, all the peoples fell down and worshipped','Some Chaldeans told the king that Shadrach, Meshach and Abednego did not worship the image','The three would not obey, and the angry king had the furnace heated seven times hotter','They were tied up in their clothes and thrown in, and the fierce heat killed the men who took them there','The astonished king saw four men walking free and unharmed in the fire'],
'''King Nebuchadnezzar made a huge gold statue. ~1|It was sixty cubits high and six cubits wide. ~1|He set it up on a plain called Dura. ~1
Then he called all his leaders to the dedication, when the statue was first opened. ~2
A man shouted out the king’s order. ~3|"When you hear the music, bow down and worship the statue! If you do not, you will be thrown into a burning furnace." ~3
The music played. ~4|All the people bowed down. ~4
But some men went to the king. ~5|"Shadrach, Meshach and Abednego do not worship your statue," they said. ~5
The king asked the three men about it. ~6|They would not bow. ~6|The angry king had the furnace made seven times hotter. ~6
The three were tied up, with all their clothes on, and thrown in. ~7|The fire was so hot that it killed the soldiers who took them there. ~7
Then the king jumped up. ~8|He saw four men walking in the fire. ~8|They were free, and they were not hurt. ~8''',
'''King Nebuchadnezzar made an image of gold, sixty cubits high and six cubits wide, and set it up on the plain of Dura in Babylon. ~1
He summoned the governors, judges, treasurers and every other official to its dedication, and they came and stood before it. ~2
Then a herald cried aloud, "When you hear the horn, the flute, the harp and all kinds of music, you must fall down and worship the golden image. ~3|Whoever does not will be thrown into a burning fiery furnace." ~3
So when the music sounded, all the peoples fell down and worshipped. ~4
Some of the Chaldeans, however, came to the king with an accusation. ~5|"There are certain Jews you have put in charge of the province," they said, "Shadrach, Meshach and Abednego. They do not worship your golden image." ~5
The three were brought before the king and still refused. ~6|In a fury, he ordered the furnace to be heated seven times more than usual. ~6
Strong soldiers tied up the three men, still in their robes and other clothes, and threw them in. ~7|The king’s order was so urgent and the furnace so hot that the flames killed the soldiers who carried them up. ~7
All at once the king jumped up in amazement. ~8|He could see four men, not three, walking about in the fire, untied and unharmed. ~8''',
'''Picture a plain, wide and flat, and rising from it something that flashed in the sun: an image of gold, sixty cubits tall and only six across, which King Nebuchadnezzar had set up at Dura. ~1
To its dedication he called the whole machinery of his kingdom, the governors and judges, the treasurers and counsellors, and they stood before it in their ranks. ~2
A herald’s voice rang over the crowd. ~3|At the sound of horn, flute, zither, lyre, harp and pipe, every person was to fall down and worship, and anyone who did not would be thrown that same hour into a burning fiery furnace. ~3
It left no room for doubt.|The music began, and like grass before a wind, peoples and nations and languages bowed to the ground. ~4
But not quite all.|Certain Chaldeans went to the king to accuse some Jews whom he himself had placed over the affairs of the province: Shadrach, Meshach and Abednego. ~5|These men, they said, paid him no respect and would not worship the golden image. ~5
Brought face to face with the king, the three would not give way. ~6|His whole expression changed with rage, and he commanded that the furnace be heated to seven times its usual strength. ~6
Some of the mightiest men in his army bound them in their trousers, tunics and cloaks and cast them into the flames. ~7|So fierce was the heat that it took the lives of the very soldiers who lifted them to the furnace. ~7
The king, who had been so sure of what fire would do, suddenly sprang up. ~8|"Didn’t we throw three men bound into the fire?" There, walking in the midst of it, were four, loose and unharmed. ~8''',
['Narrative: Daniel 3:1-12 and 3:19-25. Verses 13-18 (the king’s questions and the three men’s answer) are summed up in one sentence, as they were Wednesday’s reading.','Narrator: “It left no room for doubt”, “Picture a plain…”, “But not quite all” and “who had been so sure of what fire would do” are comments.','Figurative: “like grass before a wind” and “the whole machinery of his kingdom”.','Sensory: “flashed in the sun”.','Units: sixty cubits by six is roughly 27 metres by 3 metres (conversion from outside Scripture).','Restraint: the soldiers’ deaths (3:22) are stated once, without detail.'],
[('CI','Why did it matter what some men told the king?','It showed the king that some had not obeyed his order',[('It told the king that the music had been played too quietly','not-in-text'),('It showed the king how tall the golden image was','true-but-irrelevant'),('It told the king that the officials had not come','opposite')],[3,4,5],['worship','bow','music'],['CS5.3']),
('LI','What does “dedication” most likely mean in this story?','A ceremony to officially open the image',[('A meal shared by the king’s soldiers','not-in-text'),('A punishment for the people who refused to bow','not-in-text'),('A lesson on how to make a gold image','not-in-text')],[2],['opened','dedication','stood before','called'],V),
('CI','What shows how powerful the king thought he was?','He made everyone bow and threatened any who refused',[('He made a statue that was only six cubits wide','one-fact'),('He asked the people what they would like to worship','opposite'),('He let every one of his officials decide whether to bow','opposite')],[1,2,3,6],['bow','worship','furnace','statue','image'],['CS6.3']),
('LI','What does the death of the soldiers tell us about the furnace?','It was far hotter than was safe for anyone',[('It was not yet hot enough to burn a person','opposite'),('The soldiers had not done as they were told','not-in-text'),('The three men had pushed the soldiers inside','not-in-text')],[6,7],['hot','heat','hotter','fierce']),
('CI','Why was the king so amazed at what he saw?','People who should have died were walking free',[('The furnace had been heated more than usual','one-fact'),('The music had started to play all over again','not-in-text'),('The three men had at last bowed to his image','opposite')],[6,7,8],['four','walking','unharmed','not hurt'],['CS5.3'])])
Q1=T('w05-quiz-saul','The Light on the Damascus Road','narrative',['Acts 9:1-19'],
['Saul was threatening the Lord’s followers and got letters from the high priest so he could bring them bound to Jerusalem','Near Damascus a light from the sky shone around him and he fell to the ground','A voice asked why Saul was persecuting him, and said, I am Jesus','Saul was told to go into the city, where he would be told what to do','The men with him stood speechless, hearing the sound but seeing no one','Saul could not see; he was led by the hand and for three days did not eat or drink','The Lord told a disciple named Ananias to go to Saul on Straight Street','Ananias was wary because of the harm Saul had done, but the Lord said he had chosen Saul','Ananias laid hands on Saul and called him brother; Saul saw again, was baptized and ate'],
'''Saul hated the followers of Jesus. ~1|He got letters from the high priest, so he could tie them up and take them to Jerusalem. ~1
Saul was nearly at Damascus. ~2|Suddenly a light from the sky flashed around him, and he fell down. ~2
A voice said, "Saul, Saul, why do you persecute me?" ~3|"Who are you, Lord?" asked Saul. ~3|"I am Jesus," said the voice. ~3|"Get up and go into the city. You will be told what to do." ~4
The men with Saul could not speak. ~5|They heard a sound but saw no one. ~5
Saul could not see. ~6|The men led him by the hand. ~6|For three days he did not eat or drink. ~6
The Lord spoke to Ananias. ~7|"Go to Straight Street and find Saul," he said. ~7
Ananias did not want to go at first. ~8|"Lord, this man has hurt your people," he said. ~8|But the Lord said, "Go. I have chosen him." ~8
Ananias put his hands on Saul and called him "Brother". ~9|At once Saul could see. He was baptized, and then he ate. ~9''',
'''Saul was still breathing threats against the followers of the Lord. ~1|He asked the high priest for letters to Damascus, so that he could bring any believers he found back to Jerusalem as prisoners. ~1
He was almost there when, without warning, a light from heaven blazed around him and he fell to the ground. ~2
Then he heard a voice. "Saul, Saul, why do you persecute me?" ~3|"Who are you, Lord?" he asked. The answer came, "I am Jesus, whom you are persecuting. ~3|Get up and go into the city, and you will be told what you must do." ~4
The men travelling with him stood speechless, for they heard the sound but could see nobody. ~5
When Saul got up and opened his eyes, he could see nothing at all. ~6|The proud hunter had to be led by the hand into Damascus, where for three days he neither ate nor drank. ~6
In the same city lived a disciple named Ananias. The Lord told him in a vision to go to Straight Street and ask for Saul. ~7
Ananias hesitated. "Lord, I have heard how much harm this man has done to your people," he said. ~8|But the Lord replied, "Go, for I have chosen him to carry my name to nations and kings." ~8
So Ananias went, laid his hands on Saul and called him "Brother Saul." ~9|Something like scales fell from Saul’s eyes. He could see again, and he was baptized and took some food. ~9''',
'''Some journeys end exactly where the traveller planned, and some do not.|Saul set out burning with anger against the disciples of the Lord. ~1|He carried letters from the high priest, which would let him drag any man or woman of "the Way" back to Jerusalem in chains. ~1
Damascus was close when a light from the sky flashed all around him, and down he went to the earth. ~2
"Saul, Saul, why do you persecute me?" said a voice. ~3|"Who are you, Lord?" The reply must have struck him harder than the fall: "I am Jesus, whom you are persecuting." ~3|"But rise, go into the city, and you will be told what you must do." ~4
His companions stood rooted and dumb, hearing the sound yet seeing no one. ~5
Saul rose, opened his eyes and found only darkness. ~6|Think how strange that must have felt.|The man who had meant to march prisoners out of Damascus was himself led into it by the hand, and for three days he took neither food nor water. ~6
Meanwhile the Lord spoke in a vision to a disciple called Ananias, sending him to the street named Straight, where Saul of Tarsus was praying. ~7
Ananias was not eager. ~8|He had heard from many people about the evil this man had done in Jerusalem, and he said so. ~8|The Lord’s answer was firm: "Go your way, for he is my chosen vessel to carry my name before nations, kings and the children of Israel." ~8
Ananias went. Laying his hands on the man he had feared, he began with two words: "Brother Saul." ~9|At once something like scales dropped from Saul’s eyes; he saw, he rose, he was baptized, and he ate and grew strong again. ~9''',
['Narrative: Acts 9:1-19 in the order of the verses.','Narrator: “Some journeys end…”, “The proud hunter”, “The man who had meant to march prisoners out…” and “the man he had feared” are comments.','Hedged: “The reply must have struck him harder than the fall”.','Added wording: “in chains” and “drag” for “bring them bound” (9:2).','Depicting Jesus: only a voice and a light, as in the verses.','Note: Acts 9:7 and 22:9 differ on what the companions heard; only 9:7 is used here.'],
[('R','Why did Saul want letters from the high priest?','So he could take believers to Jerusalem as prisoners',[('So he could buy a house in the city of Damascus','word-match'),('So he could ask the high priest to travel with him','word-match'),('So he could tell the believers they were welcome','opposite')],[1],['Jerusalem','prisoners','tie them up','chains']),
('LI','What does “persecute” most likely mean?','Treat people cruelly because of what they believe',[('Follow someone very closely in order to learn from them','opposite'),('Send letters to people who live a long way away','word-match'),('Help people find their way when they are lost','opposite')],[1,3],['persecute','hated','threats','anger'],V),
('LI','Why did Saul need to be led by the hand?','He could not see the way',[('He had badly hurt his feet','not-in-text'),('He did not want to go','not-in-text'),('He was too weak to eat','true-but-irrelevant')],[6],['could not see','see nothing','darkness','led']),
('CI','Why was Ananias unwilling at first to visit Saul?','He knew Saul had hurt the Lord’s people',[('He did not know where Straight Street was','not-in-text'),('He had already heard that Saul could no longer see','true-but-irrelevant'),('He was too busy praying to leave his house','not-in-text')],[1,7,8],['hurt your people','harm','evil','hesitated','not eager'],['CS5.3']),
('CI','How was Saul’s arrival in Damascus different from what he had planned?','He came needing help instead of taking prisoners',[('He came with more men than he had set out with','not-in-text'),('He came after dark because of the bright light','one-fact'),('He went straight back to Jerusalem with letters','opposite')],[1,2,6],['Jerusalem','prisoners','led'],['CS5.3'])])

Q2=T('w05-quiz-chariot','Philip and the Chariot','narrative',['Acts 8:26-40'],
['An angel of the Lord told Philip to go south to the desert road from Jerusalem to Gaza','A man from Ethiopia, an important officer in charge of the queen’s treasure, was going home after worshipping in Jerusalem','He was sitting in his chariot reading the prophet Isaiah','The Spirit told Philip to go near, and Philip ran and asked if he understood what he was reading','The man said he could not unless someone explained it, and invited Philip to sit with him','He asked who the prophet was speaking about, and Philip began with that Scripture and told him about Jesus','They came to water, the man asked to be baptized, and Philip baptized him','The Spirit took Philip away, and the man went on his way full of joy'],
'''An angel told Philip to go south. ~1|He was to walk on the desert road from Jerusalem to Gaza. ~1
On that road was a man from Ethiopia. ~2|He looked after all the queen’s money. ~2|He was going home after worshipping God in Jerusalem. ~2
The man sat in his chariot. ~3|He was reading the book of Isaiah. ~3
God’s Spirit told Philip to go up to the chariot. ~4|Philip ran to it. ~4|"Do you understand what you are reading?" he asked. ~4
"How can I, unless someone explains it?" said the man. ~5|He asked Philip to climb up and sit with him. ~5
The words were about one who was led like a sheep.|"Who is the prophet talking about?" asked the man. ~6|So Philip began with those words and told him about Jesus. ~6
Soon they came to some water. ~7|"Look, water!" said the man. "Can I be baptized?" ~7|They both went down into the water, and Philip baptized him. ~7
When they came up, the Spirit took Philip away. ~8|The man went on his way full of joy. ~8''',
'''An angel of the Lord told Philip to get up and go south, to the desert road that runs from Jerusalem down to Gaza. ~1
Travelling on that road was a man from Ethiopia, an important official who was in charge of all the treasure of the queen. ~2|He had been to Jerusalem to worship and was now on his way home. ~2
As his chariot rolled along, he sat reading aloud from the prophet Isaiah. ~3
"Go up and join that chariot," the Spirit said. ~4|Philip ran over, heard what the man was reading, and asked, "Do you understand it?" ~4
"How can I," the man replied, "unless someone explains it to me?" Then he begged Philip to climb up beside him. ~5
The passage told of one who was led like a sheep and stayed as silent as a lamb.|"Tell me," said the official, "is the prophet talking about himself, or about someone else?" ~6|Philip started from those very words and told him the good news about Jesus. ~6
Further along the road they came to some water. ~7|"Look, here is water!" said the man. "What stops me from being baptized?" ~7|He ordered the chariot to halt, they both went down into the water, and Philip baptized him. ~7
As they came up, the Spirit of the Lord took Philip away, and the official did not see him again. ~8|Yet he carried on along his road rejoicing. ~8''',
'''It was an odd instruction to give a busy preacher: leave, go south, and walk a desert road.|Yet the angel of the Lord told Philip to take the way from Jerusalem to Gaza, and Philip got up and went. ~1
Along that lonely road came a chariot, and in it a man from Ethiopia, a high official of Candace the queen, trusted with all her treasure. ~2|He had travelled to Jerusalem to worship, and now he was going home. ~2
He was not dozing on the journey, nor gazing idly at the dry country sliding past; he was reading the prophet Isaiah. ~3
"Go near," said the Spirit, "and join yourself to this chariot." ~4|Philip ran, caught the sound of familiar words, and asked, "Do you understand what you are reading?" ~4
The great man made no show of knowing. ~5|"How can I," he said, "unless someone explains it to me?" and he urged Philip to come up and sit with him. ~5
The words before them spoke of one led like a sheep to the slaughter, silent as a lamb before its shearer.|The official wanted to know whether the prophet meant himself or some other person. ~6|It was the very question a good teacher hopes to hear.|Then Philip opened his mouth and, starting from that very Scripture, told him about Jesus. ~6
The wheels rolled on until water came into sight. ~7|"Here is water," said the Ethiopian. "What is keeping me from being baptized?" ~7|At his command the chariot stood still, both men went down into the water, and Philip baptized him. ~7
No sooner had they come up than the Spirit of the Lord caught Philip away. ~8|One might expect the man to be dismayed at losing his teacher so suddenly, but he went on his way rejoicing. ~8''',
['Narrative: Acts 8:26-39 in the order of the verses (verse 40, about Azotus and Caesarea, is left out).','Narrator: “It was an odd instruction…”, “It was the very question a good teacher hopes to hear”, “He was not dozing”, “The great man made no show of knowing” and “One might expect the man to be dismayed” are comments.','Added wording: “lonely” road; “a busy preacher” draws on 8:4-13; “familiar words” is the writer’s comment.','Textual variant: Acts 8:37 (the man’s confession of faith) is missing from many early manuscripts and left out by the World English Bible main text. It is not used here.','Note: Isaiah 53:7-8 is quoted in 8:32-33; it is summed up in new words.'],
[('R','What was the Ethiopian’s job?','He was in charge of the queen’s treasure',[('He was the driver of the queen’s chariot','word-match'),('He was a teacher of the book of the prophet Isaiah','word-match'),('He was a guard on the road to Gaza','word-match')],[2],['queen’s money','treasure']),
('LI','Why did the man invite Philip to sit with him?','He wanted help to understand what he read',[('He wanted someone to drive the chariot for him','not-in-text'),('He could see that Philip was tired from running','not-in-text'),('He had found out that Philip was also going to Ethiopia','not-in-text')],[4,5],['understand','explains']),
('CI','What shows that the man truly wanted to learn about God?','He had gone to worship, was reading, and asked questions',[('He was a rich official who travelled in his own chariot','one-fact'),('He was on the desert road that leads down to Gaza','one-fact'),('He let Philip run beside him without speaking','opposite')],[2,3,5,6],['worship','reading','explains','Who is','prophet'],['CS5.3']),
('CI','How can we tell that the man believed what Philip told him?','He asked to be baptized and went on with joy',[('He stopped reading and put the book away','not-in-text'),('He sent Philip back to Jerusalem by chariot','not-in-text'),('He asked who the prophet was talking about','one-fact')],[6,7,8],['baptized','joy','rejoicing'],['CS5.3']),
('I&I','What is the main idea of this story?','God led Philip to someone who was ready to learn',[('Chariots were a good way to travel long roads','one-fact'),('People should read aloud when they travel','one-fact'),('Important officials do not need any help','opposite')],[1,4,5,7],['angel','Spirit','understand','explains'])])

Q3=T('w05-quiz-gate','At the Beautiful Gate','narrative',['Acts 3:1-10'],
['Peter and John were going up to the temple at the hour of prayer, the ninth hour','A man who had been lame from birth was carried and laid daily at the temple gate called Beautiful to beg','He asked Peter and John for gifts','Peter looked at him and said, Look at us, and the man expected to receive something','Peter said he had no silver or gold but gave what he had: in the name of Jesus, get up and walk','Peter took him by the right hand and raised him, and at once his feet and ankles became strong','He leapt up, walked and went into the temple walking, leaping and praising God','The people recognised him as the beggar and were filled with wonder and amazement'],
'''Peter and John went up to the temple. ~1|It was the time for prayer, about three in the afternoon. ~1
A man sat at the gate called Beautiful. ~2|He was lame: he had never been able to walk. ~2|Every day people carried him there so he could beg. ~2
He asked Peter and John for money. ~3
Peter looked at him. ~4|"Look at us," he said. ~4|The man looked up. He hoped to get something. ~4
"I have no silver or gold," said Peter. ~5|"But I will give you what I have. In the name of Jesus Christ of Nazareth, get up and walk!" ~5
Peter took him by the right hand and helped him up. ~6|At once his feet and ankles became strong. ~6
The man jumped up and began to walk. ~7|He went into the temple with them, walking and leaping and praising God. ~7
All the people saw him. ~8|They knew he was the man who used to beg at the gate. ~8|They were amazed. ~8''',
'''One afternoon, at the hour of prayer, Peter and John were going up to the temple. ~1
At the gate called Beautiful there was a man who had been lame since he was born. ~2|Each day he was carried there and set down, so that he could beg from the people going in. ~2
When he saw Peter and John about to enter, he asked them for a gift. ~3
Peter fixed his eyes on the man and said, "Look at us." ~4|The man gave them his full attention, expecting to be handed something. ~4
"Silver and gold I do not have," said Peter, "but what I have I give you. ~5|In the name of Jesus Christ of Nazareth, get up and walk!" ~5
Then he took him by the right hand and pulled him up, and immediately strength came into the man’s feet and ankles. ~6
He did not simply stand. He sprang up, began to walk, and went with them into the temple, walking, leaping and praising God. ~7
The people saw him and recognised him as the very man who used to sit begging at the Beautiful Gate, and they were filled with wonder and amazement. ~8''',
'''Picture a gate so fine that people called it Beautiful, and on the ground beside it, someone whom most of the crowd had long since stopped noticing. ~2|Toward that gate, at the ninth hour, the hour of prayer, came Peter and John. ~1
The man there had been lame from the day of his birth. ~2|Day after day others carried him to the spot and laid him down to ask for gifts from those going in to worship. ~2|He could watch feet walk past him all day, while his own had never taken a step. ~2
So he did what he always did: as the two were about to pass inside, he begged them for something. ~3
Peter did not hurry by. He looked straight at him and said, "Look at us." ~4|Up came the man’s eyes, full of expectation, for surely a coin was coming. ~4
"I have no silver or gold," said Peter. ~5|The man’s heart may have sunk, but Peter had not finished: "What I have, that I give you. In the name of Jesus Christ of Nazareth, get up and walk!" ~5
He gripped the man by the right hand and raised him, and at once feet and ankles that had never carried him received their strength. ~6
No careful first steps for him. He leapt up, stood, walked, and passed with them into the temple, walking and leaping and praising God as he went. ~7
Such a sight could hardly be missed in a temple full of people at prayer time.|Those who had seen him sitting there day after day knew him at once. ~8|The beggar from the Beautiful Gate was on his feet, and they were filled with wonder and amazement. ~8''',
['Narrative: Acts 3:1-10 in the order of the verses.','Narrator: “Picture a gate…”, “someone whom most of the crowd had long since stopped noticing” and “He could watch feet walk past him all day” (not stated), “He did not simply stand” and “No careful first steps for him” are comments.','Hedged: “The man’s heart may have sunk” and “surely a coin was coming”.','Units: the ninth hour is about three in the afternoon (conversion, counting from about six in the morning).','Level A says “money” for “gifts for the needy”.'],
[('R','Where was the lame man laid each day?','At the temple gate called Beautiful',[('Inside the temple, beside the altar','word-match'),('On the road where Peter lived','not-in-text'),('At the city gate, next to a market','word-match')],[2],['Beautiful','spot']),
('LI','What does “lame” mean in this story?','Not able to walk properly',[('Not able to see clearly','not-in-text'),('Not able to hear sounds','not-in-text'),('Not able to speak at all','opposite')],[2,6],['never been able to walk','lame','strong','strength'],V),
('LI','Why did the man look up at Peter and John?','He thought they were about to give him something',[('He had seen them heal many people at the gate','not-in-text'),('He knew that they were friends from long ago','not-in-text'),('He wanted them to carry him into the temple','not-in-text')],[3,4],['hoped to get','expecting','expectation','coin']),
('CI','Why were the people so amazed?','They knew he had not been able to walk before',[('They heard a man praising God in the temple','one-fact'),('They saw Peter and John going up to pray','one-fact'),('They had never seen anyone beg at that gate','opposite')],[2,6,7,8],['never been able to walk','lame','beg','begging','amazed','amazement'],['CS5.3']),
('C&E','Why does the writer describe the man as “walking and leaping and praising God”?','To show how complete the healing and his joy were',[('To show that he was still finding it hard to walk','opposite'),('To show that he was upset about receiving no money','wrong-tone'),('To show that the temple was a very crowded and noisy place','not-in-text')],[7],['leaping','praising','jumped'],['TF5.3'])])

Q4=T('w05-quiz-roof','Through the Roof','narrative',['Mark 2:1-12'],
['Jesus was at a house in Capernaum and so many gathered that there was no room, even at the door','Four people carried a paralysed man to him','Unable to get near because of the crowd, they opened the roof and let the man’s mat down','Seeing their faith, Jesus told the man his sins were forgiven','Some scribes thought in their hearts that only God can forgive sins and that Jesus was speaking against God','Jesus knew their thoughts and asked which was easier to say','To show he had authority to forgive sins, Jesus told the man to get up, take his mat and go home','The man got up at once and walked out in front of them all, and they were amazed and praised God'],
'''Jesus was in a house in the town of Capernaum. ~1|So many people came that there was no room, not even at the door. ~1
Four people came carrying a man who could not move his legs. ~2
They could not get near Jesus because of the crowd. ~3|So they made a hole in the roof. ~3|Then they let the man down on his mat. ~3
Jesus saw their faith. ~4|"Son, your sins are forgiven," he said. ~4
Some teachers of the law were sitting there. ~5|They thought, "Only God can forgive sins. He should not say that!" ~5
Jesus knew what they were thinking. ~6|"Which is easier to say," he asked, "your sins are forgiven, or get up and walk?" ~6
"I will show you that the Son of Man has the right to forgive sins," said Jesus. ~7|Then he said to the man, "Get up, pick up your mat and go home." ~7
The man got up at once. ~8|He picked up his mat and walked out in front of everyone. ~8|They were all amazed and praised God. ~8''',
'''Word spread that Jesus was at home in Capernaum, and so many people crowded in that there was no space left, not even around the door. ~1
Four people arrived, carrying a paralysed man. ~2
They could not push through the crowd, but they did not turn back. ~3|They broke open the roof above Jesus and lowered the mat with the man lying on it. ~3
When Jesus saw their faith, he said to the man, "Son, your sins are forgiven you." ~4
Some scribes, teachers of the law, were sitting nearby. ~5|They said nothing aloud, but in their hearts they asked, "Why does this man speak like this? Who can forgive sins but God alone?" ~5
Jesus knew at once what they were thinking. ~6|"Which is easier," he asked, "to say ‘Your sins are forgiven’, or to say ‘Get up, take your mat and walk’?" ~6
"But so that you may know that the Son of Man has authority on earth to forgive sins," he said, turning to the man, "I tell you, get up, take your mat and go home." ~7
The man stood up, picked up his mat straight away and walked out in front of them all. ~8|Everyone was astonished, and they praised God, saying they had never seen anything like it. ~8''',
'''There are some crowds that nothing will get through, at least not by the door.|Jesus was in a house at Capernaum, and the news had packed it so tightly that even the doorway was jammed. ~1
Up the street came four people bearing a man who was paralysed, his mat slung between them and his hopes, we may guess, riding with him. ~2
Anyone might have gone home. ~3|But these four were not the going-home kind.|Instead, finding no way in, they opened up the roof over the place where Jesus was, and down through the gap, mat and all, came their friend. ~3
Jesus looked, and what he saw was faith. ~4|Yet his first words were not about legs at all: "Son, your sins are forgiven you." ~4
Certain scribes sitting there bristled, though not a word passed their lips. ~5|"Why does this man speak blasphemy?" they reasoned in their hearts. "Who can forgive sins but God alone?" ~5
It was a silent quarrel, or so they thought.|Jesus perceived it in his spirit and answered the question they had not asked aloud. ~6|Which, he said, was easier: to tell the paralysed man that his sins were forgiven, or to tell him to rise, take up his bed and walk? ~6
Anybody can say words that no one is able to check.|So that they might know the Son of Man has authority on earth to forgive sins, he gave a command whose result everyone could see: "Arise, take up your mat and go to your house." ~7
At once the man rose, took up the very mat that had carried him, and walked out before them all. ~8|Amazement swept the room, and they glorified God: "We never saw anything like this!" ~8''',
['Narrative: Mark 2:1-12 in the order of the verses.','Narrator: “There are some crowds…”, “Anyone might have gone home”, “Yet his first words were not about legs at all”, “Anybody can say words that no one is able to check” and “the very mat that had carried him” are comments.','Added wording: “their friend”: the verses do not say the four were his friends (used in Level C only).','Sensory: “bristled” is a reading of their reaction.','Depicting Jesus: by his words and actions only.'],
[('LI','Why did the man need to be carried to Jesus?','He could not walk there on his own',[('He was too shy to walk into a large crowd','not-in-text'),('He did not want to meet Jesus at all','not-in-text'),('He had fallen asleep on his soft mat','not-in-text')],[2,3],['carrying','bearing','could not move','paralysed'],V),
('LI','Why did the four make a hole in the roof?','The crowd stopped them getting in by the door',[('The house had no door for people to use','opposite'),('Jesus asked them to come in from above','not-in-text'),('The man wanted to look down on the crowd','not-in-text')],[1,3],['crowd','no room','no space','doorway','roof']),
('CI','What do the actions of the four people show about them?','They were determined to get the man to Jesus',[('They wanted to damage the house of a stranger','not-in-text'),('They were strong enough to carry a mat','one-fact'),('They gave up when they saw how many had come','opposite')],[1,2,3,4],['roof','faith','crowd'],['CS5.3']),
('CI','Why did Jesus tell the man to get up and walk?','So they could see he had the right to forgive',[('To make sure the man did not block the doorway','not-in-text'),('To show that the roof would soon need mending','not-in-text'),('To agree with them that only words were needed','opposite')],[5,6,7,8],['forgive sins','authority','right','got up','stood up','rose'],['CS5.3']),
('I&I','What is this story mainly showing about Jesus?','He has authority to forgive as well as to heal',[('He liked to teach inside very crowded houses','one-fact'),('He would only help people who asked him out loud','not-in-text'),('He agreed with the teachers about who he was','opposite')],[4,6,7,8],['forgiven','forgive','walk','walked'])])
# --- write, validate, review page ------------------------------------------------------
traps={'word-match','one-fact','opposite','true-but-irrelevant','wrong-tone','not-in-text','too-extreme'}
days={'d1':[L1],'d2':[L2],'d3':[L3],'d4':[L4],'d5':[L5],'quiz':[Q1,Q2,Q3,Q4]}
errors=[];warn=[];page=['<!doctype html><meta charset="utf-8"><title>Week 5 review</title><body style="font:18px/1.6 system-ui;max-width:44rem;margin:auto">']
for k,ts in days.items():
    json.dump(ts,open(f'../content/w05-{k}.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
    for t in ts:
        for l,(lo,hi) in {'A':(110,180),'B':(190,300),'C':(280,450)}.items():
            S=[s for p in t['levels'][l] for s in p]; n=sum(len(s['text'].replace('**','').split()) for s in S)
            print(t['id'],l,n)
            if not lo<=n<=hi: errors.append(f"{t['id']} {l}: {n} words")
            for f in t['anchorFacts']:
                if not any(f in s['facts'] for s in S): errors.append(f"{t['id']} {l}: missing {f}")
            page.append(f"<h2>{html.escape(t['title'])} ({l})</h2>"+''.join('<p>'+' '.join(f"<sup>{s['id'][1:]}</sup>{html.escape(s['text'])}" for s in p)+'</p>' for p in t['levels'][l]))
        page.append('<ul>'+''.join(f'<li>{html.escape(x)}</li>' for x in t['ledger'])+'</ul><h3>Questions</h3><ol>'+''.join(f"<li>{html.escape(q['stem'])}<br>"+' · '.join(('<b>✔ ' if o.get('correct') else '')+html.escape(o['text'])+('</b>' if o.get('correct') else '') for o in q['options'])+'</li>' for q in t['questions'])+'</ol><p>Checked against Scripture by: ________ on ______</p>')
        for q in t['questions']:
            o=q['options']
            if len(o)!=4 or sum(bool(x.get('correct')) for x in o)!=1 or any(not x.get('correct') and x.get('trap') not in traps for x in o): errors.append(q['id']+': bad options')
            for l in 'ABC':
                ids={s['id'] for p in t['levels'][l] for s in p}; sp=q['evidence'].get(l,{}).get('spans')
                if not sp or any(x['sentence'] not in ids for x in sp): errors.append(f"{q['id']} {l}: no evidence")
                elif not q['evidence'][l]['clues']: warn.append(f"{q['id']} {l}: no clue word")
open('../review-week5.html','w',encoding='utf8').write(''.join(page))
from collections import Counter
qq=[q for t in (Q1,Q2,Q3,Q4) for q in t['questions']]; allq=[q for ts in days.values() for t in ts for q in t['questions']]
print('quiz mix',Counter(q['type'] for q in qq),len(qq),'vocab',sum('V5.1' in q['strands'] for q in qq))
print('answer keys',Counter(o['key'] for q in allq for o in q['options'] if o.get('correct')))
longest=[q['id'] for q in allq if all(len(next(o['text'] for o in q['options'] if o.get('correct')))>len(o['text']) for o in q['options'] if not o.get('correct'))]
print('correct answer is the longest in',len(longest),'of',len(allq))
print('\n'.join(warn))
print('\n'.join(errors) or 'Validator passed')
raise SystemExit(bool(errors))
