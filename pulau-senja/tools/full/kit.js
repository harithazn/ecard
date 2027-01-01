// What all tests in this folder share. Every test plays with the real functions and the real buttons, and writes one line for every single thing: what it is, did it work, how did it end.
// node tools/full/NAME.js ROUND [part]   round 1: PC, English. Round 2: PC, Malay. Round 3: a phone held sideways, touch. Each round throws the dice differently.
// The lines go to FULL_OUT (a folder) as ROUND/NAME.json. node tools/full/report.js makes one page out of them.
const fs = require('fs'), path = require('path'), { open } = require('../lab.js');
const HELP = `(()=>{window.QA={rows:[],
add:(k,n,ok,end)=>{QA.rows.push([k,String(n),ok?1:0,String(end===undefined?'':end).replace(/\\s+/g,' ').slice(0,1800)]);return ok},
wait:ms=>new Promise(r=>setTimeout(r,ms)),
Q:()=>document.querySelector('#panel'),
words:()=>{const p=QA.Q();return p&&uiOpen?p.innerText.replace(/\\s+/g,' ').trim():''},
says:()=>document.querySelector('#toasts').textContent.replace(/\\s+/g,' ').trim(),
hush:()=>{document.querySelectorAll('#toasts > *').forEach(e=>e.remove());toastLast=''},
reset:()=>{warping=0;leap=null;fishing=null;lift=null;deco=null;for(let i=0;i<8&&(uiOpen||queue.length);i++){queue.length=0;closeUI(1)}shots=[];drops=[];P.swing=0;P.charge=-1;P.chTool=null;P.ride=0;actCd=0;input.a=input.aNew=0;mouse.aim=0;S.ko=0;QA.hush()},
well:()=>{S.hp=maxHP();S.energy=999;S.buffs=[];S.gold=1e6},
bag:L=>{S.inv=Array(36).fill(null);S.sel=0;for(const [i,n=1,q=0] of L){let m=n;while(m>0){const k=S.inv.indexOf(null);if(k<0)break;const c=Math.min(m,stackMax(ITEMS[i]));S.inv[k]={id:i,n:c,q};m-=c}}hudDirty=1},
btns:(root)=>[...(root||QA.Q()).querySelectorAll('button')].filter(b=>!b.disabled),
tap:(re,root)=>{const b=QA.btns(root).find(b=>re.test((b.textContent||'').trim()));if(!b)return 0;b.click();return 1},
run:(s,dt=.05)=>{for(let t=0;t<s;t+=dt){if(QA.calm&&(uiOpen||queue.length)){QA.popped.push(QA.words().slice(0,80));queue.length=0;closeUI(1)}clock+=dt;update(dt)}},calm:0,popped:[],step:(mx,my,n,dt=.05)=>{for(let i=0;i<n;i++){if(QA.calm&&(uiOpen||queue.length)){QA.popped.push(QA.words().slice(0,80));queue.length=0;closeUI(1)}input.mx=mx;input.my=my;clock+=dt;update(dt)}input.mx=input.my=0},
press:(s=.6)=>{actCd=0;P.swing=0;act(1);update(.03);act(0);QA.run(s)},
hold:(s=1.5,after=.6)=>{actCd=0;P.swing=0;act(1);QA.run(s);act(0);QA.run(after)},
use:()=>{const i=interactInfo();if(!i)return'';i.fn();return tr(i.label)||'?'},
label:()=>{const i=interactInfo();return i?i.label:''},
at:(m,x,y,d=0)=>{QA.reset();if(MAP.id!==m||MAP.dun)enterMap(m,x,y,d);P.x=x*16+8;P.y=y*16+8;P.dir=d;P.inv=0;npcTick=0;return MAP.id},
yard:()=>{QA.at('farm',16,16,0);const O=objs();for(let a=11;a<23;a++)for(let b=12;b<23;b++){delete O[K(a,b)];delete soil()[K(a,b)]}npcs=[];animals=[];petObj=null;P.dir=0;S.weather='sun';S.time=700},
day:(s,d,t=600)=>{S.season=s;S.day=d;S.time=t;for(const k of ['village','beach','sea','rig','farm'])delete MAPS[k];S.weather=s===3?'snow':'sun'},
night:()=>{QA.reset();const r=newDay(1);if(typeof dayStart==='function')dayStart();return r},
real:L=>{const used={};return L.map(([w,n])=>{let id=w;if(w[0]==='@'){id=Object.keys(ITEMS).find(i=>isWild(w,i)&&!used[i]&&!L.some(q=>q[0]===i));used[id]=1}return[id,n]})},
got:id=>countInv(id)+drops.filter(d=>d.id===id).reduce((a,d)=>a+(d.n||1),0),
left:()=>S.inv.reduce((a,s)=>a+(s?s.n:0),0),
meet:()=>{for(const i in NPCS)S.npc[i].met=1},
whole:()=>{S.two.wind=S.two.wind||1;S.two.dinner=1;S.town.old=1;S.seen.fetch=1;for(const m in MAPS)delete MAPS[m]},
skilled:n=>{for(const k in S.skills)S.skills[k]=XPT[n]},
each:async(L,fn,name)=>{let i=0;for(const q of L){try{const r=await fn(q,i);if(r&&r.then)await r}catch(e){QA.add(name?name(q)[0]:'crash',name?name(q)[1]:String(q.id||q),0,'CRASH '+e.message+' '+(e.stack||'').split('\\n').slice(1,4).map(s=>s.trim().replace(/\\(.*\\/(.*)\\)/,'$1')).join(' < '))}if(++i%25===0)await QA.wait(0)}}
};
OPT.hands=0;OPT.scenes=0;return 1})()`;
module.exports = async (name, fn, o = {}) => {
  const round = +process.argv[2] || 1, part = process.argv[3] || '', out = process.env.FULL_OUT || path.join(require('os').tmpdir(), 'banana-full'), t0 = Date.now(); process.env.LAB_PLAIN = '1';
  const g = await open({ seed: round * 101 + 7, scenes: 0, ...(round === 3 ? { w: 844, h: 390, touch: 1 } : { w: 1000, h: 600 }), ...o }); let rows = [], err = ''; const save = L => { const dir = path.join(out, String(round)); fs.mkdirSync(dir, { recursive: true }); fs.writeFileSync(path.join(dir, name + part + '.json'), JSON.stringify(L)); };
  try {
    await g.fresh(); await g.E(HELP); await g.E('(()=>{window.qaTexts=new Set();const plain=tr;tr=s=>{if(typeof s==="string"&&s.length>3&&qaTexts.size<30000)qaTexts.add(s);return plain(s)};return 1})()'); if (round === 2) await g.E(`(useLang('ms'),OPT.lang='ms',1)`); await g.E(`(QA.round=${round},QA.part=${JSON.stringify(part)},S.why=0,S.flags.page=1,QA.meet(),1)`);
    const helpers = []; const reopen = async (how = 'reload') => { const L = await g.E('QA.rows'); g.p.qaOld = (g.p.qaOld || []).concat(L); await g.p.reload(); await g.p.waitForTimeout(900); await g.E(HELP); await g.E(`(window.qaTexts=new Set(),QA.round=${round},S.why=0,1)`); for (const h of helpers) await g.p.evaluate(c => window.__(c), `(async()=>{${h}\n})()`); };
    const keep = setInterval(() => g.E('QA.rows').then(r => { if (r) rows = (g.p.qaOld || []).concat(r); }).catch(() => { }), 4000); const stop = async () => { clearInterval(keep); save(rows.concat([['test stopped', name + part, 0, 'it took too long and was stopped here']])); process.exit(1); }; process.on('SIGTERM', stop);
    await fn(g, { round, part, E: g.E, p: g.p, reopen, helper: async h => { helpers.push(h); await g.p.evaluate(c => window.__(c), `(async()=>{${h}\n})()`); }, run: code => g.p.evaluate(c => window.__(c), `(async()=>{${code}\n})()`) });
  } catch (e) { err = String(e.stack || e).slice(0, 600); }
  try { rows = (g.p.qaOld || []).concat(await g.E('QA.rows') || rows); } catch (e) { err += ' rows lost ' + String(e).slice(0, 200); }
  try { const T = await g.E('[...qaTexts]'), dir = path.join(out, 'texts'); fs.mkdirSync(dir, { recursive: true }); fs.writeFileSync(path.join(dir, `${round}-${name}${part}.txt`), T.map(t => t.replace(/\n/g, ' / ')).join('\n')); } catch (e) { }
  for (const e of [...new Set(g.errs)]) rows.push(['error in the page', name + part, 0, e.slice(0, 600)]); if (err) rows.push(['test stopped', name + part, 0, err]);
  save(rows);
  const bad = rows.filter(r => !r[2]); console.log(`${bad.length ? 'FAIL' : 'PASS'} ${name}${part} round ${round}: ${rows.length} things, ${bad.length} wrong, ${Math.round((Date.now() - t0) / 1000)} s`); for (const b of bad.slice(0, +process.env.SHOW || 25)) console.log('   ', b[0], '|', b[1], '|', (b[3].match(/\*\* .*? \*\*/g) || [b[3]]).join(' ').slice(0, 420));
  await g.close(); process.exit(bad.length ? 1 : 0);
};
