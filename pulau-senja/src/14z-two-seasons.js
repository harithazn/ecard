// ---------- Banana Creek 2: the four seasons have a face. The drawings stay the same; every green pixel is put into the colours of the season ----------
const LEAFRAMP = {
  gold: ['5a3210', '96601a', 'd0922a', 'f0bc3c', 'fbe07c'], rust: ['521c14', '8e3418', 'c85a22', 'ea8a34', 'fcc060'], red: ['4c1420', '84202a', 'b83830', 'de6240', 'f8a070'], late: ['3e4a18', '6a7c22', '9ca22c', 'c8c044', 'eae084'],
  snow: ['2c4a56', '4e7480', '9ab8c4', 'e2eef6', 'ffffff'], pine: ['1c4048', '2c5c5c', '5c8c90', 'd6e8f0', 'ffffff'], pink: ['6e2a4c', 'b04a78', 'e482a8', 'f8b4cc', 'ffe6f0'], white: ['7a6a70', 'b8a4a8', 'ece0e0', 'fbf4f2', 'ffffff'],
};
for (const k in LEAFRAMP) LEAFRAMP[k] = LEAFRAMP[k].map(c => { const v = hx(c); return [v >> 16, v >> 8 & 255, v & 255]; });
const seasonOf = new WeakMap();
// greens: any pixel that is more green than anything else. How light it is decides which of the five steps it gets, so the shading of the drawing stays
function leafTo(c, ramp, cap = 0, keep = 0) {
  if (!c || !c.width) return c; if (c.hi) { const r = leafTo(c.hi, ramp, cap * 2, keep); if (r === c.hi) return c; if (!r.old) { const o = r.old = mk(c.width, c.height); o.getContext('2d').drawImage(r, 0, 0, c.width, c.height); for (const k of Object.keys(c)) o[k] = c[k]; o.hi = r; } return r.old; } let M = seasonOf.get(c); if (!M) seasonOf.set(c, M = {}); const key = ramp + cap + '.' + keep; if (M[key]) return M[key];
  const R = LEAFRAMP[ramp], W = c.width, H = c.height, o = mk(W, H), g = o.getContext('2d', { willReadFrequently: true }); g.drawImage(c, 0, 0); const im = g.getImageData(0, 0, W, H), d = im.data; let lo = 255, hi = 0; const green = i => d[i + 3] > 9 && d[i + 1] > d[i] * 1.04 && d[i + 1] > d[i + 2] * 1.12 && d[i + 1] > 34;
  if (R) { for (let i = 0; i < d.length; i += 4) if (green(i)) { const l = d[i] * .3 + d[i + 1] * .59 + d[i + 2] * .11; if (l < lo) lo = l; if (l > hi) hi = l; } const span = Math.max(40, hi - lo);
    for (let i = 0; i < d.length; i += 4) { if (!green(i)) continue; const x = (i >> 2) % W, y = (i >> 2) / W | 0; if (keep && vnoise(x / 7, y / 7, 5) < keep) continue; const l = clamp((d[i] * .3 + d[i + 1] * .59 + d[i + 2] * .11 - lo) / span, 0, 1) * 4, a = Math.min(3, l | 0), t = Math.round((l - a) * 2) / 2; for (let k = 0; k < 3; k++) d[i + k] = lerp(R[a][k], R[a + 1][k], t); } }
  if (cap) for (let x = 0; x < W; x++) { const n = cap + (hash2(x >> 1, W, 3) * 2.4 | 0) - 1; for (let y = 1, open = 1; y < H; y++) { const i = (y * W + x) * 4, on = d[i + 3] > 200; if (on && open) { if (y < H * .72) for (let k = 1; k <= n && y + k < H; k++) { const j = ((y + k) * W + x) * 4; if (d[j + 3] < 200) break; const [r, q, b] = k === n ? [178, 200, 218] : k === 1 ? [255, 255, 255] : [234, 243, 250]; d[j] = r; d[j + 1] = q; d[j + 2] = b; } open = 0; } else if (!on) open = y < H * .5 ? 1 : 0; } }
  g.putImageData(im, 0, 0); for (const k of Object.keys(c)) if (k !== 'crown') try { o[k] = c[k]; } catch (e) { /* fixed */ } return M[key] = o;
}
const yearNow = () => S && MAP && !MAP.dun && !MAP.room && !MAP.indoor ? S.season : 1, WARMLAND = () => MAP && MAP.id === 'beach';
const TREELOOK = { 2: ['gold', 'rust', 'late', 'red', 'gold', 'rust'], 0: ['', 'pink', '', '', 'white', ''] };
{ const plain = treeSprite; treeSprite = (kind, v, fruit, st) => { const c = plain(kind, v, fruit, st), s = yearNow(), q = (v || 0) % 6; if (s === 1 || kind === 'mangrove' && s !== 3) return c; if (s === 3) return leafTo(c, kind === 'pine' ? 'pine' : 'snow', 3); if (s === 0) return fruit || kind === 'palm' || kind === 'pine' || kind === 'banana' || !TREELOOK[0][q] ? c : leafTo(c, TREELOOK[0][q], 0, .3); return kind === 'palm' || kind === 'banana' ? leafTo(c, 'late') : kind === 'pine' ? c : leafTo(c, fruit ? 'gold' : TREELOOK[2][q]); }; }
{ const plain = propSpr, GREEN = /bush|hedge|fern|planter|pots|lily|lotus|log|vine/; propSpr = (k, v) => { const c = plain(k, v), s = yearNow(); return s === 3 ? /duck|ball|mat/.test(k) ? c : leafTo(c, 'snow', /lily|lotus/.test(k) ? 0 : 3) : s === 2 && GREEN.test(k) ? leafTo(c, ['gold', 'rust', 'late', 'red'][(v || 0) % 4]) : c; }; }
{ const plain = bushSprite; bushSprite = v => { const c = plain(v), s = yearNow(); return s === 3 ? leafTo(c, 'snow', 3) : s === 2 ? leafTo(c, ['rust', 'gold', 'red', 'late'][v % 4]) : c; }; }
{ const plain = weedSprite; weedSprite = (v, land) => { const c = plain(v, land), s = yearNow(); return s === 3 ? leafTo(c, 'snow', 2) : s === 2 ? leafTo(c, ['gold', 'late'][v % 2]) : c; }; }
{ const plain = bigSprite; bigSprite = (k, v) => { const c = plain(k, v); return yearNow() === 3 ? leafTo(c, 'snow', 4) : c; }; }
{ const plain = houseSprite; houseSprite = o => { const c = plain(o), s = yearNow(); return s === 3 && o && !['cave', 'boat', 'fit', 'folk', 'board'].includes(o.k) ? leafTo(c, 'snow', 5) : s === 2 && o && !/^(statue|boat|fit|folk)$/.test(o.k) ? leafTo(c, 'gold') : c; }; }
// ground plants: spring is full of flowers, winter has only grass that sticks out of the snow
const DECORN = [1.9, 1, 1.1, .5]; const DECORWAS = { [G.GRASS]: DECOR[G.GRASS], [G.JUNGLE]: DECOR[G.JUNGLE] };
const DECORBY = { 0: { [G.GRASS]: ['tuft', 'daisy', 'daisy', 'clover', 'bloom', 'bloom', 'tuft', 'fern'], [G.JUNGLE]: ['fern', 'bloom', 'tuft', 'shroom', 'bloom', 'bigleaf', 'daisy'] }, 1: DECORWAS, 2: { [G.GRASS]: ['tuft', 'tuft', 'pebble', 'shroom', 'tuft', 'clover'], [G.JUNGLE]: ['fern', 'shroom', 'tuft', 'shroom', 'bigleaf', 'tuft'] }, 3: { [G.GRASS]: ['tuft', 'tuft', 'pebble'], [G.JUNGLE]: ['tuft', 'fern', 'pebble'] } };
{ const plain = decorSprite; decorSprite = (k, v, base) => { const s = yearNow(); if (s !== 3 && s !== 2 || /pebble|shell|star|drift|crack|crystal|glow|shroom|cave|ember/.test(k)) return plain(k, v, base); const c = plain(k, v, s === 3 ? '5aa050' : base); return leafTo(c, s === 3 ? 'snow' : ['gold', 'rust', 'late'][v % 3]); }; }
const seasonDress = () => { if (S) Object.assign(DECOR, DECORBY[S.season]); };
{ const plain = enterMap; enterMap = (...a) => { seasonDress(); return plain(...a); }; }
// ---- the sky: long days in summer, short ones in winter
const DUSK = [0, 80, -10, -70];
{ const plain = skyTint; skyTint = () => { if (!S || MAP.dun || !DUSK[S.season]) return plain(); const t = S.time, e = DUSK[S.season]; if (t > 960) S.time = 960 + (t - 960) * (t < 1200 + e ? 240 / (240 + e) : 1) - (t < 1200 + e ? 0 : Math.max(0, e) * clamp((1320 - t) / 120, 0, 1)); try { return plain(); } finally { S.time = t; } }; }
// ---- weather by season. Spring has the rain and the thunder, summer hardly any, winter has snow
rollWeather = s => { const r = Math.random(); return s === 0 ? r < .14 ? 'storm' : r < .44 ? 'rain' : r < .52 ? 'wind' : 'sun' : s === 1 ? r < .01 ? 'storm' : r < .05 ? 'rain' : r < .15 ? 'wind' : 'sun' : s === 2 ? r < .05 ? 'storm' : r < .2 ? 'rain' : r < .45 ? 'wind' : 'sun' : r < .5 ? 'snow' : r < .65 ? 'wind' : 'sun'; };
let flakes = [];
{ const plain = drawWeather; drawWeather = dt => {
  plain(dt); if (!S || S.season !== 3 || !outdoor()) { flakes.length = 0; return; } const g = cx2, want = S.weather === 'snow' ? 170 : 26, blow = S.weather === 'wind' ? 2.4 : 1;
  while (flakes.length < want) flakes.push({ x: rnd(VW + 60), y: rnd(-VH, 0) + (flakes.length < want / 2 ? VH : 0), v: rnd(16, 40), s: rnd(10), z: chance(.3) ? 2 : 1 }); if (flakes.length > want) flakes.length = want;
  for (const f of flakes) { f.y += f.v * dt; f.x += (Math.sin(clock * 1.1 + f.s) * 9 - 10 * blow) * dt; if (f.y > VH + 4) { f.y = -4; f.x = rnd(VW + 60); } if (f.x < -6) f.x += VW + 60; const x = f.x - (P.x * .12 % 8) | 0, y = f.y | 0; g.fillStyle = f.z > 1 ? '#ffffff' : 'rgba(240,248,255,.86)'; g.fillRect(x, y, f.z, f.z); if (f.z > 1 && f.s > 6) { g.fillRect(x - 1, y, 1, 1); g.fillRect(x + 2, y + 1, 1, 1); } }
}; }
