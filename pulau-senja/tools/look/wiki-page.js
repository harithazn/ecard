// node wshot.js out.png W H page... : pages side by side
const path=require('path'),{chromium}=require('playwright');const [,,out,W,H,...P]=process.argv;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:+W,height:+H},deviceScaleFactor:1}),errs=[];p.on('pageerror',e=>errs.push(String(e)));
await p.goto('file://'+path.resolve('dist/wiki.html'));await p.waitForSelector('.hero,h1',{timeout:60000});await p.waitForTimeout(1500);if(process.env.MS)await p.click('#langB'),await p.waitForTimeout(1500);
for(let i=0;i<P.length;i++){await p.evaluate(h=>{location.hash='#'+h},P[i]);await p.waitForTimeout(700);if(process.env.Y)await p.evaluate(y=>scrollTo(0,y),+process.env.Y);if(process.env.OPEN)await p.evaluate(()=>document.querySelectorAll('details').forEach(d=>d.open=true));await p.waitForTimeout(400);await p.screenshot({path:out.replace('.png','_'+i+'.png')});}
console.log('errors',errs.slice(0,5));await b.close();})();
