// Nothing may stand where it does not belong: no building on a road, no lamp in a road, in the sea or at a door, no tree on a path or hiding a doorway. Every outdoor place.
const { open } = require('./lab');
(async () => {
  const L = await open({ w: 900, h: 500, seed: 11 }); await L.fresh(); await L.E('S.two.wind=1;for(const m in MAPS)delete MAPS[m];0');
  const bad = await L.E(`(()=>{const out=[],road=[G.DIRT,G.STONE,G.ROAD],nm=Object.fromEntries(Object.entries(G).map(([k,v])=>[v,k]));
  const FINE=/^(statue|board|trishaw|pillar\\d|boat|greattree|rowboat|tidepole)$/; // things that belong on a square or a quay. A step or two of path under the door is fine
  const look=(id,tag)=>{enterMap(id,...(getMap(id).exits[0]?[Math.min(getMap(id).w-3,Math.max(2,getMap(id).exits[0].tx||20)),20]:[20,20]),0);const m=MAP,doors=m.blds.filter(b=>b.door!==undefined&&b.act||b.act&&b.k==='tent').map(b=>[b.x+(b.door===undefined?b.w>>1:b.door),b.y+1,b.name||b.act]);
    for(const b of m.blds){if(b.k==='fit'||b.k==='folk')continue;const t={};for(let y=b.y-b.d+1;y<=b.y;y++)for(let x=b.x;x<b.x+b.w;x++){const g=m.at(x,y);if(road.includes(g)&&!FINE.test(b.k)||g===G.WATER&&b.k==='ct')t[nm[g]]=(t[nm[g]]||0)+1}if(Object.values(t).reduce((a,c)=>a+c,0)>2)out.push(tag+': '+(b.name||b.act||b.k)+' '+[b.k,b.x,b.y,b.w,b.d]+' stands on '+JSON.stringify(t));
      for(const c of m.blds)if(m.blds.indexOf(c)>m.blds.indexOf(b)&&b.x<c.x+c.w&&c.x<b.x+b.w&&b.y-b.d<c.y&&c.y-c.d<b.y)out.push(tag+': '+(b.name||b.k)+' overlaps '+(c.name||c.k))}
    for(const [x,y] of m.lights){const g=m.at(x,y),d=doors.find(d=>Math.abs(d[0]-x)<=1&&y-d[1]>=-1&&y-d[1]<=3),i=m.blds.find(b=>x>=b.x&&x<b.x+b.w&&y>b.y-b.d&&y<=b.y);if(road.includes(g)||SOLIDG.has(g)||d||i)out.push(tag+': lamp '+[x,y]+' on '+nm[g]+(d?' at the door of '+d[2]:'')+(i?' inside '+(i.name||i.k):''))}
    for(const [x,y,n] of doors)if(m.solidSet.has(K(x,y)))out.push(tag+': door blocked '+n+' '+[x,y]);
    const O=objs();for(const k in O){const o=O[k],[x,y]=unK(k),g=m.at(x,y);if(!['tree','sap','stump'].includes(o.t))continue;if(id!=='farm'&&road.includes(g))out.push(tag+': '+o.t+' on the path '+k);const d=doors.find(d=>Math.abs(d[0]-x)<=1&&y>=d[1]&&y<=d[1]+3);if(d)out.push(tag+': '+o.t+' hides the door of '+d[2])}};
  for(const id of Object.keys(MAPNAMES))if(MAPDEFS[id]&&!['house','greenhouse','city'].includes(id))look(id,id);
  return [...new Set(out)]})()`);
  console.log(bad.slice(0, 60).join('\n')); console.log(L.errs.join('\n')); const ok = !bad.length && !L.errs.length; console.log(ok ? 'PASS everything stands in its place' : `FAIL ${bad.length}`); await L.close(); process.exit(ok ? 0 : 1);
})();
