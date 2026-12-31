// Run: node tools/validate.js
const fs=require('fs'),vm=require('vm'),path=require('path');
const window={};
for(const f of fs.readdirSync(path.join(__dirname,'../data')).filter(f=>f.endsWith('.js')).map(f=>f.slice(0,-3)))vm.runInNewContext(fs.readFileSync(path.join(__dirname,'../data/'+f+'.js'),'utf8'),{window});
const words=s=>s.replace(/<[^>]+>/g,'').split(/\s+/).filter(Boolean).length;
let bad=0;
const sets=Object.keys(window).map(n=>{const m=n.match(/^STORY_(?:DAYS|WEEK(\d+)|T(\d+)W(\d+))$/);return [`Term ${m[2]||1} week ${m[3]||m[1]||1}`,window[n]]});
for(const [wk,days] of sets){
  for(const k of ['mon','tue','wed','thu','fri']){
    const d=days[k],err=m=>{bad++;console.log(`${wk} ${k}: ${m}`)};
    if(!d){bad++;console.log(`${wk}: ${k} is missing`);continue}
    const raw=d.paragraphs.join(' '),plain=raw.replace(/\{\d+:([^}]+)\}/g,'$1');
    const n=words(plain); if(n<70||n>110)err(`story is ${n} words`);
    if(d.paragraphs.length!==2)err('needs 2 paragraphs');
    const marks=[...raw.matchAll(/\{(\d+):[^}{]+\}/g)].map(m=>+m[1]);
    if(marks.length!==12)err(`${marks.length} finds`);
    if(d.tasks.length!==6)err('needs 6 keys');
    for(const t of d.tasks){
      if(!marks.includes(t.k))err(`key ${t.k} has no marks`);
      for(const h of t.hint)if(!plain.includes(h))err(`key ${t.k} hint "${h}" not in story`);
    }
    for(const m of marks)if(!d.tasks.some(t=>t.k===m))err(`mark ${m} has no task`);
    const fx=(d.fix.match(/\{[^|}]+\|[^}]+\}/g)||[]).length; if(fx!==5)err(`${fx} fixes`);
    if(words(d.learn)>45)err('learn box over 45 words');
  }
}
console.log(bad?bad+' problem(s)':'All checks passed');
process.exit(bad?1:0);
