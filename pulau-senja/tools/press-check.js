// Walks up to every thing that stands on a map or in a room and uses it, by day and late in the evening. Nothing may throw, and everything with a name for it must answer.
// node tools/press-check.js [part 0..3] [parts]
const { open } = require('./lab'), part = +process.argv[2] || 0, parts = +process.argv[3] || 1;
(async () => {
  const g = await open({ seed: 6, scenes: 0 }), { E, p } = g; await g.fresh(); let n = 0; const bad = [], dumb = [];
  const all = await E(`(()=>{S.seen.fetch=1;S.two.dinner=1;S.two.wind=1;S.days=S.day=5;S.gold=9e5;S.deep.caves=30;for(const m in MAPDEFS)S.seen[m]=1;for(const k in MAPS)delete MAPS[k];const o=[...Object.keys(MAPDEFS)],r=new Set();for(const m of o)for(const b of getMap(m).blds)r.add('in:'+m+':'+b.k);return [...o,...[...r].filter(id=>{try{return roomOK(id)&&!!getMap(id)}catch(e){return false}})]})()`);
  for (const id of all.filter((_, i) => i % parts === part)) for (const time of [660, 1230]) {
    const L = await E(`(()=>{try{closeUI(1);queue.length=0;S.time=${time};delete MAPS['${id}'];const m='${id}'==='house'?getHouse():getMap('${id}');return m.blds.map((b,i)=>b.act||b.door!==undefined?i:-1).filter(i=>i>=0)}catch(e){return 'ERR '+e.message}})()`);
    if (typeof L === 'string') { bad.push(id + ' ' + L); continue; }
    for (const i of L) {
      const r = await E(`(()=>{let what='';try{closeUI(1);queue.length=0;closeUI(1);warping=0;S.time=${time};const m='${id}'==='house'?getHouse():getMap('${id}'),b=m.blds[${i}];if(!b)return null;what=b.k+'/'+b.act;if(MAP.id!=='${id}')enterMap('${id}',b.x,b.y+1,3);let a=null;for(let y=b.y+2;y>=b.y-(b.d||1)-1&&!a;y--)for(let x=b.x-1;x<=b.x+(b.w||1)&&!a;x++){if(solid(x,y))continue;for(const d of [3,0,1,2]){P.x=x*T+8;P.y=y*T+10;P.dir=d;mouse.aim=0;const q=interactInfo();if(q&&(a=q))break}}if(!a)return [what,'nobody'];a.fn();return [what,a.label]}catch(e){return [what,'ERR '+e.message+' '+(e.stack||'').split('\\n').slice(1,4).map(l=>l.trim().split(' ')[1]).join('<')]}})()`);
      if (!r) continue; n++; if (/^ERR/.test(r[1])) bad.push(`${id} ${r[0]}: ${r[1]}`); else if (r[1] === 'nobody' && time === 660) dumb.push(id + ' ' + r[0]); await p.waitForTimeout(15);
      if (await E('warping')) { for (let k = 0; k < 40 && await E('warping'); k++) await p.waitForTimeout(50); }
    }
  }
  console.log(`${n} things used`); if (dumb.length) console.log('no word for these (a picture only, or out of reach): ' + [...new Set(dumb)].join(', ')); for (const b of [...new Set(bad)]) console.log('FAIL ' + b); if (g.errs.length) console.log('FAIL page ' + [...new Set(g.errs)].slice(0, 5).join(' | ').slice(0, 900));
  await g.close(); console.log(bad.length || g.errs.length ? 'FAIL' : 'PASS press ' + part); process.exit(bad.length || g.errs.length ? 1 : 0);
})().catch(e => { console.log('FAIL', String(e.stack).slice(0, 500)); process.exit(1); });
