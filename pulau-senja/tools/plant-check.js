// Every crop, every dish and every other thing drawn by hand must have its own picture, different in shape and pattern and not only in colour, and every plant a narrow foot.
const { open } = require('./lab');
(async () => {
  const g = await open({ seed: 5 }); await g.fresh();
  const r = await g.E(`(() => {
    const bad = [], px = c => c.getContext('2d').getImageData(0, 0, c.width, c.height);
    // grey pattern with the overall lightness taken out, so a recoloured copy scores near zero
    const grey = c => { const { data: d, width: w, height: h } = px(c), v = new Float32Array(w * h).fill(NaN); let s = 0, q = 0, n = 0; for (let i = 0; i < w * h; i++) if (d[i * 4 + 3]) { v[i] = d[i * 4] * .3 + d[i * 4 + 1] * .59 + d[i * 4 + 2] * .11; s += v[i]; q += v[i] ** 2; n++; } const m = s / n, sd = Math.sqrt(q / n - m * m) || 1; return { n, v: v.map(x => (x - m) / sd) }; };
    const near = (list, what) => { const G = list.map(([id, c]) => [id, grey(c)]), out = []; for (const [id, a] of G) if (a.n < 40) bad.push(what + ' ' + id + ' is nearly empty'); for (let i = 0; i < G.length; i++) for (let j = 0; j < i; j++) { const a = G[i][1].v, b = G[j][1].v; let u = 0, d = 0; for (let k = 0; k < a.length; k++) { const x = isNaN(a[k]), y = isNaN(b[k]); if (x && y) continue; u++; d += x || y ? 1 : Math.min(1, Math.abs(a[k] - b[k]) / 2); } out.push([+(d / u).toFixed(3), G[j][0], G[i][0]]); } out.sort((x, y) => x[0] - y[0]); for (const o of out) if (o[0] < .12) bad.push(what + ' look alike: ' + o.join(' ')); return out.slice(0, 5); };
    const C = Object.keys(CROPS), D = Object.keys(DISHES);
    for (const id of C) { if (!CROPART[id] || !PLANTS[id]) bad.push(id + ' has no drawing of its own'); for (let st = 0; st < 5; st++) cropSprite(id, st, 4); const s = cropSprite(id, 4, 4), { data: d } = px(s); let a = 99, b = -1; for (let y = PBY - 3; y < PLH; y++) for (let x = 0; x < PLW; x++) if (d[(y * PLW + x) * 4 + 3]) { a = Math.min(a, x); b = Math.max(b, x); } if (b - a > 14) bad.push(id + ' foot is ' + (b - a + 1) + ' wide'); if (grey(cropSprite(id, 3, 4)).n > grey(s).n * 1.35) bad.push(id + ' shrinks when ripe'); }
    for (const id of D) if (!DISHART[id]) bad.push(id + ' has no drawing of its own');
    const pics = l => l.map(id => [id, icon(id)]);
    const res = { crops: near(pics(C), 'crops'), plants: near(C.map(id => [id, cropSprite(id, 4, 4)]), 'plants'), dishes: near(pics(D), 'dishes'), things: near(pics(Object.keys({ ...WILDART, ...THINGART, ...WEARART }).filter(id => !/_bar$/.test(id))), 'things') };
    for (const id of Object.keys({ ...WILDART, ...THINGART, ...WEARART })) { if (!ITEMS[id]) bad.push(id + ' has a drawing but is no item'); else if (grey(icon(id, 1)).n < 20) bad.push(id + ' small picture is empty'); }
    for (const k of Object.keys(DECART)) for (let v = 0; v < 8; v++) if (grey(decorSprite(k, v, '4aa83a')).n < 12) bad.push('ground plant ' + k + v + ' is empty');
    { const W = [0, 1, 2, 3, 4, 5].map(v => ['weed' + v, weedSprite(v)]); res.weeds = near(W, 'weeds'); }
    for (const it of Object.values(ITEMS)) if (CROPS[it.id] || DISHES[it.id] || it.grows) if (grey(icon(it.id, 1)).n < 20) bad.push(it.id + ' small picture is empty');
    // a mod crop borrows the look of the crop it names
    CROPS.zz_test = { ...CROPS.tomato, id: 'zz_test', like: 'tomato', c1: '4a6af0' }; if (grey(cropSprite('zz_test', 4, 4)).n < 100) bad.push('mod crop is empty'); delete CROPS.zz_test;
    return { n: [C.length, D.length], res, bad };
  })()`);
  console.log(`${r.n[0]} crops, ${r.n[1]} dishes. Closest pairs (0 = same shape):`); for (const k in r.res) console.log(' ', k, r.res[k].map(x => x.join(' ')).join(' | '));
  r.bad.forEach(b => console.log('BAD', b)); g.errs.forEach(e => console.log('ERROR', e)); await g.close();
  const ok = !r.bad.length && !g.errs.length; console.log(ok ? 'PASS' : 'FAIL'); process.exit(ok ? 0 : 1);
})().catch(e => { console.error(String(e).slice(0, 600)); process.exit(1); });
