// node whole-map.js map out [season] [pre]: the whole map in one picture
const {open}=require('../lab.js');
const [,,map,out,season='0',pre='1']=process.argv;
(async()=>{const L=await open({w:1400,h:1000,seed:3});try{await L.fresh();await L.p.evaluate(()=>{for(const k of Object.keys(localStorage))if(/opts/.test(k)){const o=JSON.parse(localStorage[k]||'{}');o.plainLight=1;localStorage[k]=JSON.stringify(o)}if(!Object.keys(localStorage).some(k=>/opts/.test(k)))localStorage.creek2_opts=JSON.stringify({plainLight:1})});await L.p.reload();await L.p.waitForTimeout(1200);await L.fresh();
const sz=await L.E(`(()=>{S.season=${season};S.time=660;${pre};for(const k in MAPS)delete MAPS[k];const m=getMap('${map}');return [m.w*16,m.h*16]})()`);
await L.p.setViewportSize({width:sz[0],height:sz[1]});
await L.E(`(()=>{zoomSpan=()=>[1,1];OPT.zoom=-9;S.seen['${map}']=1;resize();const m=getMap('${map}');const e=m.exits[0];enterMap('${map}',m.w>>1,m.h>>1);resize();return 1})()`);
await L.p.waitForTimeout(2500);await L.E(`(()=>{const h=document.getElementById('hud');if(h)h.style.display='none';document.querySelectorAll('body>div').forEach(d=>{if(!d.querySelector('canvas'))d.style.opacity=0});return 1})()`);await L.p.waitForTimeout(300);await L.p.screenshot({path:out});}catch(e){console.log('ERR',e.message)}console.log(map,'ERRS',[...new Set(L.errs)].slice(0,8).join('\n').slice(0,1500));await L.close();})();
