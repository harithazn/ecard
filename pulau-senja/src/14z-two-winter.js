// ---------- Banana Creek 2: what winter does. The creek is ice you can walk on, snow keeps the traces of everybody, heaps fall apart when you wade in, and trees drop their leaves ----------
const FROZEN = ['farm', 'village', 'jungle'], iceTime = () => coldNow() && !!S.two;
// ---- the ice. A map still knows it as water (the painter needs that); only who asks for the ground is told that it is ice. A hole is water again
const canHole = (m, x, y) => m.at(x, y) === G.ICE && ![[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [1, -1], [-1, 1], [-1, -1]].some(([a, b]) => m.at(x + a, y + b) === G.WATER); // never two side by side, so nobody can shut themselves in
function freeze(m) {
  const g0 = m.at, W = m.w, H = m.h, wet = []; m.ice = 1; m.holes = new Set(); m.raw = Object.create(m); m.raw.at = g0;
  m.at = function (x, y) { const t = g0.call(this, x, y); return t === G.WATER && !this.holes.has(K(x, y)) ? G.ICE : t; };
  for (let y = 2; y < H - 2; y++) for (let x = 2; x < W - 2; x++) { let n = 0; for (let b = -1; b < 2; b++) for (let a = -1; a < 2; a++) if (g0.call(m, x + a, y + b) === G.WATER && !m.solidSet.has(K(x + a, y + b))) n++; if (n === 9) wet.push([x, y]); }
  const R = mulberry(m.seed + 31); for (let n = 0, far = []; n < 60 && far.length < 4 && wet.length; n++) { const q = wet[R() * wet.length | 0]; if (far.some(p => dist(...p, ...q) < 14)) continue; far.push(q); m.holes.add(K(...q)); } // somebody has been out with a saw
  for (const k of (S.two.holes || {})[m.id] || []) m.holes.add(k); return m;
}
{ const plain = getMap; getMap = id => { const had = !!MAPS[id], m = plain(id); return had || !m || !FROZEN.includes(id) || !iceTime() || m.ice ? m : freeze(m); }; }
{ const plain = groundSteps; groundSteps = function* (m) { return yield* plain(m.raw || m); }; }
{ const plain = enterMap; enterMap = (...a) => { const m = MAPS[a[0]]; if (m && FROZEN.includes(a[0]) && !!m.ice !== iceTime()) delete MAPS[a[0]]; return plain(...a); }; }
// the far bank, north-east of the farm: nobody gets there as long as the creek runs
const FARBANK = [[65, 4], [69, 5], [72, 4], [75, 5], [77, 4], [80, 5], [83, 5]];
TWODAWN.push(() => {
  if (iceTime()) { const O = objsOf('farm'); if (S.day % 3 === 2) for (const [x, y] of FARBANK) { const k = K(x, y); if (!O[k] && chance(.5)) O[k] = { t: 'forage', id: chance(.6) ? 'snowdrop' : 'winterberry' }; } if (S.day === 3 && !S.seen.farbank) twoNews.push('There are birds on the far bank, north-east of the farm. In all this time you have never been over there. Today you could walk.'); }
  S.two.holes = {}; heapsGone = {}; const now = iceTime() ? 1 : 0, was = S.two.iced || 0; for (const id of FROZEN) if (now || was) { delete MAPS[id]; getMap(id); } S.two.iced = now;
  if (now && !was) twoNews.push('The creek froze over in the night, from the forest down to the village. It holds you, but you slide. For water or for a fish, break a hole with your pickaxe.'); if (!now && was) twoNews.push('There was a loud crack before sunrise. The ice is gone and the creek is running again.');
});
let iceHp = {};
{ const plain = hitObj; hitObj = (x, y, tool, pow) => {
  if ((tool === 'pick' || tool === 'axe') && MAP.ice && MAP.at(x, y) === G.ICE && !objs()[K(x, y)]) {
    const k = MAP.id + K(x, y), cx = x * T + 8, cy = y * T + 8; if (!canHole(MAP, x, y)) { toast('Too close to the other hole. The ice would break under you.', 'pickaxe_0' in ITEMS ? 'pickaxe_0' : 'stone'); return false; } if (npcs.some(n => dist(n.x, n.y - 4, cx, cy) < 14)) return false;
    iceHp[k] = (iceHp[k] === undefined ? 4 : iceHp[k]) - Math.max(1, pow * .8); sfx('crack_ice', cx, cy); fx.burst(cx, cy, ['#ffffff', '#cfe8f6', '#8fc0de'], 8); if (iceHp[k] > 0) { shake = Math.max(shake, 1); return true; }
    delete iceHp[k]; MAP.holes.add(K(x, y)); ((S.two.holes = S.two.holes || {})[MAP.id] = S.two.holes[MAP.id] || []).push(K(x, y)); if (gpu) gpu.maskKey = ''; sfx('splash', cx, cy); for (let i = 0; i < 3; i++) fx.water(cx, cy); shake = Math.max(shake, 3); if (!S.seen.hole) { S.seen.hole = 1; toast('A hole. You can fish in it, and fill your can. It closes again overnight.', 'stone'); } return true;
  } return plain(x, y, tool, pow); }; }
{ const plain = tapWork; tapWork = (x, y) => { const it = heldItem(); if (it && it.tool === 'pick' && MAP.ice && MAP.at(x, y) === G.ICE && dist(x, y, ...tileP()) < 2.3 && canHole(MAP, x, y) && !(x === tileP()[0] && y === tileP()[1])) return { more: 1 }; return plain(x, y); }; }
{ const plain = placeItem; placeItem = (x, y) => { if (MAP.ice && MAP.at(x, y) === G.ICE) { toast('It would be gone when the ice melts.', held().id); sfx('no'); return; } return plain(x, y); }; }
{ const plain = spawnBubble; spawnBubble = () => { if (!MAP.ice) return plain(); const L = [...MAP.holes]; if (!L.length) return; const [x, y] = unK(pick(L)); bubble = { x: x * T + 8, y: y * T + 8, t: rnd(40, 90) * (ef('bubbles') ? 1.8 : 1) }; }; }
// sliding: your feet only slowly get their way
iceWalk = (mx, my, f) => {
  const v = P.ice || (P.ice = { x: 0, y: 0, px: P.x, py: P.y }); P.glide = -1; if (!MAP.ice || P.ride || MAP.at(...tileP()) !== G.ICE) { v.x = mx; v.y = my; v.px = P.x; v.py = P.y; return [mx, my]; }
  const go = mx || my, q = 1 - Math.pow(go ? .95 : .972, f); if (Math.hypot(P.x - v.px, P.y - v.py) < Math.hypot(v.x, v.y) * .3 * f) { v.x *= .6; v.y *= .6; } v.px = P.x; v.py = P.y; v.x += (mx * 1.4 - v.x) * q; v.y += (my * 1.4 - v.y) * q; if (!go && Math.hypot(v.x, v.y) < .09) v.x = v.y = 0;
  P.glide = go ? Math.abs(mx) > Math.abs(my) * 1.05 ? mx > 0 ? 2 : 1 : my > 0 ? 0 : 3 : P.dir; P.coast = go ? 0 : 1; if (Math.hypot(v.x, v.y) > .7 && chance(.16 * f)) fx.ps.push({ x: P.x + rnd(-3, 3), y: P.y, vx: -v.x * .2 + rnd(-.2, .2), vy: rnd(-.4, -.1), c: pick(['#ffffff', '#dff0fa']), t: 0, l: 14, g: .05, s: 1 }); return [v.x, v.y];
};
// ---- traces in the snow: everybody who walks leaves them, and they stay until it snows again or until you leave
let traces = [], traceMap = '', trod = new WeakMap(); const snowyAt = (x, y) => { const c = groundCanvas(MAP), s = c.snowOn; return s ? s[(y | 0) * c.width + (x | 0)] : 0; };
function stepBy(o, x, y, small) {
  const w = trod.get(o) || { x, y, n: 0 }; trod.set(o, w); const d = dist(x, y, w.x, w.y), gap = small ? 5 : 7.5; if (d > 40) { w.x = x; w.y = y; return; } if (d < gap) return; const dx = (x - w.x) / d, dy = (y - w.y) / d; w.x = x; w.y = y; w.n ^= 1; const s = w.n ? 1 : -1, X = x - dy * s * (small ? 1 : 2.1), Y = y - 1 + dx * s * (small ? .7 : 1.5), t = MAP.at(X / T | 0, Y / T | 0);
  if (t === G.ICE) { if (!small) traces.push({ x: X, y: Y, dx, dy, k: 2, t: 0 }); } else if (snowyAt(X, Y)) traces.push({ x: X, y: Y, dx, dy, k: small ? 1 : 0, t: 0 }); if (traces.length > 520) traces.splice(0, 20);
}
function traceTick(dt) {
  if (traceMap !== MAP.id) { traces = []; traceMap = MAP.id; trod = new WeakMap(); } if (!iceTime() || !outdoor()) { if (traces.length) traces = []; return; } const life = S.weather === 'snow' ? 50 : 400; traces = traces.filter(p => (p.t += dt) < life);
  if (!P.ride || P.ride) stepBy(P, P.x, P.y); for (const n of npcs) if (inView(n.x, n.y, 120)) stepBy(n, n.x, n.y); for (const a of animals) if (inView(a.x, a.y, 80)) stepBy(a, a.x, a.y, 1); if (petObj) stepBy(petObj, petObj.x, petObj.y, 1);
}
function drawTraces(g) {
  const life = S.weather === 'snow' ? 50 : 400; for (const p of traces) { if (!inView(p.x, p.y, 8)) continue; const x = half(p.x - camX), y = half(p.y - camY), a = clamp((life - p.t) / 12, 0, 1); g.globalAlpha = a;
    if (p.k === 2) { g.globalAlpha = a * .6; g.fillStyle = '#ffffff'; for (let i = 0; i < 7; i++) g.fillRect(half(x - p.dx * i * 1.1), half(y - p.dy * i * 1.1), .5, .5); continue; }
    if (p.k === 1) { g.fillStyle = '#9db0da'; g.fillRect(x - .5, y, 1, 1); g.fillStyle = '#c4d2ec'; g.fillRect(x - .5, y + 1, 1, .5); continue; }
    const side = Math.abs(p.dx) > Math.abs(p.dy), R_ = (c, a, b, w, h) => { g.fillStyle = c; g.fillRect(x + a, y + b, w, h); }, f = p.dx > 0 || p.dy > 0 ? 1 : -1; // a heel and a sole, deep at the upper edge, a light rim below
    if (side) { R_('#a3b5de', -2.5, -1, 5, 2.5); R_('#6f86bf', -2.5, -1, 5, .5); R_('#8ba0d0', -2, -.5, 4, 1); R_('#c9d6ee', f > 0 ? -.5 : 0, -1, .5, 2.5); R_('#ffffff', -2.5, 1.5, 5, .5); } else { R_('#a3b5de', -1.5, -2, 3, 4.5); R_('#6f86bf', -1.5, -2, 3, .5); R_('#8ba0d0', -1, -1.5, 2, 2); R_('#c9d6ee', -1.5, f > 0 ? -.5 : .5, 3, .5); R_('#ffffff', -1.5, 2.5, 3, .5); }
  } g.globalAlpha = 1;
}
// ---- heaps: snow in winter, leaves in autumn. Wade in and they fall apart, step by step; in the morning they are back
let heapsGone = {}, heapList = [], heapKey = ''; const HEAPW = [12, 18, 26, 37, 49, 56, 33], LEAFWW = [17, 26, 37];
function heaps() {
  const key = MAP.id + S.season + '.' + S.year; if (heapKey === key) return heapList; heapKey = key; heapList = []; const leafy = S.season === 2; if (!outdoor() || MAP.dun || !(S.season === 3 || leafy) || ['beach', 'sea', 'rig', 'under', 'greenhouse', 'mangrove'].includes(MAP.id)) return heapList;
  const m = MAP, O = objs(), R = mulberry(m.seed + S.season * 7 + S.year), soft = t => t === G.GRASS || t === G.JUNGLE, want = m.w * m.h / (leafy ? 34 : 24) | 0, tall = (x, y) => { const o = O[K(x, y)]; return o && /^(tree|ftree|rock|big|bigp|stump|dead|bush|scrap)$/.test(o.t) || m.solidSet.has(K(x, y)); };
  for (let i = 0; i < want * 9 && heapList.length < want; i++) {
    const x = 2 + (R() * (m.w - 4) | 0), y = 2 + (R() * (m.h - 4) | 0), t = m.at(x, y), lee = tall(x - 1, y) || tall(x + 1, y) || tall(x, y - 1), r = R(), r2 = R(), r3 = R(); if (!soft(t) || (leafy ? !lee && r > .2 : !lee && r > .3)) continue; if (tall(x, y)) continue;
    const road = [[1, 0], [-1, 0], [0, 1], [0, -1]].some(([a, b]) => [G.DIRT, G.STONE].includes(m.at(x + a, y + b))), room = soft(m.at(x - 1, y)) && soft(m.at(x + 1, y)) && !tall(x - 1, y) && !tall(x + 1, y); let s = leafy ? room ? r2 < .4 ? 2 : 1 : 0 : room ? r2 < .16 ? 4 : r2 < .36 ? 3 : r2 < .52 ? 5 : r2 < .8 ? 2 : 6 : r2 < .6 ? 1 : 0; if (road && s > 2 && s < 5) s = 2;
    const X = x * T + 8 + (r3 - .5) * 9, Y = y * T + 13 - r * 5; if (heapList.some(h => Math.abs(h.x - X) < 22 && Math.abs(h.y - Y) < 13)) continue; heapList.push({ x: X, y: Y, s, k: K(x, y), leafy, i: heapList.length });
  } return heapList;
}
const heapAt = h => { const g = heapsGone[heapKey + h.i]; return g === undefined ? h.s : g; }, heapDown = s => s === 5 ? 6 : s === 6 ? 1 : s - 1;
function drawHeaps(put, g, dt) {
  const O = objs(), so = soil(); for (const h of heaps()) { const s = heapAt(h); if (s < 0 || !inView(h.x, h.y, 34)) continue; if (O[h.k] || so[h.k] || MAP.solidSet.has(h.k) || MAP.id === 'farm' && farmBld(h.x / T | 0, h.y / T | 0)) continue; const c = two((h.leafy ? 'w/leaf' : 'w/heap') + s); if (!c) continue; h.cd = (h.cd || 0) - dt; h.sh = (h.sh || 0) - dt; const w = h.leafy ? LEAFWW[s] : HEAPW[s];
    if (playing && !uiOpen && P.mv && h.cd <= 0 && Math.abs(P.x - h.x) < w * .42 + 3 && P.y > h.y - 7 && P.y < h.y + 4) { h.cd = .2; h.sh = .16; heapsGone[heapKey + h.i] = heapDown(s); const C = h.leafy ? ['#d8621e', '#e8a828', '#a83a1c', '#c8be48'] : ['#ffffff', '#e0eaf8', '#c6d5ee']; if (h.leafy) leaves(h.x, h.y, 6, 9 + s * 5, C); else { puffs(h.x, h.y - 2, 4 + s, '#f4f8fe', .7); fx.burst(h.x, h.y - 4, C, 10 + s * 3, 1.5); } sfx(h.leafy ? 'step_grass' : 'step_snow', h.x, h.y); if (heapDown(s) < 0) heapFind(h); }
    const sh = h.sh > 0 ? Math.round(Math.sin(h.sh * 60)) * .5 : 0; put(h.y - 1, () => { shadow(h.x + 2, h.y + 1, w + 5, .26); g.drawImage(c, half(h.x - c.ax - camX + sh), half(h.y - c.ay - camY)); }); }
}
// now and then something lies under it, three times a day at most
const UNDERIT = { 2: ['red_cap', 'oyster_mushroom', 'wood_ear'], 3: ['snowdrop'] };
function heapFind(h) { const d = S.two.under_ && S.two.under_.d === S.days ? S.two.under_ : S.two.under_ = { d: S.days, n: 0 }; if (d.n >= 3 || !chance(.16)) return; const L = UNDERIT[S.season].filter(id => ITEMS[id] && inTwo(id)); if (!L.length) return; d.n++; dropItem(h.x, h.y, pick(L), 1); sfx('pop'); }
// ---- breath in the cold, light on the snow, leaves that come down
let breathAtW = 2; function coldAir(dt) {
  if (!outdoor() || !inYear()) return; if (S.season === 3) { breathAtW -= dt; if (breathAtW <= 0) { breathAtW = 2.7; const L = [[P.x, P.y, P.dir], ...npcs.filter(n => inView(n.x, n.y, 0)).map(n => [n.x, n.y, n.dir])]; for (const [x, y, d] of L) { const a = d === 1 ? -6 : d === 2 ? 6 : 1, w = rnd(0, .9); if (d === 3) continue; for (let i = 0; i < 4; i++) fx.ps.push({ x: x + a + rnd(-1, 1), y: y - 24 + (NPCKID(x, y) ? 7 : 0), vx: (d === 1 ? -.16 : d === 2 ? .16 : .04) + wind * .06, vy: -rnd(.05, .14), c: '#ffffff', t: -w * 60 - i * 3, l: 34, g: 0, s: i > 1 ? 2 : 1 }); } }
    if (S.weather === 'sun' && S.time > 420 && S.time < 1000 && chance(dt * 5)) { const x = camX + rnd(VW), y = camY + rnd(VH), t = MAP.at(x / T | 0, y / T | 0); if (t === G.GRASS || t === G.JUNGLE || t === G.ICE) ambient.push({ k: 'glint', x, y, t: 0, l: .7, s: 1 }); } }
  if (S.season === 2 && chance(dt * (S.weather === 'wind' ? 14 : 4))) { const O = objs(), x = Math.floor((camX + rnd(VW)) / T), y = Math.floor((camY + rnd(VH + 90)) / T), o = O[K(x, y)]; if (o && (o.t === 'tree' && !/pine|palm|banana|mangrove/.test(o.k) || o.t === 'ftree' && o.g >= 13)) leaves(x * T + 8 + rnd(-16, 16), y * T + 10, 62, 1 + (S.weather === 'wind' ? 1 : 0), LEAFC[(o.v || 0) % 4]); }
}
const NPCKID = (x, y) => npcs.some(n => n.x === x && n.y === y && NPCS[n.id] && NPCS[n.id].look && NPCS[n.id].look.kid), inYear = () => !!S.two && !['rig', 'under', 'greenhouse'].includes(MAP.id);
const LEAFC = [['#d8622a', '#f0a038', '#b83a20'], ['#f0c848', '#e8a03a', '#fbe07c'], ['#c03c30', '#8a2428', '#e8704a'], ['#c8be48', '#9a962a', '#ece486']], GREENBY = [['#6cc04a', '#3f9a34', '#b8e07a'], ['#6cc04a', '#3f9a34', '#b8e07a'], ['#e8a03a', '#d8622a', '#f0c848'], ['#ffffff', '#e4edf9', '#c6d5ee']], DUST0 = { ...DUSTC };
{ const plain = enterMap; enterMap = (...a) => { const r = plain(...a); if (S && MAP) { const s = outdoor() ? S.season : 1; GREENS.splice(0, 3, ...GREENBY[s]); for (const t of [G.GRASS, G.JUNGLE, G.DIRT, G.STONE]) DUSTC[t] = s === 3 ? '#f2f6fd' : DUST0[t]; DUSTC[G.ICE] = '#e4f2fa'; } return r; }; }
// ---- one place in the frame for all of it
{ const plain = drawLifeFloor; drawLifeFloor = g => { if (MAP.ice && MAP.id === 'farm' && P.x > 62 * T && P.y < 6 * T && !S.seen.farbank) { S.seen.farbank = 1; toast('The far bank. Only the ice brings you here.', 'snowdrop'); } if (MAP.ice) for (const k of MAP.holes) { const [x, y] = unK(k); if (!inView(x * T, y * T, 20)) continue; const c = two('w/hole'); if (c) g.drawImage(c, half(x * T + 8 - c.ax - camX), half(y * T + 8 - c.ay - camY)); g.fillStyle = 'rgba(190,226,244,.75)'; const q = Math.sin(clock * 1.3 + x) * 2; g.fillRect(half(x * T + 5 + q - camX), y * T + 7 - camY, 3, .5); g.fillRect(half(x * T + 9 - q - camX), y * T + 9.5 - camY, 2, .5); } plain(g); if (iceTime() && outdoor()) drawTraces(g); }; }
{ const plain = drawProps; drawProps = (put, dt) => { plain(put, dt); if (S.two && outdoor()) { drawHeaps(put, cx2, dt); if (dt) { traceTick(dt); coldAir(dt); } } }; }
// ---- sounds of their own: packed snow under a boot, a hard sole on ice, a blow that runs through the ice
S_('step_snow', 'steps', -31, .2, 6, (o, R) => { grains(o, R, 0, .12, 34, { f: 1500, a: .34, len: .014 }); noise(o, R, 0, .11, { f: 620, f2: 420, q: .7, a: .5, att: .025, pow: 1.5 }); grains(o, R, .06, .07, 12, { f: 2700, a: .12, len: .007 }); });
S_('step_ice', 'steps', -33, .16, 5, (o, R) => { strike(o, R, 0, 'stone', 900 + R() * 200, .22); noise(o, R, .01, .1, { f: 3400, f2: 2200, q: 1.4, a: .16, att: .02 }); });
S_('crack_ice', 'sfx', -24, .45, 4, (o, R) => { strike(o, R, 0, 'stone', 760 + R() * 160, .55); thud(o, 0, 92, .7, .05); for (let i = 0; i < 6; i++) noise(o, R, .03 + i * .035 + R() * .02, .012, { f: 2600 + R() * 1800, q: 3, a: .3 * (1 - i / 8) }); partial(o, .02, 1480 + R() * 300, .1, .22); });
