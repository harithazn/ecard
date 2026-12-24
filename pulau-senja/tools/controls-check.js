// The hands: only the held tool works, holding casts and shoots further, the fishing ring, zoom, the boy mayor, and who can be married. Run: node tools/controls-check.js [p]
const { open } = require('./lab'), ph = process.argv[2] === 'p';
(async () => {
  const g = await open(ph ? { w: 844, h: 390, touch: 1, seed: 4 } : { seed: 4 }), { E, p } = g; await g.fresh(); let bad = 0; const wait = ms => p.waitForTimeout(ms), ok = (n, c, x = '') => { if (!c) bad++; console.log(c ? 'ok  ' : 'FAIL', n, x); };
  const hold = async (id, ms = 60) => { await E(`S.sel=S.inv.findIndex(s=>s&&s.id==='${id}');S.energy=100;act(1);0`); await wait(ms); await E('act(0);0'); await wait(480); };
  await E(`window.quiet=()=>{npcs=[];bugs=[];if(petObj)petObj.x=0;for(const k in objs())delete objs()[k];};quiet();P.x=46*T+8;P.y=32*T+12;P.dir=0;S.inv[10]={id:'palm_slingshot',n:1,q:0};0`);
  // [thing, what opens it]
  for (const [n, o, tools] of [['tree', "{t:'tree',k:'palm',hp:9}", ['axe_0']], ['rock', "{t:'rock',v:0,c:'999',hp:9}", ['pick_0']], ['weed', "{t:'weed',v:0,hp:1}", ['axe_0', 'pick_0', 'sickle_0', 'farm_parang']], ['twig', "{t:'twig',v:0,hp:1}", ['axe_0', 'farm_parang']]]) {
    const did = []; for (const t of ['hoe_0', 'can_0', 'axe_0', 'pick_0', 'sickle_0', 'net_0', 'rod_0', 'farm_parang', 'kangkung_seeds']) { await E(`quiet();P.x=46*T+8;P.y=32*T+12;P.dir=0;objs()[K(46,33)]=${o};fishing=null;0`); const a = await E('objs()[K(46,33)].hp'); await hold(t); if ((await E('(objs()[K(46,33)]||{hp:0}).hp')) < a) did.push(t); }
    ok(`${n} only gives way to ${tools.join(', ')}`, did.sort().join() === tools.slice().sort().join(), did.join());
  }
  await E("quiet();objs()[K(46,33)]={t:'tree',k:'palm',hp:9};S.sel=S.inv.findIndex(s=>s&&s.id==='hoe_0');0"); await wait(150); ok('the button says what is needed', await E("$('#actB span').textContent") === 'Need axe'); if (ph) ok('and the words fit the button', await E("(()=>{const a=$('#actB').getBoundingClientRect(),b=$('#actB span').getBoundingClientRect();return b.width<=a.width-8&&b.height<=a.height-8})()"));
  // casting
  await E(`(()=>{let b=null;for(let y=3;y<MAP.h-9;y++)for(let x=3;x<MAP.w-3;x++){if(MAP.at(x,y)===G.WATER||solid(x,y))continue;let n=0;while(MAP.at(x,y+1+n)===G.WATER)n++;if(!b||n>b[2])b=[x,y,n];}P.x=b[0]*T+8;P.y=b[1]*T+12;P.dir=0;return 0})()`); const far = []; for (const ms of [40, 520, 1200]) { await hold('rod_0', ms); far.push(await E('fishing?fishing.far:0')); await E('fishing=null;0'); } ok('holding longer casts further', far[0] >= 1 && far[0] < far[1] && far[1] < far[2], far.join(' '));
  // the ring: a steady hand lands an easy fish and a hard one, doing nothing loses it
  const hard = await E('Object.values(FISH).find(f=>f.diff===9).id'), v = []; for (const [id, play] of [['sardine', 1], [hard, 1], ['sardine', 0]]) {
    await E(`S.inv[11]=null;fishing={st:'bite',x:P.x,y:P.y+40,t:9,tool:ITEMS.rod_0,id:'${id}'};fishPress();0`); v.push(await E('reel.v')); const n = await E(`countInv('${id}')`), t0 = Date.now(); let green = 0; while (await E('!!reel') && Date.now() - t0 < 25000) { if (play) await E('(()=>{const r=reel;if(r)act(r.c+1.5>r.r+r.rv*.06?1:0);return 0})()'); green |= await E('reel&&reel.fit?1:0'); await wait(35); } await E('act(0);0'); await wait(1300); // the fish leaps into his hands before its picture opens
   
    ok(play ? `${id} comes in with a steady hand` : 'a fish nobody holds gets away', (await E(`countInv('${id}')`) > n) === !!play && (!play || green), ((Date.now() - t0) / 1000).toFixed(1) + 's'); await E('closeUI(1);queue.length=0;closeUI(1);fishing=null;0'); }
  ok('a harder fish has a faster ring', v[1] > v[0] * 1.8, v.map(x => x.toFixed(1)).join(' '));
  // shooting
  await E("P.dir=3;0"); const sh = []; for (const ms of [60, 1200]) { await E("shots=[];S.sel=S.inv.findIndex(s=>s&&s.id==='palm_slingshot');act(1);0"); await wait(ms); await E('act(0);0'); for (let i = 0; i < 25 && !await E('shots.length'); i++) await wait(16); sh.push(await E('shots.length?Math.hypot(shots[0].vx,shots[0].vy)*shots[0].life:0')); await wait(800); } ok('holding longer shoots further', sh[0] > 0 && sh[1] > sh[0] * 1.8, sh.map(x => x.toFixed(2)).join(' '));
  // zoom
  if (ph) { const c = await p.context().newCDPSession(p), send = (type, a) => c.send('Input.dispatchTouchEvent', { type, touchPoints: a.map(([x, y], id) => ({ x, y, id })) }), pinch = async (a, b) => { const at = d => [[422 - d, 160], [422 + d, 160]]; await send('touchStart', at(a).slice(0, 1)); await send('touchStart', at(a)); for (let i = 1; i <= 8; i++) { await send('touchMove', at(a + (b - a) * i / 8)); await wait(20); } await send('touchEnd', []); await wait(250); };
    const at = await E('[P.x,P.y]'), z = [await E('ZOOM')]; await pinch(40, 100); z.push(await E('ZOOM')); await pinch(140, 60); z.push(await E('ZOOM')); ok('pinching zooms in and out', z[1] > z[0] && z[2] < z[1], z.join(' ')); ok('and does not walk or swing', JSON.stringify(await E('[P.x,P.y]')) === JSON.stringify(at) && !await E('input.a') && await E('P.swing<=0'));
  } else { await E("openMenu('options');0"); await wait(150); const s = p.locator('[data-k=zoom]'), z = []; for (const x of ['2', '5']) { await s.fill(x); z.push(await E('ZOOM')); } ok('the zoom slider works', z.join() === '2,5', z.join(' ')); await E('setZoom(zoomBase);saveOpts();closeUI(1);0'); }
  // the mayor and the marriages
  ok('an old look becomes a boy', await E("(()=>{const L=boyLook({hs:'twin',dress:1,scarf:'e8574a',flower:'fff',out:'kebaya'});return !BOYHAIR[L.hs]&&!L.dress&&!L.scarf&&!L.flower&&L.out!=='kebaya'})()")); ok('no choice in the mirror undoes that', await E('HAIRS.every(([k])=>!BOYHAIR[k])')); ok('surprise looks stay boyish', await E("(()=>{for(let i=0;i<300;i++){const o={};surpriseLook(o);if(BOYHAIR[o.hs]||o.dress||o.scarf||o.flower)return 0}return 1})()"));
  const w = await E("Object.keys(FANCY).filter(suits).map(k=>[k,voiceOf(k)])"); ok('only women can be married', w.length > 25 && w.every(([k, v]) => v === 'voice_woman'), w.length + ' women');
  ok('an old marriage to a man is kept', await E("(()=>{const a=S.spouse;S.spouse='kai';const r=suits('kai');S.spouse=a;return r&&!suits('kai')})()"));
  g.errs.slice(0, 6).forEach(e => console.log('ERROR', e)); console.log(bad || g.errs.length ? 'FAIL' : 'PASS'); await g.close();
})();
