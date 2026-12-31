// node shot.js map x y out [time] [weather] [season] [w] [h] [pre]
const {open}=require('../lab.js');
const [,,map,x,y,out,time='660',we='sun',season='0',w='1600',h='900',pre='1']=process.argv;
(async()=>{const L=await open({w:+w,h:+h,seed:3});try{await L.fresh();
await L.E(`(()=>{S.season=${season};S.time=${time};S.weather='${we}';S.pud=${we==='rain'||we==='storm'?.9:0};${pre};for(const k in MAPS)delete MAPS[k];S.seen['${map}']=1;enterMap('${map}',${x},${y});return 1})()`).catch(e=>console.log('pre',e.message));
await L.p.waitForTimeout(2500);await L.E(`(()=>{S.time=${time};S.weather='${we}';S.pud=${we==='rain'||we==='storm'?.9:0};return 1})()`);await L.p.waitForTimeout(700);
console.log(await L.E(`(()=>{let n=0,a=performance.now();for(let i=0;i<10;i++)render(.016);const t=(performance.now()-a)/10;return [ZOOM,viewW,viewH,VW,!!gpu,LQ.length,lights.length,gpu&&gpu.pages.map(p=>p.y),t|0]})()`));
await L.E(`(()=>{document.querySelectorAll('.toast,#toasts>*,.toasts>*').forEach(e=>e.remove());return 1})()`);await L.p.waitForTimeout(120);await L.p.screenshot({path:out});}catch(e){console.log('ERR',e.message)}console.log('ERRS',[...new Set(L.errs)].slice(0,8).join('\n').slice(0,1500));await L.close();})();
