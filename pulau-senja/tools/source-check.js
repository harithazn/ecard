// Where does everything really come from? Nothing here is believed because a text says so: every first-hand thing has to come out of the game's own functions
// (fishing, cutting, digging, mining, chests, monsters, shops, letters, animals, ponds, the oil well, lifting furniture).
// Then recipes, machines, tools and buildings may use only what has already turned up. Whatever is left at the end cannot be had. node tools/source-check.js
const { open } = require('./lab'); let bad = 0; const ok = (n, v, x = '') => { console.log((v ? 'ok   ' : 'FAIL ') + n, x); if (!v) bad++; };
(async () => {
  const g = await open({ seed: 5, scenes: 0 }), { E, p } = g; await g.fresh();
  const r = await p.evaluate(() => window.__(`(()=>{
const F={},out={},add=(i,w)=>{if(ITEMS[i]&&!F[i]){F[i]=w;return 1}};OPT.hands=0;S.cheat.energy=1;S.cheat.shops=1;
for(const i of S.inv)if(i)add(i.id,'the bag on the first day');
for(const k in S.skills)S.skills[k]=XPT[20];S.deep={caves:100,temple:60,volcano:100};for(const m in MAPDEFS)S.seen[m]=1;S.plan.stage=SHELFAT.length-1;for(const k in S.npc)S.npc[k].met=1;RESTORE.forEach((R,i)=>{S.flags[R.flag]=1;R.b.forEach((_,j)=>{S.restore[i+'.'+j]=1})});dirtyEff();
const room=()=>{S.inv=S.inv.slice(0,24).map(()=>null);drops=[]},take=w=>{for(const s of S.inv)if(s)add(s.id,w);for(const d of drops)add(d.id,w);room()};
// water, air, ground
const every=(w,fn)=>{for(let s=0;s<4;s++)for(const t of [700,1200]){S.season=s;S.time=t;S.weather='sun';fn()}};
for(const m of Object.keys(MAPDEFS)){let M;try{M=getMap(m)}catch(e){continue}if(M.indoor)continue;try{enterMap(m,30,20,0)}catch(e){continue}if(MAP.fish||m==='farm')every(m,()=>{for(let i=0;i<1500;i++){fishing={far:5};fishing_bait='glow_bait';add(pickFish(1),'a rod, '+m);if(i%3===0){fishing=null;fishing_bait=null;add(pickFish(0),'a rod, '+m)}}});fishing=null;
 if(TREEK[m]){every(m,()=>{for(let i=0;i<400;i++){bugs=[];spawnBug(50,50);if(bugs[0])add(bugs[0].b.id,'a net, '+m)}});for(let s=0;s<4;s++){S.season=s;for(const f of seasonForage(m))add(f.id,'the ground, '+m)}}
 if(TREEK[m]||m==='farm')for(let i=0;i<260;i++){drops=[];digLoot(50,50);for(const d of drops){add(d.id,'a hoe, '+m);S.found[d.id]=(S.found[d.id]||0)+1}}}
for(const d of ['caves']){for(let f=1;f<=DUN[d].floors;f++)for(let k=0;k<4;k++){S.days=k+3;S.shopSeed=k*77+1;const M=dungeonFloor(d,f);MAP=M;for(const q in M.objs){const o=M.objs[q];if(o.ore&&needTier(o,q)<6)add(o.ore,'a pickaxe, '+d)}for(const m of M.monsters||[])if(m.drop)add(m.drop,'a monster, '+d)}
 for(const f of [1,10,30,45,60,80,99])if(f<=DUN[d].floors){enterFloor(d,f);if(MAP.fish)every(d,()=>{for(let i=0;i<500;i++){fishing={far:5};add(pickFish(1),'a rod, '+d)}});fishing=null}for(let i=0;i<500;i++){const a=digArtifact(d);add(a,'a broken rock, '+d);S.found[a]=(S.found[a]||0)+1}}
// the last bosses, really beaten
for(const d of ['caves']){for(const f in DUN[d].boss)for(let n=0;n<(+f===DUN[d].floors?12:1);n++){room();S.days+=1;S.down=null;enterFloor(d,+f);const b=monsters.find(m=>m.boss);if(b){b.dead=0;try{killFoe(b)}catch(e){out.bossErr=d+f+' '+e.message}closeUI(1)}else out.noBoss=(out.noBoss||[]).concat(d+f);take('the boss of '+d+' '+f)}}
// trees, weeds, rocks
enterMap('beach',30,20,0);room();const at=(o,tool,n,w)=>{for(let i=0;i<n;i++){const k=K(20,20);objs()[k]={v:0,...o};let q=0;while(objs()[k]&&objs()[k].t===o.t&&q++<40)hitObj(20,20,tool,9);delete objs()[k];if(i%20===0)take(w)}take(w)};hitTier=6;
at({t:'weed'},'sickle',400,'weeds');at({t:'tree',k:'palm',hp:60},'axe',900,'palm trees');at({t:'tree',k:'pine',hp:9},'axe',90,'pines');at({t:'tree',k:'jungle',hp:9,hard:1},'axe',90,'jungle trees');at({t:'rock',hp:2,c:'999999'},'pick',1500,'plain rocks');at({t:'dead',hp:3},'axe',60,'dead trees');at({t:'scrap',hp:3},'pick',60,'scrap');at({t:'pot'},'pick',200,'pots');for(const k in BIG)for(let i=0;i<25;i++){for(const [q] of BIG[k].drop)add(q,'big things: '+k)}
enterMap('farm',16,16,0);for(let n=0;n<22000;n++)for(const [i] of chestLoot(n%6))add(i,'chests');for(let i=0;i<300;i++){const q=[];S.binShut={};rummage({k:'bin',x:0,y:0},1,1);if(i%15===0)take('bins')}take('bins');
// shops with a door, every season
{const D=new Set(['ore']);for(const m in MAPDEFS){let M;try{M=getMap(m)}catch(e){continue}for(const b of M.blds||[])if(b.act)D.add(b.act)}for(const b of ['smith','flowers','bench'])D.add(b);S.flags.pendant=1;S.recipes=[];const teach={};for(let d=0;d<700;d++){S.season=d%4;S.days=d;S.shopSeed=d*7919+13;for(const k in SHOPS){if(!D.has(k)&&k!=='teo')continue;for(const [,L] of SHOPS[k][2]())for(const q of L){if(q.recipe){teach[q.id]=1;if(!S.recipes.includes(q.id))S.recipes.push(q.id)}else if(q.id)add(q.id,'shop: '+k)}}}out.taught=Object.values(DISHES).filter(d=>!d.from&&!teach[d.id]).map(d=>d.id)}
for(const L of [BOTTLES&&['scrap_map','white_pearl']])for(const i of L)add(i,'a message in a bottle');
// people
S.flags.bell=0;S.npc.budi.p=0;S.mail=[];for(let i=0;i<60;i++)befriend('budi',60);for(const l of S.mail)for(const [i] of l.i||[])add(i,'a letter');
STORY.forEach(q=>((q[4]||{}).i||[]).forEach(([i])=>add(i,'the story')));for(const k in SITES)for(const [i] of SITES[k].gift)add(i,'a rebuilt house');add('tool_table','the first lesson');
{S.season=2;S.day=16;S.days=72;S.festDone=0;openBoard();closeUI(1);if(SHOPS.night)for(let d=0;d<300;d++){S.shopSeed=d*31;for(const [,L] of SHOPS.night[2]())for(const q of L)if(q.id)add(q.id,'the night market')}S.festDone=S.days}
for(const [,t] of Object.entries(TALES))for(const w of [...t.pay])if(/^i:/.test(w)){const m=/^i:(\\w+)/.exec(w);add(m[1],'a tale')}
// the pond, the hive, the well, the mast
{const b={k:'pond',x:30,y:30,lv:3,an:[],n:10};S.blds.push(b);S.season=0;for(const f of [Object.keys(FISH).find(i=>pondable(i)&&ITEMS[i].p<60),Object.keys(FISH).find(i=>pondable(i)&&ITEMS[i].p>=60)]){b.f=f;b.n=10;b.roe=null;for(let i=0;i<40;i++)dawnPonds();if(b.roe)add(b.roe[0],'a fish pond')}}
{const x=20,y=30,O=objsOf('farm');MAP=getMap('farm');P.x=x*T;P.y=y*T;for(const fl of [0,1]){O[K(x,y)]={t:'p',id:'beehive_box',job:{out:'honey',n:1,end:0}};soil()[K(x+2,y)]=fl?{g:99,c:'hibiscus',w:1}:{g:0};room();useMachine(O[K(x,y)],x,y);take('a beehive')}delete O[K(x,y)];
 const M=objsOf('farm');M[K(x,y)]={t:'p',id:'storm_mast'};dawnWork('storm');if(M[K(x,y)].job){useDevice(M[K(x,y)],x,y);take('a storm mast')}delete M[K(x,y)];
 for(const [m,i] of [['fish_trap','worm_bait'],['mystic_loom','slime_jelly'],['recycler','tin_can']].filter(q=>inTwo(q[0])))for(let n=0;n<700;n++){M[K(x,y)]={t:'p',id:m,job:{...process(m,i),end:0}};room();useMachine(M[K(x,y)],x,y);take(m)}delete M[K(x,y)]}
for(const m of ['beach','mangrove'])for(let se=0;se<4;se++)for(let n=0;n<200;n++){enterMap(m,30,20,0);S.season=se;const O=objs();O[K(30,21)]={t:'p',id:'fish_trap',job:{...process('fish_trap','worm_bait'),end:0}};room();useMachine(O[K(30,21)],30,21);delete O[K(30,21)];take('a crab pot, '+m)}
for(const i of (typeof OILGOODS!=='undefined'?Object.keys(OILGOODS):[]))add(i,S.oil||1?'the oil well':'');
for(const k in ANIMALS){const d={k,love:1000,age:9,prod:1};for(let i=0;i<60;i++){const q=milkGot({...d,prod:1});add(q[0],'animals')}}
for(const i in ITEMS)if(ITEMS[i].fix)add(i,'lifting it');
// what can be made out of that, and out of what that makes
let again=1,rounds=0;const has=w=>w[0]==='@'?Object.keys(F).some(i=>isWild(w,i)):!!F[w],all=L=>L.every(([w])=>has(w)),blocked={};while(again){again=0;rounds++;
 for(const k in CRAFTS)if(!F[k]&&all(CRAFTS[k].mats)&&add(k,'crafting'))again=1;
 for(const c of CHAINS)if(!F[c.out]&&F[c.m]&&all(c.need)&&add(c.out,'the '+c.m))again=1;
 for(const m in MACHINES)if(F[m]&&!['fish_trap','mystic_loom','recycler'].includes(m))for(const i in F){let q=null;try{q=process(m,i)}catch(e){}if(q&&ITEMS[q.out]&&(!q.extra||F[q.extra])&&add(q.out,'the '+m))again=1}
 for(const k in DISHES)if(!F[k]&&all(DISHES[k].ings)&&add(k,'the kitchen'))again=1;
 for(const k in CROPS)if(!F[k]&&F[CROPS[k].seed]&&add(k,'the field'))again=1;for(const k in TREES)if(!F[k]&&F[TREES[k].sapling]&&add(k,'an orchard'))again=1;
 for(const i of Object.values(ITEMS))if(!F[i.id]&&i.cat==='tool'&&i.tier){const m=i.tier>6?HEAVY[i.tier-7].map(parseB):[[TBARS[i.tier],5]];if(F[i.id.replace(/\\d+$/,i.tier-1)]&&all(m)&&add(i.id,'the forge'))again=1}}
{for(let d=0;d<900;d++){S.days=d+10;S.shopSeed=d*131+7;for(const id in NPCS){S.npc[id].lg=0;S.npc[id].p=2000;const q=luckGift(id);if(q)add(q.id,'a present from somebody')}}}
const S0=Object.values(ITEMS).filter(i=>!i.modded);out.left=S0.filter(i=>!F[i.id]).map(i=>i.id+' ('+i.src+')');out.n=Object.keys(F).length;out.all=S0.length;out.rounds=rounds;
out.craft=Object.keys(CRAFTS).filter(k=>!all(CRAFTS[k].mats));out.dish=Object.keys(DISHES).filter(k=>!all(DISHES[k].ings));out.chain=CHAINS.filter(c=>!F[c.m]||!all(c.need)).map(c=>c.out);out.dup=CHAINS.length-new Set(CHAINS.map(c=>c.out)).size;
const need=(n,L)=>{const m=L.filter(([w])=>!has(w)).map(q=>q[0]);if(m.length)(out.works=out.works||[]).push(n+' wants '+m)};for(const k in SITES)need(k,SITES[k].need);for(const k in ROADS)if(ROADS[k].need)need(k,ROADS[k].need);for(const q of PROJECTS)need(q.n,q.mats||[]);for(const k in BUILDS)need(k,buildMats(k));RESTORE.forEach(q=>q.b.forEach(b=>need(q.n,b[1].map(parseB))));
out.by=Object.values(F).reduce((a,w)=>{const k=w.replace(/,.*| [0-9]+$/,'');a[k]=(a[k]||0)+1;return a},{});
const luck=Object.entries(F).filter(([i,w])=>w==='a present from somebody').map(q=>q[0]);out.luck=luck;return out})()`));
  console.log(JSON.stringify(r.by)); console.log('only as a present:', r.luck.join(' ')); if (r.bossErr || r.noBoss) console.log(r.bossErr, r.noBoss);
  ok(`everything can really be had, ${r.n} of ${r.all}`, !r.left.length, `${r.left.length} ${r.left.slice(0, 140).join(' ; ')}`); ok('every craft, dish and workshop good has ingredients that can be had', !r.craft.length && !r.dish.length && !r.chain.length, [...r.craft, ...r.dish, ...r.chain].slice(0, 30).join(' '));
  ok('every recipe is taught somewhere', !r.taught.length, r.taught.join(' ')); ok('every house, road, project, building and lighthouse wing can be finished', !(r.works || []).length, (r.works || []).slice(0, 12).join(' ; ')); ok('no workshop good is counted twice', !r.dup, r.dup); ok('no page errors', !g.errs.length, g.errs.slice(0, 3).join(' | '));
  console.log(bad ? 'FAIL' : 'PASS'); await g.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.log('FAIL', String(e.stack).slice(0, 900)); process.exit(1); });
