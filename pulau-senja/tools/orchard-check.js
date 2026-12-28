// Orchard pictures: every fruit, scale and sapling has its own picture, every young tree its own shape, and a sapling can still be planted, grown and picked.
// node tools/orchard-check.js [folder for pictures]
const { open } = require('./lab'), out = process.argv[2]; let bad = 0;
const run = async (name, o) => {
  const g = await open(o), { E, p } = g, ok = (t, y, x) => { console.log(name, y ? 'ok  ' : 'FAIL', t, y ? '' : JSON.stringify(x)); if (!y) bad++; }, shot = async n => { if (out) await p.screenshot({ path: `${out}/${name}-${n}.png` }); };
  await g.fresh();
  const r = await E(`(() => { const twin = L => { const m = {}, t = []; for (const [k, c] of L) { const u = c.toDataURL(); if (m[u]) t.push(m[u] + ' = ' + k); m[u] = k; } return t; }, A = Object.keys(TREES);
    return { lost: A.filter(id => !SAPS[id]), bag: twin([...A, 'rock_melon', 'lizard_scale', 'leviathan_scale'].map(id => [id, icon(id)])), sap: twin(A.map(id => [id, icon(id + '_sapling')])), small: twin(A.map(id => [id, icon(id + '_sapling', 1)])), young: [0, 2, 4].flatMap(s => twin(A.map(id => [id + s, youngTree(id, s)]))), hang: A.filter(id => { const px = c => c.getContext('2d').getImageData(0, 0, c.width, c.height).data, a = px(treeSprite('fruit', 0, id, 'l')), b = px(treeSprite('fruit', 0, id, 'f')); if (a.length !== b.length) return true; let n = 0; for (let i = 0; i < a.length; i += 4) if (a[i] !== b[i] || a[i + 1] !== b[i + 1] || a[i + 2] !== b[i + 2] || a[i + 3] !== b[i + 3]) n++; return n < 40; }) }; })()`);
  ok('every fruit tree has a sapling picture', !r.lost.length, r.lost); ok('fruit and scales all differ in the bag', !r.bag.length, r.bag); ok('saplings all differ', !r.sap.length && !r.small.length, r); ok('young trees all differ', !r.young.length, r.young); ok('every tree shows its fruit', !r.hang.length, r.hang);
  await E(`S.weather='sun';S.time=600;enterMap('farm',44,30,0);S.time=600;{const O=objs(),So=soil();for(let y=12;y<46;y++)for(let x=22;x<66;x++){delete O[K(x,y)];delete So[K(x,y)];}for(const w of Object.keys(CROPS))0;}npcs=[];animals=[];
    ['noni','soursop','breadfruit','custard_apple','cempedak'].forEach((id,i)=>objs()[K(36+i*4,27)]={t:'ftree',id,g:30,fr:3,v:i});['mango','coconut','durian','noni','jackfruit','frangipani','starfruit'].forEach((id,i)=>objs()[K(36+i*3,31)]={t:'ftree',id,g:[0,2,4,6,9,12,5][i],fr:0,v:i});
    for(const [i,s] of [3,5,9,99].entries())soil()[K(38+i*2,35)]={c:'rock_melon',g:s,w:1};P.x=48*T+8;P.y=34*T;camSnap=1;0`);
  await p.waitForTimeout(900); await shot('farm');
  await E(`P.x=36*T+8;P.y=28*T+8;P.dir=1;camSnap=1;S.inv.fill(null);give('noni_sapling',1);0`); await p.waitForTimeout(300);
  const pick = await E(`(()=>{const o=objs()[K(36,27)];for(const d of [0,1,2,3]){P.dir=d;const a=interactInfo();if(a&&a.label==='Pick fruit'){a.fn();return [o.fr,S.inv.some(i=>i&&i.id==='noni')];}}return 'nothing to pick';})()`); ok('fruit can be picked, and the tree is bare after', pick[0] === 0 && pick[1] === true, pick);
  const pl = await E(`(()=>{S.sel=S.inv.findIndex(i=>i&&i.id==='noni_sapling');const y=plant(52,37);return [y,(objs()[K(52,37)]||{}).id];})()`); ok('a sapling can be planted', pl[0] === true && pl[1] === 'noni', pl);
  await E(`S.inv.fill(null);['jackfruit','cempedak','noni','soursop','breadfruit','custard_apple','nutmeg','sapodilla','rock_melon','lizard_scale','leviathan_scale','rock_melon_seeds','mango_sapling','coconut_sapling','durian_sapling','avocado_sapling','noni_sapling','frangipani_sapling'].forEach(i=>give(i,3));openMenu('bag');0`); await p.waitForTimeout(700); await shot('bag');
  await E("closeUI(1);openMenu('mods');0"); await p.waitForTimeout(200); ok('no errors', !g.errs.length, g.errs); await g.close();
};
(async () => { await Promise.all([run('pc', { seed: 6 }), run('phone', { w: 844, h: 390, touch: 1, seed: 6 })]); console.log(bad ? 'FAIL' : 'PASS'); process.exit(bad ? 1 : 0); })().catch(e => { console.error(String(e).slice(0, 900)); process.exit(1); });
