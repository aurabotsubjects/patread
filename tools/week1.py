# Sentences split by "|"; a trailing number list tags anchor facts, e.g. ~1,2
import json,random,re,glob,html
def T(id,title,scr,facts,A,B,C,ledger,qs,strand):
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
    for i,(ty,stem,right,wrong,f,clues) in enumerate(qs,1):
        opts=[{'text':right,'correct':True}]+[{'text':a,'trap':b} for a,b in wrong]
        random.Random(f'{id}{i}').shuffle(opts)
        for k,o in zip('ABCD',opts): o['key']=k
        ev={}
        for l in 'ABC':
            hit=[s for p in lv[l] for s in p if {f'F{x}' for x in f}&set(s['facts'])]
            ev[l]={'spans':[{'sentence':s['id'],'from':0,'to':-1} for s in hit],
                   'clues':[c for c in clues if any(c in s['text'] for s in hit)]}
        out.append({'id':f'{id}-q{i:02}','passage':id,'type':ty,'strands':[strand],'stem':stem,'options':opts,'evidence':ev,'levelsAvailable':list('ABC')})
    return {'id':id,'title':title,'genre':'narrative','scripture':[scr],'headings':None,'week':1,'reviewed':None,
      'anchorFacts':{f'F{i}':x for i,x in enumerate(facts,1)},'levels':lv,'ledger':ledger,'questions':out}

J=T('w01-jericho-01','Seven Days at Jericho','Joshua 6:1-20',
['Jericho was shut up tight','God told Joshua he had given him the city','Seven priests with ram’s horn trumpets went before the ark','For six days they marched round once a day','The people were told to keep silent','On the seventh day they marched round seven times','Rahab and her household were to be spared','The people shouted and the wall fell flat'],
'''The gates of Jericho were shut tight. ~1|No one went out, and no one came in. ~1|But the Lord spoke to Joshua. ~2|"I have given Jericho into your hand," he said. ~2
Seven priests took trumpets made from rams' horns. ~3|They walked in front of the ark of the Lord. ~3|Soldiers marched too.|Joshua told the people not to shout or say a word until he told them. ~5
On the first day they marched around the city once. ~4|Then they went back to camp. ~4|They did this for six days. ~4
On the seventh day they got up at dawn.|This time they marched around seven times. ~6|The priests blew their trumpets.|Joshua cried, "Shout! The Lord has given you the city!" ~2
He told them to keep Rahab safe, with everyone in her house. ~7
The people gave a great shout. ~8|And the wall fell down flat! ~8''',
'''If you had stood outside Jericho that week, you would have seen great gates shut fast. ~1|Because of the Israelites, nobody went out and nobody came in. ~1
Then the Lord said to Joshua, "See, I have given Jericho into your hand." ~2|The plan that followed was a strange one.
Seven priests were to carry seven trumpets of rams' horns in front of the ark. ~3|Armed men marched ahead of them, and a rear guard followed behind.|As for the people, Joshua gave a firm order: no shouting, not one word, until he said so. ~5
On the first day they circled the city once, with the horns blowing, and returned to camp for the night. ~4|They did the same on the second day, and on every day up to the sixth. ~4|Imagine how hard it must have been to stay quiet!
On the seventh day they rose at daybreak and went round the city seven times. ~6|On the seventh time, as the priests blew the trumpets, Joshua called out, "Shout, for the Lord has given you the city!" ~2|Rahab, who had hidden his messengers, was to be spared with all who were in her house. ~7
So the people shouted with a great shout, and the wall fell down flat. ~8|Every man went straight up into the city.''',
'''A locked gate can say a great deal without speaking, and the gates of Jericho, barred against the Israelites so that no one could leave or enter, said, "You shall not pass." ~1
But the Lord had already said something else to Joshua: "See, I have given Jericho into your hand, with its king and its mighty warriors." ~2|Notice that he spoke as though the matter were settled before a single foot had moved.
What followed was surely one of the oddest battle plans ever heard.|Seven priests, each bearing a trumpet made from a ram's horn, were to walk before the ark of the Lord. ~3|Armed men led the way, a rear guard came after, and the horns sounded as they went.|The people, however, were commanded to hold their tongues: they must not shout, or let their voices be heard, until the day Joshua told them to. ~5
So round the city they went, just once, and then back to the camp to sleep. ~4|The next morning they did it again, and so it continued for six days, while the walls stood as solid as ever. ~4|Perhaps some wondered what good all this walking could do.
The seventh day began at dawn and did not follow the pattern, for now they marched around the city seven times. ~6|At the seventh circuit the priests blew, and Joshua at last released the silence: "Shout! For the Lord has given you the city." ~2
He reminded them that Rahab and all who were with her in her house must live, because she had hidden the messengers. ~7|He warned them, too, to take nothing that had been set apart, and said that the silver, gold, bronze and iron belonged in the Lord's treasury.
Then the people shouted, the trumpets sounded, and the great wall, which had seemed so certain of itself, fell down flat. ~8|Up went the Israelites, every man straight ahead, into the city.''',
['Narrator: remarks to the reader and about locked gates, odd plans and certain walls.','Hedged: "it must have been hard", "perhaps some wondered". The text reports no feelings here.','"Great gates" and "solid as ever" are sensory detail.'],
[('R','What was Jericho like when the story begins?','Nobody could get in or out',[('Its gates stood wide open','opposite'),('Its wall had already fallen','not-in-text'),('Its people went out to fight','not-in-text')],[1],['shut','barred']),
('R','Who walked in front of the ark?','Priests carrying horns',[('Rahab and her family','true-but-irrelevant'),('The king of Jericho','not-in-text'),('Children playing drums','not-in-text')],[3],['priests','Priests']),
('R','How often did they circle the city on the first day?','One time',[('Six times','word-match'),('Seven times','true-but-irrelevant'),('Ten times','not-in-text')],[4],['once']),
('R','Which woman was to be kept safe?','Rahab',[('Ruth','not-in-text'),('Sarah','not-in-text'),('Miriam','not-in-text')],[7],['Rahab']),
('LI','Why was the camp’s march so quiet before the last day?','Joshua had ordered the people not to shout',[('The priests had lost their horns','not-in-text'),('The people were fast asleep','word-match'),('The king had ordered silence','not-in-text')],[5],['shout','quiet','word']),
('LI','What did Joshua mean by "has given you the city"?','Victory was certain because of God',[('The king had handed over a gift','word-match'),('The people had bought Jericho','not-in-text'),('The soldiers could now go home','opposite')],[2],['given'])],'TD1')

D=T('w01-goliath-02','David Steps Forward','1 Samuel 17:32-40',
['David offered to fight','Saul said David was only a youth','David kept his father’s sheep','He rescued lambs from a lion and a bear','David trusted the Lord to save him','Saul dressed him in his armour','David could not move well and took it off','He chose five smooth stones and took his sling'],
'''David spoke to King Saul.|"No one should be afraid," he said. ~1|"I will go and fight this Philistine." ~1
"You are not able to," said Saul. ~2|"You are only a youth. He has been a fighter since he was young." ~2
"I look after my father's sheep," said David. ~3|"A lion came, and so did a bear. They took lambs. ~4|I went after them and rescued the lambs. ~4|The Lord saved me then, and he will save me now." ~5
Saul said, "Go, and the Lord be with you."
He dressed David in his own armour. ~6|He put a bronze helmet on his head. ~6|David tried to walk.|But he was unused to it all. ~7|So he took it off. ~7
He picked up his staff.|He chose five smooth stones from the stream. ~8|With his sling in his hand, he went to meet the giant. ~8''',
'''While an army trembled, a shepherd spoke up.|"Let no one lose heart because of this Philistine," David told the king. "Your servant will go and fight him." ~1
Saul shook his head.|"You are not able to go against him," he said. "You are just a youth, and he has been a warrior since his youth." ~2
But David was not put off.|"Your servant has been keeping his father's sheep," he replied. ~3|"When a lion or a bear came and carried off a lamb, I went after it, struck it and rescued the lamb from its mouth. ~4|The Lord who saved me from the paw of the lion and the bear will save me from this Philistine." ~5
"Go," said Saul at last, "and the Lord be with you."
Then the king dressed David in his own tunic, set a bronze helmet on his head and put a coat of armour on him. ~6|David fastened on a sword and tried to walk, but he was unused to such things. ~7|"I cannot go in these," he said, and he took them off. ~7
Instead he took his staff in his hand, chose five smooth stones from the stream and dropped them into his shepherd's bag. ~8|Then, sling in hand and quite unafraid, he walked toward the Philistine. ~8''',
'''Help sometimes arrives looking nothing like help.|In a camp full of grown soldiers, it was a young shepherd who told the king, "Let no one's heart fail; your servant will go and fight this Philistine." ~1
Saul's answer was sensible, as answers go.|"You are not able," he said, "for you are only a youth, while he has been a man of war from his youth." ~2
David did not argue about his age.|Instead he told the king what had happened out in the lonely places, where he kept his father's sheep. ~3|Whenever a lion or a bear seized a lamb from the flock, he had gone after it, struck it down and rescued the lamb from its jaws; and if the beast turned on him, he caught it by the hair and killed it. ~4|"The Lord who delivered me from the paw of the lion and the bear," he said, "will deliver me from the hand of this Philistine." ~5|You will notice that he spoke less of his own strength than of the Lord's faithfulness.
"Go," said Saul, "and the Lord be with you."
The king then did what seemed wise and clothed David in his own royal tunic, a bronze helmet and a coat of armour. ~6|David strapped the sword over it all and attempted to walk, but the whole outfit was unfamiliar, and he was unused to moving inside it. ~7|So he took it off, saying that he could not go in things he had never tested. ~7
What he carried instead was almost laughably simple: his staff, his sling, and five smooth stones that he picked from the stream and placed in his shepherd's pouch. ~8|And so, unarmoured and unafraid, he went fearlessly out to meet the giant. ~8''',
['Narrator: opening remarks and comments on Saul’s answer and David’s words.','"Trembled", "lonely places", "unafraid" and "fearlessly" are description or inference, not stated in these verses.','Speech is closely paraphrased from the passage.'],
[('R','What job did David do for his father?','He looked after sheep',[('He made bronze helmets','not-in-text'),('He led the king’s army','not-in-text'),('He hunted for lions','word-match')],[3],['sheep']),
('R','What did David pick up from the stream?','Smooth stones',[('A sharp sword','true-but-irrelevant'),('A lost lamb','word-match'),('A bronze helmet','true-but-irrelevant')],[8],['stones']),
('LI','In this story, what does "rescued" mean?','Saved from danger',[('Chased far away','one-fact'),('Counted again','not-in-text'),('Left behind','opposite')],[4],['rescued']),
('LI','David was "unused" to the armour. What does that mean?','He was not accustomed to it',[('He had worn it very often','opposite'),('He had never been given it','not-in-text'),('He could find no use for stones','word-match')],[7],['unused']),
('LI','Saul said David was "not able". What did he think?','David could not win the fight',[('David would not obey him','not-in-text'),('David was ready to fight','opposite'),('David could not keep sheep','word-match')],[2],['not able'])],'V5.1')


A3="""Each morning, the army of Israel marched round the city of Jericho.~1 | They went round the wall one time, and no more.~1 | Seven priests walked in front of the ark of God.~2 | Each priest blew a trumpet made from a ram’s horn.~2 | Then everyone went back to camp.~1 | It was the same on the second day, and the third, all the way to the sixth day.~1
The seventh day was different.~3 | Everyone got up at dawn.~6 | That day, they marched round the city seven times.~3
At last, the priests blew one long blast.~4 | Joshua called out, “Shout! The Lord has given you the city!”~4 | The people shouted as loudly as they could.~4 | And the great wall fell down flat!~5"""
B3="""For six days, the army of Israel marched round Jericho once a day.~1 | Seven priests led the way, blowing trumpets made from ram’s horns, and the ark of God followed them.~2 | Apart from the trumpets, the only sound must have been the tramp of marching feet.~ | When the circle was complete, the army went back to camp.~1 | The next morning, they did exactly the same thing again.~1 | It was a strange way to take a city, and the people of Jericho must have watched it with wonder.~ | Day after day, the plan stayed exactly the same.~
The seventh day began at dawn.~6 | The people rose and set out on the march as usual.~6 | Nothing about the morning looked different at first.~ | Only the number of circles would change.~ | But this time they did not stop after one circle.~3 | Round the city they went, and round again, seven times in all.~3
Then the priests gave one long blast on their trumpets.~4 | For a moment, the trumpet note hung in the air.~ | “Shout!” Joshua cried. “The Lord has given you the city!”~4 | The whole army roared, and the sound rolled against the great wall.~4 | The wall fell down flat, and the people went straight in.~5"""
C3="""It must have looked like the strangest siege in history.~ | For six days, the army of Israel marched round the walls of Jericho exactly once each day, and then it marched home again to camp.~1 | At the front walked seven priests, blowing trumpets made from the horns of rams, with the ark of God following behind them.~2 | If you had stood on that wall, you might have wondered when the attack would begin.~ | Nothing happened, and the next morning it all happened again.~1 | Day after day, the plan never changed: one circle, the trumpets, and home again.~1 | Perhaps the soldiers counted each circuit under their breath as they walked.~
The seventh day began differently, though not at first.~3,6 | Joshua’s people rose at dawn and began the same march.~6 | On the other days, the march had ended with a single circle, but that morning it was only the beginning.~3 | This time, however, there was no turning back to camp after one circle.~3 | Round the city they went, and round again, until they had circled it seven times.~3 | Seven priests, seven trumpets, seven circuits: the number kept coming back like a drumbeat.~ | No one in Jericho could have guessed what the last circuit would bring.~
Then the priests gave one long blast, and the whole valley seemed to hold its breath.~4 | For a moment, after the last trumpet note died away, nothing at all happened.~ | “Shout!” Joshua called. “For the Lord has given you the city!”~4 | Imagine the noise of thousands of voices rising all at once.~ | The army’s roar crashed against the stone, and the wall of Jericho fell down flat.~4,5 | Where it had stood there was only a way in, and every man went straight ahead into the city.~5"""
X=T('w01-jericho-02','How Jericho Fell: Day by Day','Joshua 6:3-5, 12-16, 20',['The army marched round the city once a day for six days','Seven priests carried ram’s horn trumpets before the ark','On the seventh day they marched round seven times','At the long trumpet blast the people shouted','The wall fell down flat','The seventh day began at dawn'],A3,B3,C3,
['Narrator and hedged: “must have looked like the strangest siege”, “must have been the tramp of marching feet”, “you might have wondered”, “no one could have guessed”. The text reports none of these thoughts.','Sensory: “the whole valley seemed to hold its breath” is atmosphere only.','Narrator: “like a drumbeat” comments on the repeated sevens.','Diagram: a spiral drawn to show seven days; it is a teaching picture, not a map of the city.'],
[('R','How many times did the army march round Jericho each day for the first six days?','Once',[('Seven times','one-fact'),('Twice','not-in-text'),('Not at all','opposite')],[1],['one time','once']),
('R','Who walked in front of the ark?','Seven priests with trumpets',[('The whole army','one-fact'),('Joshua alone','not-in-text'),('Seven soldiers with spears','not-in-text')],[2],['priests','Seven','seven']),
('R','What was different on the seventh day?','They marched round the city seven times',[('They marched round once','opposite'),('They stayed in camp','not-in-text'),('They marched at night','not-in-text')],[3],['seven times','seven']),
('R','What did the people do when the priests blew the long blast?','They shouted',[('They marched round again','one-fact'),('They went back to camp','opposite'),('They blew their own trumpets','word-match')],[4],['Shout','shout']),
('LI','Why did the writer put the heading “The wall falls” above the last part?','It tells the reader what that part is about',[('It is the name of the whole story','true-but-irrelevant'),('It tells how many days passed','one-fact'),('It is a signal for the trumpets','word-match')],[5],[])],'TF5.1')
X['genre']='explanation'; X['headings']=['Days one to six','Day seven','The wall falls']
X['caption']='Figure: the seven days drawn as a spiral path round the wall. Each day the army marched round once; on day seven it marched round seven times.'
X['diagram']='<svg viewBox="0 0 120 120" role="img" aria-label="A spiral path winding in towards a dark wall in the middle"><circle cx="60" cy="60" r="9" fill="#14101f"/><path d="M60 14a46 46 0 1 1-46 46a36 36 0 0 1 36-36a28 28 0 0 1 28 28a20 20 0 0 1-20 20" fill="none" stroke="#a8261b" stroke-width="3" stroke-dasharray="7 4"/></svg>'

A5="""The brook was full of round, smooth stones.~1 | David knelt down and chose five of them.~1 | He put them in his shepherd’s bag.~2 | He held his sling in his hand.~3 | Then he walked out to meet Goliath.~3 | Both armies were watching.~
Goliath looked at David and laughed.~4 | David was only a boy, and Goliath looked down on him.~4 | “Am I a dog, that you come at me with sticks?” he roared.~4
But David was not afraid.~ | “The battle belongs to the Lord,” he said.~5 | David ran towards the giant.~6 | He put a stone in his sling and swung it round.~6 | The stone hit Goliath on the forehead.~6 | The giant fell down on his face.~6 | It all happened very fast.~ | When the Philistines saw it, they ran away.~"""
B5="""David went down to the brook in the valley.~1 | There he knelt and chose five smooth stones from the water, and he put them in his shepherd’s bag.~1,2 | His sling was already in his hand.~3 | Then, with two armies watching from the hills, he walked out to meet the giant.~3
Goliath saw him coming and could hardly believe it.~4 | He looked David up and down, and he scorned him, because David was only a boy.~4 | “Am I a dog, that you come at me with sticks?” he roared.~4 | He even called down curses on David in the name of his own gods.~
David did not slow down, and his answer was calm.~ | “You come to me with a sword and a spear,” he said, “but I come to you in the name of the Lord. The battle belongs to him.”~5 | Then David ran towards the giant.~6 | He took a stone from his bag, fitted it to his sling and swung it round.~6 | The stone flew and struck Goliath on the forehead.~6 | The giant fell flat on his face on the ground.~6 | When the Philistines saw that their champion had fallen, they turned and ran.~"""
C5="""The brook ran through the bottom of the valley, and its bed was full of smooth, round stones.~1 | David knelt there and chose five of them, and he slipped them into his shepherd’s bag.~1,2 | His sling was in his hand, a plain shepherd’s weapon beside a giant’s armour.~3 | Then he walked out into the open valley, with two armies watching from the hills.~3
Goliath looked at the boy coming towards him and could hardly believe what he saw.~4 | David was young, and the Bible says that Goliath scorned him for it.~4 | “Am I a dog, that you come at me with sticks?” he roared.~4 | He even called down curses on David in the name of his own gods.~
It is the sort of moment that seems to last far longer than it does.~ | Nobody on either hill said a word.~ | David’s answer was steady, and it was not really about himself at all.~ | “You come to me with a sword and a spear,” he said, “but I come to you in the name of the Lord. The battle belongs to him.”~5 | Goliath moved in to attack, and David ran to meet him.~6 | He reached into his bag for a stone, fitted it to his sling and swung it round.~6 | The stone flew.~6 | It struck Goliath on the forehead, and the giant fell flat on his face on the ground.~6
It is worth remembering how large the giant was, and how small the stone.~ | For a moment nothing moved in the valley.~ | Then the Philistines saw that their champion was down, and they turned and ran.~ | A shepherd boy had ended forty days of fear in the time it takes to swing a sling.~"""
Y5=T('w01-goliath-03','The Five Smooth Stones','1 Samuel 17:40-51',['David chose five smooth stones from the brook','He put them in his shepherd’s bag','He went out with a sling in his hand','Goliath scorned David because he was young','David said the battle belongs to the Lord','A stone struck Goliath on the forehead and he fell'],A5,B5,C5,
['Sensory: “the brook was full of round, smooth stones”, “nothing moved in the valley” are atmosphere.','Narrator: “it is worth remembering how large the giant was”, “ended forty days of fear” comment on the story.','Restraint: the cutting off of Goliath’s head (17:51) is left out at all levels; the Philistines fleeing is kept.','Words from 17:43 and 17:45 are retold closely.'],
[('R','How many stones did David choose?','Five',[('One','one-fact'),('Three','not-in-text'),('Seven','not-in-text')],[1],['five']),
('LI','Why did Goliath scorn David?','David was only a boy',[('David had no stones','not-in-text'),('David was a shepherd','true-but-irrelevant'),('David was afraid','opposite')],[4],['boy','young']),
('LI','What did David mean by “The battle belongs to the Lord”?','God, not his own strength, would win',[('He wanted to stay out of the fight','opposite'),('He thought it was only a game','word-match'),('He would not use his sling','not-in-text')],[5],['battle'])],'CS5.3')
Y5['genre']='recount'
A6="""Joshua sent two spies to look at the city of Jericho.~1 | They came to the house of a woman named Rahab.~2 | Her house was built into the city wall.~6 | It was nearly night.~
The king of Jericho heard about the spies.~3 | His men knocked on Rahab’s door.~3 | “Bring out the men,” they said.~3
Rahab had hidden the spies on her roof, under stalks of flax.~4 | “They left at dark,” she said. “Hurry, and you may catch them.”~5 | The king’s men ran off.~5
That night Rahab let the spies down from her window on a rope.~6 | “Please spare my family when you come back,” she said.~7 | “Tie a red cord in your window,” they said.~7"""
B6="""Joshua sent two spies to look over the city of Jericho in secret.~1 | They came to the house of a woman named Rahab, which was built right into the city wall.~2,6 | It was almost evening, and the city was busy and watchful.~ | Soon the king of Jericho heard that strangers had come.~3 | His men hurried to Rahab’s door.~3 | The two men were safe for the moment.~ | “Bring out the men who came to you,” they ordered.~3
Rahab had already hidden the spies on her roof, under stalks of flax.~4 | “They left at dark, when the gate was closing,” she said. “Hurry, and you may catch them.”~5 | Her voice sounded sure, and the men believed her.~5 | The king’s men ran off to chase them.~5 | Rahab’s heart must have been pounding as she spoke.~ | The night was dark and still.~ | The spies lay on the roof and did not make a sound.~
That night, Rahab let the spies down through her window on a rope.~6 | “Please spare my family when you come back,” she said, “because I have helped you.”~7 | “Tie a red cord in your window,” they promised, “and no one in the house will be harmed.”~7"""
C6="""It was a dangerous night to be a stranger in Jericho.~ | Joshua had sent two spies to look over the city in secret, and they found shelter in the house of a woman named Rahab.~1,2 | Her house was built right into the city wall.~6 | Few places in the land were better guarded than that city, with its high walls and its shut gates.~ | No wonder the king wanted strangers found.~ | Before long, word reached the king of Jericho that strangers had arrived, and his men were hammering at her door.~3 | “Bring out the men who came to you,” they ordered.~3 | Imagine standing in her doorway with the king’s men staring at you, and answering without a flicker of fear.~
Rahab had already taken the spies up to her roof and covered them with stalks of flax.~4 | “They left at dark, when the gate was about to close,” she told the king’s men calmly. “Hurry, and you may catch them.”~5 | The king’s men took her word and ran off after them, while the spies lay quietly above her head.~5 | Perhaps she listened to their footsteps fade.~ | Her plan had worked, though it had been a close thing.~
When the street was empty, Rahab went up to the roof.~ | Above the rooftop, the night air was cool and the city lay dark below them.~ | Everything now depended on the promise made in that window.~ | That night she let the spies down through her window on a rope, since her house stood on the wall.~6 | “Please spare my family when you come back,” she said, “because I have been kind to you.”~7 | “Tie this red cord in your window,” they promised, “and no one in your house will be harmed.”~7"""
Q1=T('w01-quiz-rahab','Rahab Hides the Spies','Joshua 2:1-21',['Joshua sent two spies to Jericho','They stayed in the house of Rahab','The king’s men came looking for them','Rahab hid the spies on her roof under flax','She told the king’s men the spies had left at dark','Her house was built into the city wall, so she let them down by a rope','She asked to have her family spared, and they said to tie a red cord in the window'],A6,B6,C6,
['Narrator and hedged: “a dangerous night to be a stranger”, “Perhaps she listened to their footsteps fade”, “calmly”. The text reports none of these.','Sensory: “hammering at her door” retells “knocked”; “lay quietly above her head” is implied by the hiding.','Retold from Joshua 2:3-6, 15-18; the scarlet cord is called a red cord.'],
[('R','Where did the spies stay in Jericho?','In Rahab’s house',[('In the king’s house','not-in-text'),('In their own tents','opposite'),('Beside the city gate','one-fact')],[2],['Rahab']),
('R','Where did Rahab hide the spies?','On her roof under flax',[('In a cellar','not-in-text'),('Under her bed','not-in-text'),('Inside the city gate','one-fact')],[4],['flax']),
('LI','Why did Rahab tell the king’s men that the spies had gone?','She wanted to protect the spies',[('She wanted the king’s men to rest','true-but-irrelevant'),('She was afraid of the spies','opposite'),('She did not know where they were','not-in-text')],[5],['dark']),
('LI','Why could Rahab let the spies down through her window?','Her house was built into the city wall',[('Her house was very tall','not-in-text'),('The window was large','word-match'),('The wall had already fallen','opposite')],[6],['wall']),
('CI','Why did Rahab ask the spies to spare her family?','She had helped them and hoped for kindness in return',[('She wanted to be paid','not-in-text'),('The king had told her to ask','opposite'),('She was one of the spies','not-in-text')],[4,7],['family','kind'])],'CS5.3')
Q1['genre']='narrative'
for f,t in (('w01-d5',Y5),('w01-quiz',Q1),('w01-d2',J),('w01-d3',X),('w01-d4',D)): json.dump([t],open(f'content/{f}.json','w'),ensure_ascii=False,indent=1)

errors=[]; page=['<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Week 1 review</title><body style="font:18px/1.6 system-ui;max-width:44rem;margin:auto">']
traps={'word-match','one-fact','opposite','true-but-irrelevant','wrong-tone','not-in-text','too-extreme'}
for f in sorted(glob.glob('content/w01-*.json')):
    for t in json.load(open(f)):
        for l,(lo,hi) in {'A':(110,180),'B':(190,300),'C':(280,450)}.items():
            S=[s for p in t['levels'][l] for s in p]; n=sum(len(s['text'].split()) for s in S)
            print(t['id'],l,n)
            if not lo<=n<=hi: errors.append(f"{t['id']} {l}: {n} words")
            for k in t['anchorFacts']:
                if not any(k in s['facts'] for s in S): errors.append(f"{t['id']} {l}: missing {k}")
            page.append(f"<h2>{html.escape(t['title'])} ({l})</h2><p>"+' '.join(f"<sup>{s['id'][1:]}</sup>{html.escape(s['text'])}" for s in S)+'</p>')
        if not t['ledger']: errors.append(t['id']+': no ledger')
        page.append('<ul>'+''.join(f'<li>{html.escape(x)}</li>' for x in t['ledger'])+'</ul><p>Checked against Scripture by: ________ on ______</p>')
        for q in t['questions']:
            o=q['options']
            if len(o)!=4 or sum(bool(x.get('correct')) for x in o)!=1 or any(not x.get('correct') and x.get('trap') not in traps for x in o): errors.append(q['id']+': bad options')
            for l in q['levelsAvailable']:
                ids={s['id'] for p in t['levels'][l] for s in p}; sp=q['evidence'].get(l,{}).get('spans')
                if not sp or any(x['sentence'] not in ids for x in sp): errors.append(f"{q['id']} {l}: no evidence")
open('review-week1.html','w').write(''.join(page))
print('\n'.join(errors) or 'Validator passed')
raise SystemExit(bool(errors))
