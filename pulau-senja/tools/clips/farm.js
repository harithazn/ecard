// Calm clips from the farm. node farm.js film|look FOLDER [name,...]
const { film } = require('./rig'), fs = require('fs'), path = require('path');
const FARM = fs.readFileSync(path.join(__dirname, 'old-farm.page.js'), 'utf8');
const C = exports.CLIPS = {
  // the farm from above, to look at while building it
  farm: { s: `oldFarm('pumpkin',2,11,990);clip.quiet();clip.zoom(1.75,1);clip.roll();for(const [x,y] of [[15,20],[17,31]]){clip.look(x,y);await clip.sec(.4);clip.quiet();await clip.shot()}clip.zoom(1.15,1);clip.look(15,20);await clip.sec(.4);await clip.shot();clip.stop()` },
  // fifty pumpkins, one after the other, nobody is in a hurry
  harvest: { secs: 150, s: `OPT.vol.music=.42;OPT.vol.sfx=1;OPT.vol.amb=.8;OPT.vol.steps=.7;gainXP=()=>{};const ROWS=${process.env.ROWS || 10};oldFarm('pumpkin',2,11,1000);S.inv=Array(36).fill(null);S.ship=[];clip.quiet();
    const mid=FX+2,cam=(x,y)=>{window.CT=[x*16+8,y*16+8];clip.goal=[...CT,.05];camSnap=1};
    clip.zoom(1.75,1);clip.at(mid,FY+11,3);if(petObj){petObj.x=(mid+2)*16;petObj.y=(FY+11)*16}cam(mid,FY+5);await clip.sec(.6);await clip.music('night',9);thirsty();
    clip.cap('*50* pumpkins.');clip.roll();await clip.sec(2.4);await clip.shot();clip.cap('No hurry.');clip.glide(1.02,4.4);await clip.sec(1);clip.drift(mid,FY+8,.03);await clip.walk(FX,FY+10,3);await clip.sec(1.6);clip.cap();await clip.sec(.9);await clip.shot();
    let n=0;const N=ROWS*5;for(let r=0;r<ROWS;r++){const y=FY+9-r;for(let i=0;i<5;i++){const x=r%2?FX+4-i:FX+i;n++;if(n>1)await clip.walk(x,y+1,3);if(n===14)clip.glide(1.3,3);if(n===24)clip.glide(.82,3),thirsty();if(n===36)clip.glide(1.15,3);
      if(n===N){clip.glide(.62,1.6);clip.drift(x,y+.2,.05);clip.count();clip.cap('The *last one*.');await clip.sec(2);await clip.shot();clip.cap()}else clip.drift(mid,y-1,.045);
      P.dir=3;await clip.sec(.1);harvest(x,y);picks.length=0;await clip.sec(.26);clip.count('<b>'+n+'</b>');if([1,7,24,38].includes(n))await clip.shot();await clip.sec(n===N?1.7:.4);S.time=Math.min(1112,S.time+2)}}
    await clip.shot();clip.count();clip.glide(1.5,3.4);clip.drift(mid,FY+3,.04);meDo('stretch');await clip.sec(3.6);await clip.shot();clip.stop();
    clip.log(S.inv.filter(Boolean).map(s=>s.n+' '+s.id+' '+s.q));openShipping();await clip.sec(.2);clip.cap('Into the *crate*.',1);clip.roll();await clip.sec(1.4);for(let g=0;g<6;g++){const i=S.inv.findIndex(s=>s&&s.id==='pumpkin');if(i<0)break;clip.tap('[data-k="b'+i+'"]');await clip.sec(.9)}const sum=S.ship.reduce((a,s)=>a+shipValue(s.id,s.q,s.n),0);clip.cap('*'+fmt(sum)+'* coins',1);sfx('coin');await clip.sec(2.2);await clip.shot();clip.stop();closeUI(1);clip.quiet();
    clip.cap();S.time=1165;refreshLights();clip.zoom(1.35,1);clip.at(FX,14,0);if(petObj){petObj.x=(FX+1)*16;petObj.y=14*16}cam(mid,FY-1);await clip.sec(.5);clip.roll();clip.glide(1.75,5);clip.drift(mid,FY+3,.02);await clip.sec(1.2);meDo('joy');await clip.sec(1);clip.end('Banana\\n*Creek* 2','Take your time');await clip.sec(1.4);await clip.shot();await clip.sec(2);clip.drifting=0;` },
};
if (require.main === module) { const [, , how = 'look', dir = '.', only = ''] = process.argv; fs.mkdirSync(dir, { recursive: true }); (async () => { for (const t of only ? only.split(',') : Object.keys(C)) await film(t, FARM + C[t].s, { secs: C[t].secs || 60, ...(how === 'look' ? { still: path.join(dir, t + '.jpg') } : { out: path.join(dir, t + '.mp4') }) }); })(); }
