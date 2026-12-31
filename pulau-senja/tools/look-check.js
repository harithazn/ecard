// Nothing on the ground may be invisible: draws every kind of object on every map with and without it, and compares the pictures.
const { open } = require('./lab');
(async () => {
  const g = await open({ seed: 5 }); await g.fresh();
  const r = await g.E(`(() => {
    const seen = {}, bad = [], rnd0 = Math.random; const shot = () => { Math.random = () => .5; clock = 10; render(0); Math.random = rnd0; return (gpu ? gpu.wcx : cx2).getImageData(0, 0, gpu ? gpu.W : cv.width, gpu ? gpu.H : cv.height).data; };
    S.time = 720; S.weather = 'sun'; const skip = { bigp: 1, px: 1 }; // the far half of something wide, drawn by its near half
    const test = (o, where) => { const id = o.t + (o.k ? ':' + o.k : '') + (['dead', 'scrap', 'rock'].includes(o.t) ? ':' + o.v : ''); if (skip[o.t] || seen[id] || o.t === 'p') return; seen[id] = where; const O = objs(), x = 43, y = 30, k = K(x, y), keep = O[k]; P.x = 47 * T; P.y = 33 * T; camSnap = 1; delete O[k]; shot(); const a = shot(); O[k] = o; const b = shot(); let n = 0; for (let i = 0; i < a.length; i += 4) if (Math.abs(a[i] - b[i]) + Math.abs(a[i + 1] - b[i + 1]) + Math.abs(a[i + 2] - b[i + 2]) > 24) n++; if (keep) O[k] = keep; else delete O[k]; if (n < 6) bad.push(id + ' on ' + where + ' (' + n + ' pixels)'); };
    paused = 1; const all = {}; for (const id of Object.keys(MAPDEFS)) { try { enterMap(id, 6, 8, 0); } catch (e) { continue; } monsters.length = 0; for (const o of Object.values(objs()).slice()) { const q = JSON.parse(JSON.stringify(o)); all[JSON.stringify([q.t, q.k, q.v])] = [q, id]; } }
    enterMap('farm', 9, 9, 0); npcs = []; animals = []; { const O = objs(); for (let y = 18; y < 42; y++) for (let x = 28; x < 60; x++) delete O[K(x, y)]; } for (const [o, id] of Object.values(all)) test(o, id); for (const k in BIG) test({ t: 'big', k, hp: 9 }, 'any map');
    for (const t of ['stump', 'ladder', 'ladderup', 'dig', 'sap']) test({ t, g: 1, v: 0, hp: 1 }, 'any map'); test({ t: 'dchest', tier: 1 }, 'caves');
    paused = 0; return { n: Object.keys(seen).length, kinds: [...new Set(Object.keys(seen).map(k => k.split(':')[0]))], bad };
  })()`);
  console.log(`${r.n} looks of ${r.kinds.length} kinds drawn: ${r.kinds.join(', ')}`); r.bad.forEach(b => console.log('INVISIBLE', b)); g.errs.forEach(e => console.log('ERROR', e));
  await g.close(); const ok = !r.bad.length && !g.errs.length && ['tree','weed','forage','rock','dchest'].every(k=>r.kinds.includes(k)); console.log(ok ? 'PASS' : 'FAIL'); process.exit(ok ? 0 : 1);
})().catch(e => { console.error(String(e).slice(0, 600)); process.exit(1); });
