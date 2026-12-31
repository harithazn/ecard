// everything that rolls dice, a few thousand times in all four seasons. Finds a pick from an empty list. node tools/look/dice.js
const { execFileSync } = require('child_process'), path = require('path');
const code = `(()=>{S.two.wind=1;S.cheat.energy=1;S.cheat.god=1;const E={},own=new Set(),t=(n,f)=>{try{return f()}catch(e){const k=n+' s'+S.season+': '+e.message+' '+((e.stack||'').split('\\n')[1]||'').trim().slice(0,60);E[k]=(E[k]||0)+1}},see=i=>{if(i&&!Object.hasOwn(ITEMS,i))own.add(i)};
for(let sea=0;sea<4;sea++){S.season=sea;S.day=9;S.days=112+sea*28+9;S.year=2;
 for(let i=0;i<1500;i++)t('chest',()=>{for(const q of chestLoot(i%6))see(q[0])});
 for(const m of ['farm','jungle','mountain','beach','village','mangrove'])t('map '+m,()=>{enterMap(m,20,20,0);const O=objs();for(let i=0;i<250;i++){const k=K(20+i%9,20+(i/9|0)%7);for(const o of [{t:'weed',v:1},{t:'rock',c:'888',v:1,hp:1},{t:'tree',k:'jungle',v:1,hp:1},{t:'twig',v:1},{t:'pot',v:1}]){O[k]={...o};t(o.t+' '+m,()=>hitObj(...unK(k),o.t==='rock'?'pick':'axe',99));delete O[k]}}});
 for(let i=0;i<4000;i++)t('drock',()=>see(dungeonRock('caves',1+i%99,1+i%99,'888').ore));
 for(let i=0;i<400;i++)t('fish',()=>{MAP=getMap(['farm','beach','mangrove','jungle','mountain'][i%5]);S.time=i%2?700:1200;see(pickFish(0))});
 for(let i=0;i<300;i++)t('cloth',()=>{S.two.cloth=null;see(clothToday().id)});
 for(let i=0;i<60;i++)t('shops',()=>{S.shopSeed=i*77;for(const k in SHOPS)for(const [,g] of SHOPS[k][2]())for(const q of g)see(q.id)});
 for(let i=0;i<200;i++)t('luck',()=>{for(const id in NPCS){const g=takeLuck(id);if(g)see(g.id)}});
}return JSON.stringify({breaks:E,cut:[...own],drops:drops?[...new Set(drops.map(d=>d.id))].filter(i=>!Object.hasOwn(ITEMS,i)):0})})()`;
console.log(execFileSync('node', [path.join(__dirname, 'ask.js'), code], { encoding: 'utf8', maxBuffer: 1e8 }).slice(0, 4000));
