// ---------- world sprites ----------
// placeable objects, drawn on 16 px wide (or 32) canvases, anchored at bottom centre
const PLACED = {
  f_chair(p, a, b) { p.box(4, 4, 8, 9, a).rect(5, 5, 6, 6, tone(a, -1)).line(6, 5, 6, 10, a).line(9, 5, 9, 10, a).box(3, 13, 10, 4, b).rect(3, 17, 2, 5, a).rect(11, 17, 2, 5, a); },
  f_table(p, a, b) { p.box(1, 7, 14, 7, a).rect(3, 8, 10, 4, tone(a, 1)).rect(5, 9, 6, 2, b).rect(1, 14, 14, 2, tone(a, -1)).rect(2, 16, 2, 6, a).rect(12, 16, 2, 6, a); },
  f_floorlamp(p, a, b) { p.poly([[4, 1], [12, 1], [14, 8], [2, 8]], b, (x) => tone(b, x < 6 ? 2 : 1)); p.rect(7, 8, 2, 12, a).ell(7.5, 20, 4, 1.6, a); },
  f_bed(p, a, b) { p.box(1, 2, 14, 5, a).rect(2, 6, 12, 4, 'fff').rect(3, 7, 4, 2, 'dde').rect(9, 7, 4, 2, 'dde').box(1, 10, 14, 10, b).line(1, 13, 14, 13, a).rect(1, 20, 14, 2, a); for (let x = 3; x < 14; x += 3) p.set(x, 16, a).set(x + 1, 18, a); },
  f_rug(p, a, b) { p.rect(0, 8, 16, 14, a).rect(1, 9, 14, 12, b).rect(2, 10, 12, 10, a); p.poly([[8, 10], [13, 15], [8, 20], [3, 15]], b).poly([[8, 12], [11, 15], [8, 18], [5, 15]], a); },
  f_shelf(p, a, b) { p.box(1, 1, 14, 21, a); for (let r = 0; r < 3; r++) { p.rect(2, 3 + r * 6, 12, 5, tone(a, -2)); for (let x = 2; x < 13; x += 2) p.rect(x, 4 + r * 6 + (hash2(x, r) > .5 ? 1 : 0), 2, 4 - (hash2(x, r) > .5 ? 1 : 0), [b, 'c54', '48a', 'fd8', '6a5'][Math.floor(hash2(x, r, 2) * 5)]); } },
  f_screen(p, a, b) { [[0, 0], [5, 2], [10, 0]].forEach(([x, y]) => p.box(x, 2 + y, 6, 18, a).rect(x + 1, 4 + y, 4, 13, b).line(x + 2, 6 + y, x + 3, 14 + y, tone(b, -2)).set(x + 1, 8 + y, 'fff')); },
  f_planter(p, a, b) { leafAt(p, 7, 14, -.7, -.7, 9, '3a4', 2); leafAt(p, 8, 14, .7, -.7, 9, '4b4', 2); leafAt(p, 7.5, 14, 0, -1, 12, '5c5', 2.2); p.poly([[3, 14], [13, 14], [11, 22], [5, 22]], a, (x) => tone(a, x < 6 ? 1 : x > 10 ? -1 : 0)).rect(3, 14, 10, 2, b); },
  f_stool(p, a, b) { p.poly([[2, 12], [14, 12], [11, 17], [14, 22], [2, 22], [5, 17]], a, (x) => tone(a, x < 6 ? 1 : x > 10 ? -1 : 0)).ell(7.5, 12, 6, 2.4, b).line(4, 18, 11, 18, b); },
  f_cabinet(p, a, b) { p.box(1, 4, 14, 17, a).rect(2, 6, 6, 13, tone(a, 1)).rect(8, 6, 6, 13, a).rect(7, 6, 1, 13, tone(a, -2)).set(6, 12, b).set(9, 12, b).rect(0, 3, 16, 2, b).ell(5, 1.5, 1.6, 2, b); },
  f_aquarium(p, a, b) { p.rect(1, 4, 14, 11, '5bd').rect(1, 4, 14, 1, 'dff').rect(2, 13, 12, 2, 'ec9').line(4, 13, 5, 8, '4a4').line(11, 13, 10, 9, '3a4').rect(5, 9, 3, 2, 'f84').set(8, 9, 'f84').set(8, 10, 'f84').rect(9, 6, 2, 1, 'fd4').box(0, 15, 16, 7, a).rect(0, 3, 16, 1, b); },
  f_shrine(p, a, b) { p.poly([[0, 7], [8, 0], [16, 7]], b).box(2, 7, 12, 10, a).rect(5, 9, 6, 7, '311').ell(7.5, 13, 1.6, 2, 'fd4').box(1, 17, 14, 3, a).rect(3, 20, 2, 2, a).rect(11, 20, 2, 2, a); },
  chest(p, a, b) { p.box(1, 11, 14, 10, a).ell(7.5, 10, 7, 4, a).rect(1, 11, 14, 1, tone(a, -3)).rect(3, 7, 1, 14, b).rect(12, 7, 1, 14, b).rect(6, 11, 4, 4, b).set(7, 13, '222'); },
  m_pot(p, a, b) { p.ell(7.5, 15, 6.4, 6, a).rect(4, 7, 8, 3, b).ell(7.5, 7, 4, 1.4, tone(b, 1)).line(2, 15, 13, 15, b).ell(5, 12, 1, 2, tone(a, 2), 1); },
  m_press(p, a, b) { p.box(2, 16, 12, 6, a).rect(3, 4, 2, 12, a).rect(11, 4, 2, 12, a).box(2, 2, 12, 3, a).rect(7, 1, 2, 9, 'aab').box(5, 10, 6, 5, b).set(8, 15, b); },
  m_rack(p, a, b) { p.rect(1, 5, 2, 17, a).rect(13, 5, 2, 17, a); for (const y of [6, 11, 16]) { p.rect(1, y, 14, 1, b); for (let x = 3; x < 13; x += 3) p.rect(x, y + 1, 2, 2, ['e84', 'fd6', '7b4'][(x + y) % 3]); } },
  m_still(p, a, b) { p.ell(5.5, 16, 5, 5, a).rect(4, 6, 3, 6, a).line(6, 6, 12, 5, a, 2).line(12, 5, 12, 13, a, 2).box(9, 14, 6, 8, b).ell(4, 14, 1.2, 1.2, 'fff', 1); },
  m_frame(p, a, b) { p.rect(1, 4, 14, 2, a).rect(1, 4, 2, 18, a).rect(13, 4, 2, 18, a).rect(1, 19, 14, 2, a); for (let i = 0; i < 9; i++) p.ell(4 + i, 8 + Math.sin(i / 8 * 3.14) * 6, 1.2, 1.2, i % 2 ? b : 'fd6'); },
  m_furnace(p, a, b) { p.ell(7.5, 13, 7, 8, a).rect(5, 1, 5, 6, a).rect(5, 1, 5, 1, tone(a, 1)).ell(7.5, 17, 3.6, 3.4, '211', 1).ell(7.5, 18, 2.4, 2, 'f73', 1).ell(7.5, 19, 1.2, 1, 'fe5', 1).line(2, 12, 4, 12, b).line(10, 10, 13, 10, b); },
  m_kiln(p, a, b) { p.ell(7.5, 15, 7, 7, a).ell(7.5, 9, 3, 1.6, b).rect(5, 17, 5, 5, '211').rect(6, 19, 3, 3, 'e52').line(3, 13, 6, 11, b); },
  m_hive(p, a, b) { p.box(2, 6, 12, 7, a).box(2, 13, 12, 7, tone(a, -1)).rect(1, 4, 14, 2, b).rect(6, 16, 4, 2, '321').rect(3, 20, 2, 2, b).rect(11, 20, 2, 2, b).set(4, 9, 'fe8').set(12, 3, '321').set(13, 2, 'fd4'); },
  m_barrel(p, a, b) { p.ell(7.5, 13.5, 6.2, 8.4, a).rect(3, 5, 10, 2, tone(a, 1)).rect(2, 9, 12, 2, b).rect(2, 17, 12, 2, b).line(6, 6, 6, 21, tone(a, -1)).line(10, 6, 10, 21, tone(a, -1)).ell(7.5, 5, 5, 1.6, tone(a, 1)); },
  m_loom(p, a, b) { p.rect(1, 2, 2, 20, a).rect(13, 2, 2, 20, a).rect(1, 2, 14, 2, a).rect(1, 17, 14, 2, a); for (let x = 3; x < 13; x++) p.line(x, 4, x, 16, x % 2 ? b : tone(b, -1)); for (let y = 11; y < 16; y += 2) p.rect(3, y, 10, 1, 'c44'); },
  m_table(p, a, b) { p.box(1, 10, 14, 3, a).rect(2, 13, 2, 9, a).rect(12, 13, 2, 9, a).rect(3, 8, 10, 10, b); for (let x = 4; x < 13; x += 3) p.set(x, 10, 'fff').set(x + 1, 13, 'fff').set(x, 16, 'fff'); p.box(10, 5, 4, 4, '864').set(12, 5, '48c'); },
  m_house(p, a, b) { p.box(2, 9, 12, 13, a).poly([[0, 9], [8, 1], [16, 9]], b).rect(5, 13, 6, 9, tone(a, -2)).line(6, 14, 6, 18, 'fa6').line(9, 14, 9, 18, 'fa6').set(8, 0, 'ccc'); },
  m_mill(p, a, b) { p.ell(7.5, 17, 7, 4.4, a).ell(7.5, 12, 5.6, 3.6, b).rect(2, 11, 11, 2, a).line(8, 10, 13, 3, 'a63', 2).ell(7, 11, 1.4, .8, '222', 1); },
  m_box(p, a, b) { p.box(2, 6, 12, 16, a).rect(4, 8, 8, 4, '233'); p.line(6, 15, 9, 14, b).line(9, 14, 10, 18, b).line(10, 18, 5, 18, b).line(5, 18, 6, 15, b).set(12, 7, 'f55'); },
  m_crystal(p, a, b) { const q = new Px(16, 16); ICON.crystal(q, b, 'fff'); p.box(1, 16, 14, 6, a).blit(q, 0, 2).rect(1, 16, 14, 1, tone(a, 2)); },
  m_log(p, a, b) { p.ell(7.5, 17, 7, 4.4, a).ell(2, 17, 2, 3.4, tone(a, 2)); [[5, 11], [9, 10], [12, 13]].forEach(([x, y]) => p.rect(x, y, 2, 4, 'fed').ell(x + .5, y, 2, 1.4, b)); },
  m_trap(p, a, b) { p.ell(7.5, 15, 7, 6, a); for (let i = 2; i < 14; i += 2) p.line(i, 10, i, 20, tone(a, -2)); p.ell(7.5, 15, 2.6, 2.6, '222', 1).line(12, 10, 14, 4, b).ell(14, 3, 1.4, 1.4, 'e44'); },
  sprk(p, a, b) { p.ell(7.5, 19, 5, 2.6, tone(a, -1)).rect(6, 11, 3, 8, a).ell(7.5, 11, 4, 2, a).set(3, 9, b).set(12, 9, b).set(7, 8, b).set(5, 7, b).set(10, 7, b); },
  scare(p, a, b) { p.rect(7, 8, 2, 14, '853').rect(1, 11, 14, 2, '853').poly([[3, 10], [13, 10], [12, 18], [4, 18]], b).ell(7.5, 6, 3.4, 3.4, a).poly([[7.5, 0], [14, 5], [1, 5]], 'db7').set(6, 6, '222').set(9, 6, '222').line(6, 8, 9, 8, '732').set(1, 13, a).set(14, 13, a); },
  torch_item(p, a, b) { p.rect(7, 11, 2, 11, a).rect(7, 14, 2, 1, tone(a, -2)).ell(7.5, 8, 2.8, 3.4, 'f73').ell(7.5, 9, 1.6, 2, b, 1).set(7, 3, 'f73'); },
  lantern(p, a, b) { p.poly([[2, 7], [7.5, 2], [13, 7]], a).box(4, 7, 8, 6, a).rect(6, 8, 4, 4, b).rect(6, 13, 4, 6, a).box(3, 19, 10, 3, a); },
  paperlamp(p, a, b) { p.rect(7, 2, 1, 3, '532').ell(7.5, 10, 5, 5.4, a); p.line(5, 6, 5, 14, tone(a, 1)).line(10, 6, 10, 14, tone(a, -1)).rect(5, 4, 5, 1, b).rect(5, 15, 5, 1, b).line(7, 16, 7, 20, b); },
  fence(p, a, b) { p.rect(2, 8, 3, 14, a).rect(11, 8, 3, 14, a).rect(2, 8, 1, 14, tone(a, 1)).rect(11, 8, 1, 14, tone(a, 1)).rect(0, 11, 16, 2, b).rect(0, 17, 16, 2, b); },
  campfire(p, a, b) { for (let i = 0; i < 8; i++) { const an = i / 8 * TAU; p.ell(7.5 + Math.cos(an) * 6, 18 + Math.sin(an) * 3, 1.5, 1.3, '998'); } p.line(3, 19, 12, 15, a, 2).line(3, 15, 12, 19, a, 2).ell(7.5, 13, 3, 4, b).ell(7.5, 14, 1.6, 2.4, 'fe5', 1).set(7, 7, b); },
  shipbox(p, a, b) { p.box(1, 9, 14, 13, a).rect(1, 7, 14, 3, tone(a, 1)).rect(4, 13, 8, 5, 'fed').poly([[5, 17], [8, 13], [11, 17]], b); },
  path(p, a, b) { p.rect(0, 6, 16, 16, a); for (let i = 0; i < 6; i++) p.rect(1 + (i % 2) * 8, 7 + (i >> 1) * 5, 6, 4, i % 2 ? b : tone(a, 1)); },
};
const pSprCache = {};
function placedSprite(it) { if (!PLACED[it.art[0]]) return null; const k = it.id; if (pSprCache[k]) return pSprCache[k]; const p = new Px(18, 25), q = new Px(16, 23); PLACED[it.art[0]](q, it.art[1], it.art[2]); p.blit(q, 1, 1); if (it.art[0] !== 'path') p.out(); return pSprCache[k] = p; }
const sprCache = {};
const spr = (key, fn) => sprCache[key] || (sprCache[key] = fn());
const placedCanvas = (id, st) => { const it = ITEMS[id], f = st !== undefined && it.fin && FINISHES[it.fin][st]; return spr('pl_' + id + (f ? '#' + st : ''), () => placedSprite(f ? { ...it, id: id + '#' + st, art: [it.art[0], f[1], f[2]] } : it).canvas()); };
const saplingSprite = s => spr('sap' + s, () => { const p = new Px(20, 28); p.line(10, 27, 10, 20 - s * 5, '965', 1 + (s > 1)); for (let i = 0; i < 2 + s * 2; i++) leafAt(p, 10, 22 - i * 3, i % 2 ? .85 : -.85, -.5, 4 + s, '5b4', 1.6); return p.out().canvas(); });
const stumpSprite = () => spr('stump', () => { const p = new Px(18, 14); p.ell(8.5, 8, 7, 5, '965').ell(8.5, 5.5, 5.6, 3, 'db8').ell(8.5, 5.5, 3, 1.5, 'b85', 1); return p.out().canvas(); });
const weedSprite = v => spr('weed' + v, () => { const p = new Px(18, 20), c = ['3aa01c', '2a8a2a', '5ab41c'][v % 3], R = mulberry(v + 11); for (let i = 0; i < 13; i++) { const x = 3 + i * .95, h = 8 + R() * 9, l = (i - 6) * .55 + R() - .5; for (let k = 0; k < h; k++) { const t = k / h; p.set(x + l * t * t, 18 - k, tone(c, -1.9 + t * 3.2 + (i % 3 - 1) * .3)); if (t < .6) p.set(x + 1 + l * t * t, 18 - k, tone(c, -2.4 + t * 2.2)); } } if (v % 3 === 1) for (const [x, y] of [[5, 6], [9, 3], [13, 7]]) p.set(x, y, 'ffe060').set(x + 1, y, 'ff9ac0').set(x - 1, y, 'ff9ac0').set(x, y - 1, 'ffc0d8').set(x, y + 1, 'e87aa8'); return p.out(-2.6).canvas(); });
const bushSprite = v => spr('bush' + v, () => { const q = leafy(28, 23, [[8, 14, 7], [19, 14, 7], [13, 9, 8], [13, 15, 7]], TREECOL.fruit, v * 5 + 1, ['ff4a80', 'ffb81a', 'ffffff', 'd86af0'][v % 4]); return q.canvas(); });
// ---------- crops in the ground ----------
function cropSprite(id, stage, max) {
  return spr('crop' + id + stage + '/' + max, () => {
    const c = CROPS[id], p = new Px(18, 32), by = 27, t = stage / max, ripe = stage >= max, G = ['4a4', '5b4', '6b5'][strSeed(id) % 3];
    if (stage === 0) { [[5, 24], [8, 22], [12, 24], [8, 26]].forEach(([x, y]) => p.set(x, y, 'dc8').set(x + 1, y, 'b96')); return p.out(-2).canvas(); }
    const fruit = pts => ripe && pts.forEach(([x, y, r = 1.9]) => c.kind === 'L' ? (flowerRing(p, x, y, 5, 1.6, 1.3, c.c1), p.set(x, y, c.c2)) : ['long', 'chili', 'bean', 'pod'].includes(c.shape) ? p.line(x, y, x, y + 4, c.c1, 2).set(x, y, tone(c.c1, 1)) : p.ell(x, y, r, r, c.c1).set(x - 1, y - 1, tone(c.c1, 2)));
    if (t < .34) { leafAt(p, 9, by, -.7, -.7, 4, G, 1.2); leafAt(p, 9, by, .7, -.7, 4, G, 1.2); return p.out().canvas(); }
    const h = Math.round(6 + t * 10);
    // every plant keeps clear of its neighbours: drawn full size, then drawn in towards the middle of its square
    const [kx, ky] = { leafy: [.74, .86], bush: [.74, .84], vine: [.82, .95], stalk: [.8, .92], grass: [.68, .88], spiky: [.68, .9], lotus: [.72, .95], cactus: [.84, .95], banana: [.76, .95], palm: [.76, .95] }[c.form], S0 = p.set, G0 = p.get;
    p.set = (x, y, k) => S0.call(p, 9 + (x - 9) * kx, by - (by - y) * ky, k); p.get = (x, y) => G0.call(p, Math.round(9 + (x - 9) * kx), Math.round(by - (by - y) * ky));
    switch (c.form) {
      case 'leafy': { const S1 = p.set, col = c.shape === 'leaf' || c.shape === 'cabbage' ? c.c1 : G; p.set = S0; [[-2, 9.5, 0], [-1.14, 9.5, 0], [-1.57, 11.5, .5], [-2.62, 6, -.3], [-.52, 6, -.3], [-2.2, 6.5, .3], [-.94, 6.5, .3]].slice(t < .6 ? 2 : 0).forEach(([a, l, k]) => { const q = new Px(18, 32); leafAt(q, 9, by, Math.cos(a), Math.sin(a), l * (.55 + t * .45), tone(col, k + .4), 1.9); p.blit(q.out(-1.5), 0, 0); }); p.set = S1; } if (ripe) { if (['root', 'tuber', 'bulb', 'ginger'].includes(c.shape)) p.ell(9, by - 1, 4, 2.6, c.c1); else if (c.shape === 'cabbage') p.ell(9, by - 5, 5, 4.4, c.c2); else if (c.shape !== 'leaf') fruit([[9, by - h, 2.4], [4, by - h + 5], [14, by - h + 5]]); } break;
      case 'bush': p.ell(9, by - h * .45, 4 + t * 3.4, h * .5, G); for (let i = 0; i < 12; i++) { const x = 3 + hash2(i, 1) * 12, y = by - h + hash2(i, 2) * h; if (p.get(x | 0, y | 0) !== -1) p.set(x, y, tone(G, 1.5)); } p.rect(8, by - 2, 2, 3, '753'); fruit([[5, by - h * .7], [12, by - h * .8], [9, by - h * .35], [14, by - h * .3], [4, by - 3]]); break;
      case 'vine': p.rect(3, by - h - 3, 1, h + 4, 'b85').rect(14, by - h - 3, 1, h + 4, 'b85').rect(3, by - h - 2, 12, 1, 'c96'); for (let i = 0; i < h + 2; i++) { p.set(9 + Math.sin(i * .7) * 4, by - i, G); if (i % 3 === 0) p.ell(9 + Math.sin(i * .7) * 4, by - i, 2, 1.6, G); } if (['melon', 'pumpkin', 'round', 'gourd'].includes(c.shape) && c.sell > 100) { if (ripe) p.ell(9, by - 4, 6, 4.6, c.c1).line(6, by - 7, 6, by - 1, tone(c.c1, -1)).line(12, by - 7, 12, by - 1, tone(c.c1, -1)); } else fruit([[5, by - h + 3], [12, by - h + 5], [7, by - 5], [13, by - 3]]); break;
      case 'stalk': for (const x of [6, 11]) { p.line(x, by, x, by - h - 6, c.shape === 'stalk' ? c.c1 : '6a4', 2); for (let i = 3; i < h + 4; i += 4) leafAt(p, x, by - i, i % 8 < 4 ? .85 : -.85, -.45, 5, G, 1.1); } fruit([[6, by - h - 4, 2.4], [12, by - h, 2.4]]); break;
      case 'grass': for (let i = 0; i < 9; i++) p.line(3 + i * 1.4, by, 2 + i * 1.7, by - h - (i % 3) * 2, i % 2 ? G : tone(G, 1)); if (ripe) for (let i = 0; i < 9; i++) p.line(2 + i * 1.7, by - h - (i % 3) * 2, 2 + i * 1.7 + 1, by - h + 4 - (i % 3) * 2, c.c1); break;
      case 'spiky': for (const a of [-2.8, -.34, -2.3, -.84, -1.9, -1.25]) leafAt(p, 9, by, Math.cos(a), Math.sin(a), h * .75, G, 1.4); if (ripe) { if (c.shape === 'pineapple') { p.ell(9, by - 11, 3.4, 4.4, c.c1); for (let y = by - 15; y < by - 6; y += 2) p.set(8, y, tone(c.c1, -2)).set(11, y, tone(c.c1, -2)); leafAt(p, 9, by - 15, -.4, -.9, 5, c.c2, 1); leafAt(p, 9, by - 15, .4, -.9, 5, c.c2, 1); } else fruit([[9, by - 7], [5, by - 5], [13, by - 5]]); } break;
      case 'cactus': p.line(9, by, 9, by - h, '4a5', 4).line(9, by - 6, 4, by - h, '4a5', 2).line(9, by - 8, 14, by - h - 1, '4a5', 2); fruit([[4, by - h - 1, 2.4], [14, by - h - 2, 2.4], [9, by - h - 2, 2.6]]); break;
      case 'lotus': p.ell(9, by - 2, 7.5, 2.8, G); if (t > .6) p.ell(5, by - 5, 3.4, 1.6, tone(G, 1)); if (ripe) { if (c.kind === 'L') [[-.9, -.5], [.9, -.5], [-.5, -.85], [.5, -.85], [0, -1]].forEach(([x, y]) => leafAt(p, 9, by - 4, x, y, 8, c.c1, 1.8)); else p.ell(9, by - 5, 4, 3, c.c1); } break;
      case 'banana': case 'palm': p.rect(8, by - h, 3, h + 1, c.form === 'palm' ? 'ba7' : '9b5'); for (const a of [-2.8, -.34, -2.1, -1]) leafAt(p, 9, by - h, Math.cos(a), Math.sin(a), 8, G, 2); fruit([[7, by - h + 4, 2.2], [12, by - h + 4, 2.2], [9, by - h + 7, 2]]); break;
    }
    p.set = S0; p.get = G0;
    return p.out().canvas();
  });
}
// ---------- farm animals and pets, two frames, facing right ----------
const ANIMALS = {
  chicken: { n: 'Chicken', cost: 800, home: 'coop', give: 'egg', alt: 'brown_egg', every: 1, c: ['fff', 'e43', 'fb3'], t: 'bird' }, duck: { n: 'Duck', cost: 1500, home: 'coop', give: 'duck_egg', every: 2, c: ['fe9', 'f93', 'f93'], t: 'bird' },
  quail: { n: 'Quail', cost: 1200, home: 'coop', give: 'quail_egg', every: 1, c: ['a86', '643', 'ca7'], t: 'bird' }, peafowl: { n: 'Peafowl', cost: 14000, home: 'coop', give: 'peacock_feather', every: 3, c: ['27a', '2a7', 'ccc'], t: 'bird' },
  rabbit: { n: 'Rabbit', cost: 9000, home: 'coop', give: 'rabbit_charm_foot', every: 4, c: ['eee', 'fbb', 'eee'], t: 'rabbit' }, silkworm: { n: 'Silkworm', cost: 5000, home: 'coop', give: 'silk_cocoon', every: 3, c: ['ffe', 'cb9', 'eed'], t: 'worm' },
  goat: { n: 'Goat', cost: 4000, home: 'barn', give: 'goat_milk', every: 2, c: ['edc', '864', '975'], t: 'quad' }, cow: { n: 'Cow', cost: 2500, home: 'barn', give: 'cow_milk', every: 1, c: ['c85', 'fed', '643'], t: 'quad' },
  buffalo: { n: 'Buffalo', cost: 9500, home: 'barn', give: 'buffalo_milk', every: 2, c: ['556', '334', 'dcb'], t: 'quad' }, sheep: { n: 'Sheep', cost: 8000, home: 'barn', give: 'wool_bundle', every: 3, c: ['fff', '432', '432'], t: 'wool' },
};
const PETS = { cat: ['e94', 'fdb'], blackcat: ['334', '556'], greycat: ['99a', 'eef'], dog: ['c84', 'fdb'], spotdog: ['eee', '643'], monkey: ['853', 'eca'] };
function animalSprite(kind, fr) {
  return spr('an' + kind + fr, () => {
    const a = ANIMALS[kind], [c, d, e] = a ? a.c : [PETS[kind][0], PETS[kind][1], PETS[kind][0]], t = a ? a.t : kind === 'monkey' ? 'monkey' : 'pet', f = fr % 2;
    if (t === 'bird') { const p = new Px(20, 20); if (kind === 'peafowl') for (let i = 0; i < 6; i++) { const an = -2.5 - i * .22; p.line(6, 12, 6 + Math.cos(an) * 8, 13 + Math.sin(an) * 9, d, 2).set(6 + Math.cos(an) * 7, 13 + Math.sin(an) * 8, 'fd4'); } p.ell(9, 12, 5, 4, c).poly([[2, 7], [6, 10], [4, 13]], c).ell(13, 7, 3, 3, c).rect(16, 7, 2, 1, e).set(14, 6, '112'); if (kind === 'chicken') p.rect(12, 3, 3, 1, d).set(12, 2, d).set(14, 2, d).set(15, 9, d); else if (kind !== 'duck') p.line(13, 4, 14, 1, d); p.ell(8, 12, 2.6, 2, tone(c, -1)); p.rect(7 + f, 16, 1, 2, e).rect(11 - f, 16, 1, 2, e); return p.out().canvas(); }
    if (t === 'rabbit') { const p = new Px(20, 20); p.ell(8, 13, 5, 4 + f * .5, c).ell(13, 9, 3.4, 3, c).rect(11, 2, 2, 6, c).rect(14, 2, 2, 6, c).rect(12, 3, 1, 4, d).set(14, 8, '112').set(16, 10, d).ell(3, 12, 1.6, 1.6, 'fff').rect(5, 17, 3, 1, c).rect(11, 17, 3, 1, c); return p.out().canvas(); }
    if (t === 'worm') { const p = new Px(20, 20); for (let i = 0; i < 6; i++) p.ell(4 + i * 2.2, 14 - (i > 3 ? (i - 3) * 1.6 : 0) - (f && i === 2 ? 2 : 0), 2.4, 2.4, i % 2 ? c : e); p.set(16, 8, '112'); return p.out().canvas(); }
    if (t === 'pet' || t === 'monkey') { const p = new Px(22, 20); p.ell(9, 13, 5.4, 3.2, c).ell(15, 9, 4, 3.6, c); p.poly([[12, 7], [12, 2], [15, 5]], c).poly([[15, 5], [18, 2], [18.5, 7]], c); p.ell(16.5, 11, 1.8, 1.4, d, 1).set(14, 9, '112').set(17, 9, '112').set(16, 10, '532'); p.line(4, 12, 1, 7 + f * 2, c, 2); p.rect(5 + f, 15, 2, 3, c).rect(8, 15, 2, 3, tone(c, -1)).rect(12 - f, 15, 2, 3, c).ell(9, 15, 3, 1, d, 1); return p.out().canvas(); }
    const p = new Px(30, 28); if (t === 'wool') { for (let i = 0; i < 9; i++) p.ell(7 + (i % 3) * 5, 10 + (i / 3 | 0) * 3.4, 4, 3.6, c); } else p.ell(12, 14, 9, 6, c);
    p.rect(5 + f, 19, 3, 6, tone(c === 'fff' ? '432' : c, -1)).rect(9, 19, 3, 6, c === 'fff' ? '432' : c).rect(15 - f, 19, 3, 6, tone(c === 'fff' ? '432' : c, -1)).rect(18, 19, 3, 6, c === 'fff' ? '432' : c);
    p.ell(23, 10, 4.4, 4, t === 'wool' ? d : c).ell(26, 12, 2.4, 2, t === 'wool' ? d : kind === 'cow' ? d : tone(c, 1)).set(23, 9, '112').set(24, 9, 'fff'); p.line(3, 12, 1, 18, c);
    if (kind === 'cow') { p.ell(9, 12, 3, 2.4, d, 1).ell(16, 15, 2, 2, d, 1); p.line(21, 6, 20, 3, e).line(25, 6, 26, 3, e); } if (kind === 'buffalo') p.line(21, 6, 15, 3, e, 2).line(25, 6, 28, 2, e, 2); if (kind === 'goat') p.line(22, 6, 20, 1, e, 2).line(26, 14, 26, 17, 'fff'); 
    return p.out().canvas();
  });
}
// ---------- monsters ----------
function monsterSprite(type, c1, c2, fr, sz = 1) {
  return spr('mon' + type + c1 + c2 + fr, () => {
    const p = new Px(26, 26), f = fr % 2, cx = 13, E = (x, y, c = 'fff') => p.rect(x, y, 2, 3, c).rect(x + 1, y + 1, 1, 2, '112');
    switch (type) {
      case 'slime': p.ell(cx, 17 + f, 8 + f, 6.4 - f, c1).ell(cx - 3, 14 + f, 2, 1.2, tone(c1, 3), 1); E(9, 15 + f); E(15, 15 + f); p.rect(12, 20, 3, 1, tone(c1, -3)); p.line(13, 11 + f, 14, 8 + f, c2, 2); break;
      case 'bat': p.poly([[12, 10], [1, f ? 5 : 14], [4, f ? 12 : 18], [8, f ? 12 : 17], [12, 16]], c1).poly([[14, 10], [25, f ? 5 : 14], [22, f ? 12 : 18], [18, f ? 12 : 17], [14, 16]], c1); p.ell(cx, 12, 4.4, 4.4, c2).poly([[9, 9], [9, 4], [12, 8]], c2).poly([[17, 9], [17, 4], [14, 8]], c2); p.rect(10, 11, 2, 2, 'fe4').rect(15, 11, 2, 2, 'fe4').set(12, 15, 'fff').set(14, 15, 'fff'); break;
      case 'crab': p.ell(cx, 17, 8, 5, c1).ell(4, 11 - f, 3.4, 3, c1).ell(22, 11 - f, 3.4, 3, c1).line(4, 8 - f, 5, 10 - f, -1).line(22, 8 - f, 21, 10 - f, -1); for (let i = 0; i < 3; i++) p.line(6, 19 + i, 2, 20 + i * 2 - f, c2, 1).line(20, 19 + i, 24, 20 + i * 2 - f, c2, 1); p.line(10, 13, 10, 9, c1).line(16, 13, 16, 9, c1); E(9, 7); E(15, 7); break;
      case 'skeleton': p.ell(cx, 8, 5.6, 5.2, c1).rect(10, 12, 7, 2, c1).rect(12, 14, 2, 7, c1); for (let i = 0; i < 3; i++) p.rect(9, 15 + i * 2, 8, 1, c1); p.line(8, 15, 5, 19 - f * 3, c1, 2).line(17, 15, 21, 16 + f * 3, c1, 2).rect(9 + f, 21, 2, 4, c1).rect(15 - f, 21, 2, 4, c1); p.ell(10.5, 8, 1.6, 1.8, '211', 1).ell(15.5, 8, 1.6, 1.8, '211', 1).set(10, 8, c2).set(15, 8, c2); break;
      case 'ghost': p.ell(cx, 11, 7, 7, c1).rect(6, 11, 14, 8, c1); for (let i = 0; i < 4; i++) p.ell(7.5 + i * 3.6, 19 + (i + f) % 2 * 2, 2, 2.4, c1); p.ell(10, 11, 1.4, 2, '224', 1).ell(16, 11, 1.4, 2, '224', 1).ell(13, 16, 1.4, 1.6, '224', 1).ell(8, 14, 1.2, .8, c2, 1).ell(18, 14, 1.2, .8, c2, 1); break;
      case 'mushroom': p.rect(9, 14, 8, 8, 'edc').rect(9, 14, 2, 8, 'fff'); p.ell(cx, 10 + f, 10, 6.4, c1).ell(8, 8 + f, 2, 1.6, c2, 1).ell(16, 6 + f, 1.8, 1.4, c2, 1).ell(20, 11 + f, 1.4, 1.2, c2, 1); p.rect(10, 17, 1, 2, '112').rect(15, 17, 1, 2, '112').rect(9 - f, 22, 3, 2, '864').rect(14 + f, 22, 3, 2, '864'); break;
      case 'golem': p.box(6, 9, 14, 11, c1).box(8, 3, 10, 7, c1).box(1, 10 + f, 5, 10, c1).box(20, 11 - f, 5, 10, c1).box(7, 20, 5, 5, c1).box(14, 20, 5, 5, c1); p.rect(10, 6, 2, 2, c2).rect(15, 6, 2, 2, c2).ell(13, 14, 2, 2, c2); p.line(8, 17, 11, 19, tone(c1, -2)); break;
      case 'snake': for (let i = 0; i <= 22; i++) p.ell(3 + i * .75, 20 + Math.sin(i * .55 + f * 1.5) * 2.4, 2.4, 2.2, i % 4 === 0 ? c2 : c1); p.line(19, 19, 20, 11, c1, 4).ell(20, 9, 4.4, 3.6, c1); E(18, 7, 'fe4'); p.line(24, 11, 26, 12, 'e33'); break;
      case 'spider': p.ell(cx, 16, 6, 5, c1).ell(cx, 10, 4, 3.4, c1); for (const s of [-1, 1]) for (let i = 0; i < 4; i++) { const kx = cx + s * (8 + (i + f) % 2); p.line(cx + s * 4, 12 + i, kx, 6 + i * 3.6, tone(c1, -1), 1).line(kx, 6 + i * 3.6, cx + s * 11, 12 + i * 3.4, tone(c1, -1)); } p.set(11, 9, 'f44').set(14, 9, 'f44').set(10, 11, 'f44').set(15, 11, 'f44').ell(cx, 17, 2, 2.4, c2, 1); break;
      case 'frog': p.ell(cx, 17 - f, 8, 5.4, c1).ell(8, 10 - f, 3, 3, c1).ell(18, 10 - f, 3, 3, c1); E(7, 8 - f); E(17, 8 - f); p.line(8, 17 - f, 18, 17 - f, tone(c1, -3)).ell(cx, 20 - f, 5, 2, c2, 1).ell(5, 22, 3, 1.6, c1).ell(21, 22, 3, 1.6, c1); break;
      case 'lizard': p.ell(12, 17, 7, 4, c1).ell(20, 13, 4.4, 3.4, c1).line(5, 18, 1, 13 + f * 3, c1, 3); p.rect(8 + f, 20, 3, 4, c1).rect(15 - f, 20, 3, 4, c1); for (let i = 0; i < 5; i++) p.poly([[6 + i * 3, 14], [7.5 + i * 3, 10], [9 + i * 3, 14]], c2); E(20, 11, 'fe4'); break;
      case 'mummy': p.ell(cx, 8, 5.4, 5.2, c1).rect(8, 12, 10, 9, c1).rect(9 + f, 21, 3, 4, c1).rect(15 - f, 21, 3, 4, c1).rect(17, 12 + f, 7, 3, c1).rect(17, 15 - f, 6, 3, c1); for (let y = 4; y < 24; y += 3) p.line(8, y, 18, y + 1, tone(c1, -1)); p.rect(9, 7, 9, 3, '322').rect(11, 8, 2, 1, c2).rect(15, 8, 2, 1, c2); break;
      case 'imp': p.ell(cx, 9, 6, 5.6, c1).ell(cx, 18, 4.4, 4.4, c1).poly([[6, 8], [2, 3], [9, 5]], c1).poly([[20, 8], [24, 3], [17, 5]], c1); E(9, 8, 'fe4'); E(15, 8, 'fe4'); p.rect(10, 12, 7, 1, '311').set(11, 13, 'fff').set(15, 13, 'fff'); p.line(8, 17, 4, 14 + f * 4, c1, 2).line(18, 17, 22, 18 - f * 4, c1, 2).rect(9 + f, 22, 3, 3, c1).rect(14 - f, 22, 3, 3, c1).rect(10, 19, 7, 3, c2); break;
      case 'fire': p.ell(cx, 16, 6.6, 6, c1).poly([[6.5, 15], [9, 7 - f], [12, 10], [14, 2 + f], [17, 9], [20, 6 + f], [19.5, 16]], c1); p.ell(cx, 17, 4, 4, c2, 1); p.rect(10, 15, 2, 3, '411').rect(15, 15, 2, 3, '411').rect(12, 20, 3, 1, '411'); break;
      case 'jelly': p.ell(cx, 10 + f, 8, 6, c1).rect(5, 13 + f, 16, 2, c2); for (let i = 0; i < 6; i++) for (let y = 15; y < 24 - (i % 2) * 2; y++) p.set(6 + i * 2.8 + Math.sin(y * .8 + f * 2 + i), y, i % 2 ? c1 : c2); E(9, 9 + f); E(15, 9 + f); break;
      case 'mimic': p.box(4, 13, 18, 10, c1).ell(cx, 9 - f * 2, 9, 5, c1).rect(5, 11, 16, 3, '311'); for (let x = 5; x < 21; x += 3) p.poly([[x, 14], [x + 3, 14], [x + 1.5, 11]], 'fff'); p.rect(8, 6 - f * 2, 3, 3, c2).rect(15, 6 - f * 2, 3, 3, c2).set(9, 7 - f * 2, '112').set(16, 7 - f * 2, '112').line(12, 14, 14, 19, 'e55', 3); break;
      case 'naga': for (let i = 0; i <= 26; i++) p.ell(4 + i * .7, 20 + Math.sin(i * .5 + f) * 3, 3, 2.8, i % 4 === 0 ? c2 : c1); p.line(20, 19, 17, 9, c1, 6).ell(16, 7, 6, 4.6, c1); p.poly([[11, 4], [8, -1], [14, 3]], c2).poly([[18, 3], [21, -1], [21, 5]], c2); E(12, 5, 'fe4'); E(17, 5, 'fe4'); p.line(10, 9, 6, 11, 'e33').set(13, 11, 'fff').set(17, 11, 'fff'); break;
      case 'lion': case 'dragon': p.ell(12, 17, 9, 5.4, c1).ell(19, 10, 6, 5.4, c2).ell(19, 11, 4, 4, c1); E(17, 9, 'fe4'); E(21, 9, 'fe4'); p.rect(17, 14, 6, 1, '311').rect(5 + f, 20, 4, 5, c1).rect(15 - f, 20, 4, 5, c1).line(4, 16, 1, 9, c2, 2); break;
    }
    return p.out().canvas();
  });
}
