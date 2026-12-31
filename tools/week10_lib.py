# Shared helper for the Week 10 content files. Same data format as earlier weeks.
# In a level block: one line = one paragraph, | splits sentences, ~1,2 tags anchor facts.
import random
SM={'R':['TD1'],'LI':['CS5.1','CS5.3'],'CI':['CS5.3','CS6.2'],'I&I':['CS6.3','IC6.3'],'C&E':['TF5.3','TF6.2']}
def T(week,id,title,genre,scr,facts,A,B,C,ledger,qs):
    lv={}
    for l,src in zip('ABC',(A,B,C)):
        n=0; lv[l]=[]
        for para in src.strip().split('\n'):
            p=[]
            for s in para.split('|'):
                n+=1; text,_,f=s.strip().partition('~')
                p.append({'id':f's{n}','text':text.strip(),'facts':[f'F{x.strip()}' for x in f.split(',') if x.strip()]})
            lv[l].append(p)
    out=[]
    for i,(ty,stem,right,wrong,f,clues,*more) in enumerate(qs,1):
        opts=[{'text':right,'correct':True}]+[{'text':a,'trap':b} for a,b in wrong]
        random.Random(f'{id}-{i}').shuffle(opts)
        for k,o in zip('ABCD',opts): o['key']=k
        ev={}
        for l in 'ABC':
            hit=[s for p in lv[l] for s in p if {f'F{x}' for x in f}&set(s['facts'])]
            ev[l]={'spans':[{'sentence':s['id'],'from':0,'to':-1} for s in hit],'clues':[c for c in clues if any(c in s['text'] for s in hit)]}
        out.append({'id':f'{id}-q{i:02}','passage':id,'type':ty,'strands':more[0] if more else SM[ty],'stem':stem,'options':opts,'evidence':ev,'levelsAvailable':list('ABC')})
    return {'id':id,'title':title,'genre':genre,'scripture':scr,'week':week,'reviewed':None,'anchorFacts':{f'F{i}':x for i,x in enumerate(facts,1)},'levels':lv,'ledger':ledger,'questions':out}
V=['V5.1','CS5.1']
VH=['V6.1','V5.1']
