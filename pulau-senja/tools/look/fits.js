// every outdoor map: do houses overlap, can you walk from the way in to every door, exit and lamp
const {open}=require('../lab.js');
(async()=>{const L=await open({w:900,h:600,seed:3});await L.fresh();
for(const id of ['village','farm','beach','jungle','mountain','mangrove','sea','rig','under'])console.log(id,await L.E(`(()=>{const out=[];let m;try{enterMap('${id}',0,0);m=MAP}catch(e){return 'ERR '+e.message}
const B=m.blds.filter(b=>!b.cond||b.cond());for(let i=0;i<B.length;i++)for(let j=i+1;j<B.length;j++){const a=B[i],b=B[j];if(a.x<b.x+b.w&&b.x<a.x+a.w&&a.y>b.y-b.d&&b.y>a.y-a.d)out.push('OVER '+a.k+'+'+b.k)}
for(const b of B){if(b.x<0||b.x+b.w>m.w)out.push('EDGE '+b.k+' '+b.x+'..'+(b.x+b.w));const bad=new Set();for(let y=0;y<b.d;y++)for(let x=0;x<b.w;x++){const t=m.at(b.x+x,b.y-y);if([G.WATER,G.CLIFF].includes(t))bad.add(t===G.WATER?'water':'cliff')}if(bad.size&&b.wall)out.push('ON '+[...bad]+' '+b.k)}
const free=(x,y)=>x>=0&&y>=0&&x<m.w&&y<m.h&&!m.solidSet.has(K(x,y))&&![G.WATER,G.CLIFF].includes(m.at(x,y));const e=m.exits[0]||{x:m.w>>1,y:m.h-4,w:1,h:1};let q=[];for(let y=0;y<m.h;y++)for(let x=0;x<m.w;x++)if(x>=e.x-1&&x<=e.x+e.w&&y>=e.y-1&&y<=e.y+e.h&&free(x,y))q.push([x,y]);const seen=new Set(q.map(p=>K(...p)));while(q.length){const [x,y]=q.pop();for(const [a,b] of [[1,0],[-1,0],[0,1],[0,-1]])if(free(x+a,y+b)&&!seen.has(K(x+a,y+b))){seen.add(K(x+a,y+b));q.push([x+a,y+b])}}
for(const b of B)if(b.door!==undefined&&!seen.has(K(b.x+b.door,b.y+1)))out.push('NOWAY '+b.k+' '+(b.x+b.door)+','+(b.y+1));
for(const x of m.exits){let ok=0;for(let y=x.y-1;y<=x.y+x.h;y++)for(let i=x.x-1;i<=x.x+x.w;i++)if(seen.has(K(i,y)))ok=1;if(!ok)out.push('NOEXIT '+(x.to||x.map||JSON.stringify(x)))}
for(const [x,y] of m.lights||[])if(B.some(b=>x>=b.x&&x<b.x+b.w&&y<=b.y&&y>b.y-b.d))out.push('LAMP in house '+x+','+y);
for(const p of m.props||[])if(B.some(b=>p.tx>=b.x&&p.tx<b.x+b.w&&p.ty<=b.y&&p.ty>b.y-b.d))out.push('PROP in house '+p.k);
return out.join(' | ')||'fine'})()`));
console.log('ERRS',[...new Set(L.errs)].slice(0,5).join('\n').slice(0,600));await L.close()})()
