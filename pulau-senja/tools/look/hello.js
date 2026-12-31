// checks the greeting: walk up to somebody, count the hop and the heart, take a picture. node hello.js out.png [time] [weather]
const {open}=require('../lab.js');
const [,,out,time='1000',we='sun',X='52',Y='31']=process.argv;
(async()=>{const L=await open({w:1600,h:900,seed:3});try{await L.fresh();
await L.E(`(()=>{S.look={skin:'e9ab7c',hair:'6b3a30',hs:'short',shirt:'f4f1e6',pants:'4a5a86',trim:'e0473c',shoe:'7a4a30',out:'tie',eye:'4a6a3a'};lookN++;S.two.dinner=1;S.seen.fetch=1;S.season=0;S.time=${time};S.weather='${we}';for(const k in MAPS)delete MAPS[k];S.seen.village=1;enterMap('village',${X},${Y});return 1})()`);
await L.p.waitForTimeout(1500);
console.log(await L.E(`(()=>{S.time=${time};const near=npcs.map(n=>[n.id,Math.round(helloNear(n)),n.hiT||0]).sort((a,b)=>a[1]-b[1]).slice(0,4);const n=npcs.find(q=>q.id===near[0][0]);for(const id in S.npc)S.npc[id].met=S.npc[id].met||1;for(const q of npcs){q.hiSeen=0;q.hiCool=0;}P.x=n.x-22;P.y=n.y+6;P.dir=2;camSnap=1;return near})()`));
const log=[];for(let i=0;i<9;i++){await L.p.waitForTimeout(130);log.push(await L.E(`(()=>{const q=npcs.slice().sort((a,b)=>helloNear(a)-helloNear(b))[0];return [q.id,+(q.hiT||0).toFixed(2),helloHop(q),q.dir]})()`));}
console.log(JSON.stringify(log));await L.p.screenshot({path:out});}catch(e){console.log('ERR',e.message)}console.log('ERRS',[...new Set(L.errs)].slice(0,6).join('\n').slice(0,900));await L.close();})();
