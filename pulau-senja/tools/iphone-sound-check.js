// Sound where a phone makes trouble: a page that silently stops the sound helper, and a phone call in the middle of a song. Run: node tools/iphone-sound-check.js
const { open } = require('./lab');
(async () => {
  let bad = 0; const ok = (n, c, x = '') => { if (!c) bad++; console.log(c ? 'ok  ' : 'FAIL', n, x); };
  await Promise.all([0, 1].map(async deaf => {
    const g = await open({ w: 844, h: 390, touch: 1, seed: 4 }), { E, p } = g; if (deaf) await p.evaluate(() => { window.Worker = class { postMessage() {} terminate() {} }; }); // never answers, never complains
    await p.touchscreen.tap(400, 40); await p.waitForTimeout(400); await E('audioOn();0'); await g.fresh(); ok('sound is on' + (deaf ? ', helper stopped' : ''), await E("AC&&AC.state==='running'"));
    const silent = []; for (const id of ['beach', 'mist', 'wedding', 'night']) { await E(`stopSong(.01);restT=99;setTune('');playSong('${id}',1);0`); let t = 0; for (; t < (deaf ? 150 : 100) && !await E('song&&song.t0&&song.i>0'); t++) await p.waitForTimeout(100); if (!await E('song&&song.t0&&song.i>0')) silent.push(id); }
    ok('every song tried starts' + (deaf ? ' without the helper' : ''), !silent.length, silent.join(' '));
    if (!deaf) { await E('AC.suspend().then(()=>0)'); await E("Object.defineProperty(AC,'state',{get(){return window.back?'running':'interrupted'},configurable:true});AC.resume=()=>{window.back=1;return Promise.resolve()};0"); await p.touchscreen.tap(400, 200); await p.waitForTimeout(200); ok('a touch brings the sound back after a call', await p.evaluate(() => !!window.back)); }
    g.errs.slice(0, 5).forEach(e => { bad++; console.log('ERROR', e); }); await g.close();
  }));
  console.log(bad ? 'FAIL' : 'PASS');
})();
