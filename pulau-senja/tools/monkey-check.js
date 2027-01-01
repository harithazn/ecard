// A player with no plan at all: walks, swings, taps any button, goes anywhere, sleeps. A watcher looks for anything that breaks.
// node tools/monkey-check.js [seconds=50] [seed=1] [phone] [ruins]
const {open}=require('./lab'),secs=+process.argv[2]||50,seed=+process.argv[3]||1,ph=process.argv.includes('phone'),ru=process.argv.includes('ruins');
(async()=>{const g=await open({...(ph?{w:844,h:390,touch:1}:{}),seed:seed*977,ruins:ru});await g.fresh();const r=await g.p.evaluate(({ms,ru})=>window.__(`(async()=>{
const end=performance.now()+${ms},R=Math.random,wait=t=>new Promise(r=>setTimeout(r,t)),bad={},log=[];let steps=0,taps=0,days=0;const say=(k,x)=>{if(!bad[k]){bad[k]=[1,x,log.slice(-6).join(' > ')]}else bad[k][0]++};
OPT.hands=0;S.gold=${ru}?3000:250000;for(const s in SKILLS)S.skills[s]=R()*9000;S.inv=Array(48).fill(null);const all=Object.values(ITEMS).filter(i=>i.id&&!i.modded&&!i.fix);const stock=()=>{for(let i=0;i<12;i++){const it=R()<.35?ITEMS[pick(Object.keys(TOOLS))+'_'+ri(0,10)]:pick(all);if(it&&!S.inv[i])S.inv[i]={id:it.id,n:stackMax(it)>1?ri(1,40):1,q:0}}};stock();
if(!${ru}){S.flags.greenhouse=S.flags.coral=S.flags.ember=S.flags.mist=S.flags.trishaw=1;S.deep={caves:60,temple:40,volcano:40}}
const goldAt=()=>S.gold;const watch=()=>{for(const k of ['gold','energy','hp','time','pearls','feed'])if(!Number.isFinite(S[k]))say('not a number: '+k,String(S[k]));if(S.gold<0)say('coins below zero',S.gold);if(!Number.isFinite(P.x+P.y))say('player nowhere',P.x+','+P.y);
for(const s of S.inv.concat(S.ship,...chests()))if(s){if(!ITEMS[s.id])say('unknown item',s.id);else if(!(s.n>0)||s.n%1)say('bad amount',s.id+' '+s.n);else if(s.n>stackMax(ITEMS[s.id])&&!S.ship.includes(s))say('stack too big',s.id+' '+s.n);if(s.q&&!(s.q>0&&s.q<4))say('bad quality',s.id+' '+s.q)}
if(!uiOpen&&!warping&&!lift&&playing){const [x,y]=tileP();if(x<0||y<0||x>=MAP.w||y>=MAP.h)say('off the map',MAP.id+' '+x+','+y);}
const pn=document.querySelector('#panel > *');if(uiOpen&&!pn)say('open but nothing to see','');if(!uiOpen&&pn&&pn.offsetParent)say('window left open',(pn.querySelector('h2')||{}).textContent);if(pn){const t=pn.textContent;const m=/undefined|NaN|\\[object|null /.exec(t);if(m)say('odd words: '+m[0],(pn.querySelector('h2')||{}).textContent+' :: '+t.slice(Math.max(0,m.index-60),m.index+40));if(!pn.querySelector('button:not([disabled])'))say('no way out of a window',(pn.querySelector('h2')||{}).textContent)}};
let stuckT=0,panelAge=0;const skip=/Quit|Title|Export|Import|Delete|Erase|Load|title screen|Main menu|Leave the game|Download|Save to a file|Restore/i;
while(performance.now()<end){steps++;try{
 if(uiOpen){panelAge++;const B=[...document.querySelectorAll('#panel button:not([disabled])')].filter(b=>!skip.test(b.textContent+(b.getAttribute('aria-label')||'')));if(!B.length||panelAge>14&&R()<.5){log.push('close');closeUI(1);panelAge=0}else{const b=pick(B);log.push((document.querySelector('#panel h2')||{}).textContent+'/'+(b.textContent||b.title||b.className).slice(0,24));taps++;b.click()}if(R()<.3)await wait(1);watch();if(uiOpen&&document.querySelector('canvas.byhand,.bh,.hands')&&panelAge>8){closeUI(1);panelAge=0}continue}
 panelAge=0;if(warping){await wait(20);if(++stuckT>400){say('dark for ever',MAP.id);warping=0;stuckT=0}continue}stuckT=0;
 const a=R();if(a<.012){const L=Object.keys(MAPDEFS).filter(m=>!['city'].includes(m)||S.city.y);const id=pick(L);log.push('go '+id);const m=getMap(id),e=m.exits[0];let spot=null;for(let i=0;i<400&&!spot;i++){const x=ri(2,m.w-3),y=ri(3,m.h-3);MAP;if(!SOLIDG.has(m.at(x,y))&&!m.solidSet.has(K(x,y))&&!(objsOf(id)[K(x,y)]))spot=[x,y]}if(spot)enterMap(id,spot[0],spot[1],ri(0,3))}
 else if(a<.02){const d='caves',f=ri(1,DUN[d].floors);log.push('floor '+d+f);enterFloor(d,f)}
 else if(a<.025){log.push('sleep');days++;sleep();await wait(30)}
 else if(a<.04){const t=pick(['bag','craft','journal','people','skills','collection','map','options']);log.push('menu '+t);try{openMenu(t)}catch(e){say('menu '+t,e.message)}}
 else if(a<.06){const k=pick(window.acts||(window.acts=[...new Set(Object.keys(MAPDEFS).flatMap(m=>getMap(m).blds.map(b=>b.act)).filter(a=>!['mess','boat'].includes(a)&&(NAMEACT[a]||SHOPHOURS.includes(a))))]));log.push('act '+k);S.time=ri(480,1190);buildingAct(k)}
 else if(a<.07){stock();if(R()<.3)for(let i=12;i<S.inv.length;i++)if(R()<.4)S.inv[i]=null;S.energy=maxEN();S.hp=maxHP()}
 else if(a<.09&&npcs.length){const n=pick(npcs);log.push('talk '+n.id);talkTo(n.id)}
 else if(a<.095&&MAP.id==='farm'&&S.blds.length<9){const k=pick(Object.keys(BUILDS));log.push('raise '+k);raise(k,ri(12,70),ri(18,50))}
 else if(a<.10&&S.blds.length){log.push('building');openBuilding(pick(S.blds))}
 else if(a<.2){S.sel=ri(0,11);hudDirty=1}
 else{input.mx=ri(-1,1);input.my=ri(-1,1);const act=R()<.6;input.a=act?1:0;input.aNew=act?1:0;if(act){const h=heldItem();if(steps%7===0)log.push('use '+(h?h.id:'hand')+' '+MAP.id)}const n=ri(4,40);for(let i=0;i<n&&!uiOpen&&!warping;i++){if(i===n-3)input.a=0;update(1/30)}input.a=input.aNew=input.mx=input.my=0;}
 watch();if(steps%400===0){const t=JSON.stringify(S),b=upgradeSave(JSON.parse(t));if(JSON.stringify(b)!==t)say('save comes back different','');await wait(0)}if(steps%40===0)await wait(0);
}catch(e){say('error '+e.message,((e.stack||'').split('\\n')[1]||'').trim());uiOpen=0;closeUI(1)}}
return {steps,taps,days:S.days,bad}})()`),{ms:secs*1000,ru});
const n=Object.keys(r.bad).length;console.log(`seed ${seed}${ph?' phone':''}${ru?' ruins':''}: ${r.steps} moves, ${r.taps} buttons, day ${r.days}`);for(const k in r.bad)console.log('FAIL',k,'x'+r.bad[k][0],'|',r.bad[k][1],'|',r.bad[k][2]);const E=[...new Set(g.errs)];if(process.env.FULL)E.forEach(e=>console.log(e));E.slice(0,12).forEach(e=>console.log('FAIL page error',e));if(g.net.length)console.log('FAIL net',g.net[0]);console.log(n||E.length||g.net.length?'FAIL':'PASS');await g.close()})()
