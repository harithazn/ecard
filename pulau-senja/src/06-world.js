// ---------- ground types ----------
const G = { VOID: 0, GRASS: 1, SAND: 2, WATER: 3, DIRT: 4, STONE: 5, PLANK: 6, CLIFF: 7, JUNGLE: 8, MUD: 9, CAVE: 10, WALL: 11, LAVA: 12, FLOOR: 13, HWALL: 14, ASH: 15, MIST: 16, SOIL: 17, ICE: 18 };
const SOLIDG = new Set([G.VOID, G.WATER, G.CLIFF, G.WALL, G.LAVA, G.HWALL]);
const HARD = new Set([G.PLANK, G.STONE, G.FLOOR, G.HWALL, G.SOIL, G.VOID]);
const TILLABLE = new Set([G.GRASS, G.DIRT, G.JUNGLE, G.SAND, G.MUD, G.ASH, G.MIST, G.SOIL]);
class GMap {
  constructor(id, w, h, base, seed) { this.id = id; this.w = w; this.h = h; this.g = new Uint8Array(w * h).fill(base); this.seed = seed || strSeed(id); this.blds = []; this.exits = []; this.lights = []; this.solidSet = new Set(); this.signs = []; }
  at(x, y) { return x < 0 || y < 0 || x >= this.w || y >= this.h ? G.VOID : this.g[y * this.w + x]; }
  set(x, y, t) { if (x >= 0 && y >= 0 && x < this.w && y < this.h) this.g[y * this.w + x] = t; }
  rect(x, y, w, h, t) { for (let j = y; j < y + h; j++) for (let i = x; i < x + w; i++) this.set(i, j, t); return this; }
  blob(cx, cy, rx, ry, t, only) { for (let y = Math.floor(cy - ry - 2); y <= cy + ry + 2; y++) for (let x = Math.floor(cx - rx - 2); x <= cx + rx + 2; x++) { const d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 + (vnoise(x * .35, y * .35, this.seed) - .5) * .7; if (d < 1 && (!only || only.includes(this.at(x, y)))) this.set(x, y, t); } return this; }
  // open ground with no straight side: a wide soft shape whose edge wanders. It only grows over the ground in `on`, and stops a step short of water
  square(cx, cy, rx, ry, t, on) { const L = new Set(); for (let y = cy - ry - 3 | 0; y <= cy + ry + 3; y++) for (let x = cx - rx - 3 | 0; x <= cx + rx + 3; x++) { const e = Math.pow(Math.abs(x - cx) / rx, 2.3) + Math.pow(Math.abs(y - cy) / ry, 2.3) + (vnoise(x * .22, y * .22, this.seed + 5) - .5) * .85 + (hash2(x >> 1, y >> 1, this.seed) - .5) * .12; if (e < 1 && on.includes(this.at(x, y)) && ![[1, 0], [-1, 0], [0, 1], [0, -1]].some(([a, b]) => this.at(x + a, y + b) === G.WATER)) L.add(K(x, y)); }
    while (L.size) { const q = [[...L][0]]; L.delete(q[0]); for (let i = 0; i < q.length; i++) { const [x, y] = unK(q[i]); for (const k of [K(x + 1, y), K(x - 1, y), K(x, y + 1), K(x, y - 1)]) if (L.delete(k)) q.push(k); } if (q.length > 11) for (const k of q) this.set(...unK(k), t); } return this; } // no lonely crumbs
  path(pts, w, t, skip) { for (let i = 0; i + 1 < pts.length; i++) { const [ax, ay] = pts[i], [bx, by] = pts[i + 1], n = Math.ceil(Math.max(Math.abs(bx - ax), Math.abs(by - ay)) * 2) || 1; for (let k = 0; k <= n; k++) { const x = Math.round(lerp(ax, bx, k / n)), y = Math.round(lerp(ay, by, k / n)); for (let a = 0; a < w; a++) for (let b = 0; b < w; b++) { const X = x + a - (w >> 1), Y = y + b - (w >> 1); if (!skip || !skip.includes(this.at(X, Y))) this.set(X, Y, t); } } } return this; }
  // building: footprint x..x+w-1, bottom row y, d rows deep; door offset
  bld(o0) { const o = wide2(o0); this.blds.push(o); for (let j = 0; j < o.d; j++) for (let i = 0; i < o.w; i++) this.solidSet.add(K(o.x + i, o.y - j)); if (o.door !== undefined) { const k = K(o.x + o.door, o.y); this.solidSet.add(k); this.rect(o.x + o.door - (o.big ? 1 : 0), o.y + 1, o.big ? 3 : 1, 1, this.at(o.x + o.door, o.y + 1) === G.PLANK ? G.PLANK : this.id === 'beach' ? G.SAND : G.DIRT); } return this; }
  exit(x, y, w, h, to, tx, ty) { this.exits.push({ x, y, w, h, to, tx, ty }); return this; }
}
const MAPS = {};
const MAPDEFS = {
  farm() {
    const m = new GMap('farm', 86, 64, G.GRASS);
    m.rect(0, 0, 86, 3, G.CLIFF).rect(0, 0, 2, 64, G.CLIFF).rect(84, 0, 2, 64, G.CLIFF).rect(0, 61, 86, 3, G.CLIFF);
    for (let i = 0; i < 86; i++) { if (vnoise(i * .3, 1, 9) > .5) m.set(i, 3, G.CLIFF); }
    for (let y = 14; y < 59; y++) for (let x = 4; x < 82; x++) { const e = Math.min(x - 3, 82 - x, 59 - y, y - 13); if (e + (vnoise(x * .3, y * .3, 12) - .5) * 5 > 1 && vnoise(x * .17, y * .17, 31) < .63) m.set(x, y, G.DIRT); }
    m.blob(66, 13, 8, 5, G.WATER).blob(13, 52, 6, 4, G.WATER);
    m.rect(34, 0, 3, 6, G.DIRT).rect(34, 58, 3, 6, G.DIRT).rect(80, 24, 6, 3, G.DIRT);
    m.path([[35, 5], [35, 25], [35, 59]], 2, G.DIRT).path([[13, 13], [20, 16], [35, 25], [82, 25]], 2, G.DIRT);
    m.bld({ k: 'home', x: 9, y: 11, w: 7, d: 4, door: 3, act: 'house' });
    m.bld({ k: 'glass', x: 24, y: 11, w: 7, d: 4, door: 3, act: 'greenhouse' });
    m.exit(34, 0, 3, 1, 'jungle', 35, 56).exit(34, 63, 3, 1, 'beach', 11, 3).exit(85, 24, 1, 3, 'village', 2, 25);
    m.farm = 1; m.fish = 'r'; return m;
  },
  village() {
    const m = new GMap('village', 74, 52, G.GRASS);
    m.rect(0, 0, 74, 2, G.CLIFF).rect(0, 50, 74, 2, G.CLIFF);
    m.path([[0, 25], [73, 25]], 3, G.DIRT).path([[37, 0], [37, 51]], 3, G.DIRT).path([[6, 17], [68, 17]], 2, G.DIRT).path([[6, 41], [68, 41]], 2, G.DIRT);
    m.path([[12, 17], [12, 41]], 2, G.DIRT).path([[62, 17], [62, 41]], 2, G.DIRT);
    m.blob(20, 32, 4, 3, G.WATER).blob(54, 32, 4, 2.6, G.WATER); m.square(37, 26.5, 21, 9.4, G.STONE, [G.GRASS, G.DIRT]);
    const S = [['store', 4, 'Rosie\'s Store', '3a8', 'd64', 'kangkung'], ['clinic', 13, 'Clinic', 'eef', '5ab', 'jamu_tonic'], ['museum', 22, 'Museum', 'ecb', '954', 'bronze_drum'], ['cafe', 43, 'Ravi\'s Kitchen', 'fc6', 'c43', 'nasi_lemak'], ['smith', 53, 'Mei Lin\'s Forge', '998', '556', 'hammer'], ['carpenter', 63, 'Miles Carpentry', 'c95', '863', 'wood']];
    S.forEach(([k, x, n, wall, roof, ic]) => m.bld({ k, x, y: 15, w: 7, d: 3, door: 3, act: k, name: n, wall, roof, icon: ic }));
    [['dewi', 4, 'Talia\'s Weaving House', '37a', 'fb5', 'royal_batik'], ['hall', 27, 'Village Hall', 'fed', 'b43', 'royal_seal'], ['home1', 14, '', 'da7', '864'], ['home2', 43, '', '8c9', '953'], ['home3', 53, '', 'f9a', '745'], ['home4', 63, '', 'adf', '864']].forEach(([k, x, n, wall, roof, ic]) => m.bld({ k, x, y: 39, w: 7, d: 3, door: 3, act: k, name: n, wall, roof, icon: ic }));
    m.bld({ k: 'statue', x: 36, y: 25, w: 3, d: 2, act: 'statue' });
    m.bld({ k: 'board', x: 31, y: 21, w: 2, d: 1, act: 'board', name: 'Notice board' }); m.bld({ k: 'trishaw', x: 42, y: 21, w: 3, d: 1, act: 'trishaw', name: 'Trishaw stop' });
    m.exit(0, 24, 1, 3, 'farm', 83, 25).exit(36, 0, 3, 1, 'mountain', 29, 42).exit(36, 51, 3, 1, 'beach', 41, 3).exit(73, 24, 1, 3, 'mangrove', 2, 23);
    m.lights = [[22, 21], [52, 21], [27, 32], [48, 33], [10, 24], [64, 24], [37, 8], [37, 44]]; m.fish = 'r'; return m;
  },
  beach() {
    const m = new GMap('beach', 84, 38, G.SAND);
    m.rect(0, 0, 84, 2, G.CLIFF); for (let x = 0; x < 84; x++) for (let y = 0; y < 38; y++) { const e = 20 + (vnoise(x * .12, 3, 5) - .5) * 7; if (y > e) m.set(x, y, G.WATER); else if (y < 5 + vnoise(x * .2, 8, 2) * 3 && y > 1) m.set(x, y, G.GRASS); }
    m.rect(0, 0, 2, 38, G.CLIFF).rect(82, 0, 2, 38, G.CLIFF);
    m.path([[11, 0], [11, 12], [41, 12], [41, 0]], 2, G.DIRT).path([[41, 12], [70, 12]], 2, G.DIRT);
    m.rect(40, 13, 3, 18, G.PLANK).rect(36, 28, 11, 3, G.PLANK);
    m.bld({ k: 'fishshop', x: 27, y: 10, w: 7, d: 3, door: 3, act: 'fishshop', name: 'Captain Bala\'s Boathouse', wall: '6bc', roof: '357', icon: 'red_snapper' });
    m.bld({ k: 'lighthouse', x: 68, y: 10, w: 5, d: 3, door: 2, act: 'lighthouse', name: 'Old Lighthouse' }); m.bld({ k: 'boat', x: 47, y: 30, w: 4, d: 2, act: 'boat', name: 'Captain Bala\'s boat' });
    m.exit(10, 0, 3, 1, 'farm', 35, 61).exit(40, 0, 3, 1, 'village', 37, 49); m.lights = [[39, 14], [42, 22], [36, 28], [26, 11], [34, 11]]; m.fish = 'o'; return m;
  },
  jungle() {
    const m = new GMap('jungle', 74, 60, G.JUNGLE); m.rect(0, 0, 74, 3, G.CLIFF).rect(0, 0, 2, 60, G.CLIFF).rect(0, 58, 74, 2, G.CLIFF).rect(72, 0, 2, 60, G.CLIFF);
    m.path([[24, 0], [22, 14], [28, 26], [20, 40], [24, 59]], 4, G.WATER, [G.CLIFF]); m.blob(26, 26, 5, 4, G.WATER);
    m.path([[35, 59], [35, 44], [38, 30], [73, 30]], 2, G.DIRT).path([[36, 42], [10, 42], [12, 18]], 2, G.DIRT).path([[40, 30], [50, 17]], 2, G.DIRT);
    m.rect(17, 41, 9, 2, G.PLANK).blob(52, 44, 7, 5, G.GRASS).blob(60, 12, 6, 4, G.GRASS).blob(12, 20, 6, 5, G.STONE);
    m.bld({ k: 'temple', x: 9, y: 14, w: 7, d: 4, door: 3, act: 'temple', name: 'Sunken Temple', big: 1 }); m.bld({ k: 'hut', x: 48, y: 14, w: 5, d: 3, door: 2, act: 'hut', name: 'Old Moss\'s Hut', wall: '864', roof: '7a4', icon: 'spirit_lotus' });
    m.exit(34, 59, 3, 1, 'farm', 35, 3).exit(73, 29, 1, 3, 'mountain', 2, 31); m.lights = [[46, 15], [54, 15]]; m.fish = 'r'; return m;
  },
  mountain() {
    const m = new GMap('mountain', 64, 46, G.GRASS); m.rect(0, 0, 64, 9, G.CLIFF).rect(0, 44, 64, 2, G.CLIFF).rect(62, 0, 2, 46, G.CLIFF).rect(0, 0, 2, 46, G.CLIFF).blob(52, 12, 10, 5, G.CLIFF).blob(6, 12, 6, 5, G.CLIFF);
    m.blob(46, 29, 11, 7, G.WATER); m.path([[29, 45], [29, 22], [18, 12]], 2, G.DIRT).path([[0, 31], [29, 31]], 2, G.DIRT).path([[29, 20], [36, 16]], 2, G.DIRT).rect(36, 28, 5, 2, G.PLANK);
    m.bld({ k: 'cave', x: 16, y: 9, w: 5, d: 3, door: 2, act: 'caves', name: 'Echo Caves', big: 1 }); m.bld({ k: 'lodge', x: 33, y: 14, w: 7, d: 3, door: 3, act: 'lodge', name: 'Adventurers\' Lodge', wall: 'b74', roof: '633', icon: 'temple_kris' });
    m.exit(28, 45, 3, 1, 'village', 37, 3).exit(0, 30, 1, 3, 'jungle', 71, 30); m.lights = [[15, 11], [21, 11], [32, 15], [40, 15]]; m.fish = 'l'; return m;
  },
  mangrove() {
    const m = new GMap('mangrove', 60, 48, G.MUD); m.rect(0, 0, 60, 2, G.CLIFF).rect(0, 46, 60, 2, G.CLIFF).rect(58, 0, 2, 48, G.CLIFF).rect(0, 0, 2, 48, G.CLIFF); m.rect(0, 22, 3, 3, G.DIRT);
    for (let y = 2; y < 46; y++) for (let x = 6; x < 58; x++) if (vnoise(x * .13, y * .13, 21) > .54) m.set(x, y, G.WATER);
    m.path([[2, 23], [22, 23], [22, 10], [44, 10]], 2, G.PLANK).path([[22, 23], [22, 36], [48, 36], [48, 22]], 2, G.PLANK).blob(46, 10, 5, 4, G.JUNGLE).blob(48, 20, 5, 3, G.JUNGLE).blob(10, 38, 5, 4, G.JUNGLE).path([[22, 36], [10, 38]], 2, G.PLANK);
    m.exit(0, 22, 1, 3, 'village', 71, 25); m.lights = [[20, 21], [24, 34], [46, 34], [24, 12]]; m.fish = 'm'; return m;
  },
  coral() { const m = isle('coral', G.SAND, G.GRASS); m.bld({ k: 'cshop', x: 34, y: 24, w: 6, d: 3, door: 2, act: 'cshop', name: 'Coral Isle Trader', wall: 'f9a', roof: '3bc', icon: 'sunset_coral' }); m.fish = 's'; return m; },
  ember() { const m = isle('ember', G.ASH, G.ASH); m.rect(16, 6, 26, 6, G.CLIFF); m.blob(14, 22, 3, 2, G.LAVA).blob(42, 20, 3, 2, G.LAVA); m.bld({ k: 'volcano', x: 27, y: 12, w: 5, d: 3, door: 2, act: 'volcano', name: 'Mount Ember', big: 1 }); m.bld({ k: 'eshop', x: 36, y: 29, w: 6, d: 3, door: 2, act: 'eshop', name: 'Ember Isle Trader', wall: '544', roof: 'c42', icon: 'emberfruit' }); m.fish = 'o'; return m; },
  mist() { const m = isle('mist', G.MIST, G.MIST); m.blob(20, 18, 4, 3, G.WATER); m.bld({ k: 'altar', x: 27, y: 16, w: 5, d: 2, act: 'altar', name: 'Altar of the First Tide' }); m.fish = 'd'; return m; },
  house() { const L = S ? S.houseLv : 0, w = 12 + L * 4, h = 10 + L * 2; const m = new GMap('house', w, h, G.VOID); m.rect(1, 1, w - 2, 3, G.HWALL).rect(1, 4, w - 2, h - 5, G.FLOOR); const d = w >> 1; m.set(d, h - 1, G.FLOOR); m.indoor = 1; m.door = [d, h - 2]; m.decor = houseLook(L, [['paper', 'f4dca8', 'd8783a'], ['plank', 'e8bc78', '9a6a3a'], ['paper', 'e4ecd0', '5a8a5a'], ['dado', 'f4e8d0', '7a3a4a'], ['batik', '2f7a8a', 'f0c860']][L], [['plank', 'c8874c'], ['plank', 'd09a58'], ['plank', 'b0683a'], ['plank', '9a5430'], ['plank', 'b87a48']][L]); m.exit(d, h - 1, 1, 1, 'farm', ...homeStep()); m.bld({ k: 'fit', pk: 'hatch', o: {}, x: 1, y: h - 2, w: 2, d: 1, layer: 'flat', act: 'basement', lab: 'Go down' }); for (const [k, x, y, w_, d_, o] of [['bed', 2, 6, 2, 3], ['kitchen', w - 5, 4, 4, 1], ['calendar', 6, 3, 1, 1], ['album', 4, 3, 1, 1, { lab: 'Decorate' }]]) { let q = kitAt(k, x, y); if (!q) continue; const bad = ([X, Y]) => m.blds.some(b => X < b.x + b.w && b.x < X + w_ && Y - d_ < b.y && b.y - b.d < Y) || Y >= h - 2 && X <= d && X + w_ > d; if (bad(q)) q = [x, y]; for (let r = 1; bad(q) && r < w; r++) q = [r, y]; m.bld({ k, x: q[0], y: q[1], w: w_, d: d_, act: k, ...o }); } return m; },
  greenhouse() { const m = new GMap('greenhouse', 20, 18, G.VOID); m.rect(1, 1, 18, 2, G.HWALL).rect(1, 3, 18, 14, G.FLOOR).rect(3, 4, 14, 11, G.SOIL); m.set(10, 17, G.FLOOR); m.rect(1, 3, 1, 3, G.WATER); m.indoor = 1; m.farm = 1; m.exit(10, 17, 1, 1, 'farm', siteOf('glass')[0] + 3, siteOf('glass')[1] + 1); m.fish = 'r'; return m; },
};
function isle(id, rim, inner) {
  const m = new GMap(id, 60, 48, G.WATER); m.blob(30, 23, 23, 17, rim).blob(30, 21, 17, 12, inner); m.rect(28, 36, 4, 9, G.PLANK).rect(25, 42, 10, 3, G.PLANK);
  m.path([[30, 36], [30, 18]], 2, id === 'coral' ? G.DIRT : id === 'ember' ? G.STONE : G.STONE); m.bld({ k: 'boat', x: 35, y: 44, w: 4, d: 2, act: 'boat', name: 'Boat home' }); m.lights = [[27, 40], [33, 40]]; return m;
}
let MAP = null;
// A lamp belongs beside the road: not in it, not in the sea, not at a door. Each one moves to the nearest spot that is right for it.
const paved = g => g === G.DIRT || g === G.STONE || g === G.ROAD;
function lampFits(m, x, y) {
  const g = m.at(x, y); if (x < 1 || y < 2 || x > m.w - 2 || y > m.h - 2 || SOLIDG.has(g) || paved(g) || g === G.SOIL) return false; if (g === G.PLANK && m.id !== 'rig' && m.at(x - 1, y) !== G.WATER && m.at(x + 1, y) !== G.WATER) return false;
  return !m.blds.some(b => x >= b.x - 1 && x <= b.x + b.w && y > b.y - b.d - 1 && y <= b.y || (b.door !== undefined || b.act) && Math.abs(x - b.x - (b.door === undefined ? b.w / 2 : b.door)) < 2.1 && y > b.y && y < b.y + 5);
}
function setLamps(m) {
  if (m.indoor || m.dun || !m.lights.length) return m; const out = [];
  for (const [x, y] of m.lights) { let best = null, bd = 99; for (let b = -7; b <= 7; b++) for (let a = -7; a <= 7; a++) { const d = Math.hypot(a, b); if (d < bd && lampFits(m, x + a, y + b) && !out.some(q => Math.hypot(q[0] - x - a, q[1] - y - b) < 3)) { bd = d; best = [x + a, y + b]; } } if (best) out.push(best); }
  m.lights = out; return m;
}
function getMap(id) { if (!MAPS[id]) MAPS[id] = id.startsWith('in:') ? buildRoom(id) : resite(dressMap(setLamps(MAPDEFS[id]()))); return MAPS[id]; }
// ---------- dungeons ----------
const DUN = {
  caves: { floors: 100, lv: f => 1 + f * .5, themes: [[0, 'Mossy Halls', '6a6a58', '4a5248', 'cave'], [25, 'Crystal Galleries', '5d6480', '3f4468', 'cave'], [50, 'Bone Gardens', '85765f', '55483c', 'cave'], [75, 'Shadow Deep', '4a4260', '2a2440', 'cave']], rock: ['8a8878', '8088a0', 'a09080', '6a6288'], home: ['mountain', 18, 11], fish: 'c',
    mons: [[0, 'slime', '6d6', 'bfb', 'slime_jelly'], [0, 'bat', '547', '87a', 'bat_wing'], [5, 'mushroom', 'd43', 'fff', 'spore_dust'], [10, 'crab', 'a75', 'fa8', 'crab_claw_tip'], [15, 'frog', '7a4', 'dfb', 'frog_croak_sac'], [25, 'slime', '6bf', 'dff', 'slime_jelly'], [25, 'spider', '436', 'e3a', 'spider_silk'], [30, 'golem', '889', '6df', 'golem_core'], [38, 'bat', '247', '6bf', 'bat_wing'], [50, 'skeleton', 'edc', 'f44', 'bone_shard'], [55, 'snake', 'ba7', 'e64', 'bone_shard'], [60, 'mimic', 'a63', 'fc4', 'hardwood'], [75, 'ghost', '96d', 'fbf', 'ghost_wisp'], [78, 'imp', '537', 'f5a', 'coal'], [85, 'spider', '213', 'a4f', 'spider_silk']],
    boss: { 25: ['King Crab', 'crab', 'd42', 'fd5', 'king_crab_crown'], 50: ['Stone Guardian', 'golem', '788', '5be', 'stone_guardian_eye'], 75: ['Bone Naga', 'naga', 'dcb', 'f44', 'diamond'], 100: ['Echo Queen', 'ghost', 'a7e', 'fdf', 'starmetal_bar'] } },
  temple: { floors: 60, lv: f => 26 + f * .6, themes: [[0, 'Flooded Court', '5f8a80', '3a5a58', 'temple'], [20, 'Hall of Masks', '8a7a55', '5a4a38', 'temple'], [40, 'Drowned Throne', '4a7088', '2a4058', 'temple']], rock: ['7a9a90', 'a09070', '6a90a8'], home: ['jungle', 12, 16], fish: 't',
    mons: [[0, 'frog', '3a8', 'cfd', 'frog_croak_sac'], [0, 'jelly', 'e8d', 'fcf', 'jelly_tentacle'], [5, 'snake', '3a6', 'fd4', 'snake_fang'], [10, 'imp', '7a7', 'c33', 'toyol_sock', 'Toyol'], [20, 'mummy', 'dcb', '4f8', 'temple_bandage'], [25, 'golem', 'a95', '5fc', 'golem_core'], [30, 'mimic', '864', 'fd4', 'mimic_splinter'], [40, 'ghost', '8df', 'fff', 'ghost_wisp'], [45, 'mummy', '8ab', 'f84', 'cursed_coin']],
    boss: { 30: ['Priest King', 'mummy', 'da4', '4f8', 'priest_kings_staff'], 60: ['Lotus Leviathan Shade', 'naga', '39a', 'fbd', 'leviathan_scale'] } },
  volcano: { floors: 100, lv: f => 50 + f * .5, themes: [[0, 'Ash Tunnels', '6a5a55', '453a3a', 'volcano'], [35, 'Magma Veins', '6a4038', '40242a', 'volcano'], [70, 'Heart of Fire', '55283a', '2e1424', 'volcano']], rock: ['807068', '905048', '703848'], home: ['ember', 29, 14], fish: 'v',
    mons: [[0, 'lizard', 'a64', 'fc4', 'lizard_scale'], [0, 'slime', 'e42', 'fc3', 'magma_glob'], [8, 'bat', '422', 'f73', 'ash_feather'], [15, 'fire', 'f62', 'fe5', 'fire_essence'], [30, 'golem', '433', 'f62', 'golem_core'], [35, 'imp', 'c33', 'fd4', 'imp_horn'], [50, 'skeleton', '654', 'f84', 'bone_shard'], [60, 'snake', '311', 'f62', 'magma_glob'], [70, 'fire', '5bf', 'fff', 'fire_essence'], [80, 'lion', 'c42', 'fd4', 'ash_feather', 'Barong Cub']],
    boss: { 50: ['Molten Barong', 'lion', 'e63', 'fd4', 'molten_heart'], 100: ['Naga of Mount Ember', 'naga', 'fa2', 'e33', 'naga_gold_horn'] } },
};
function dungeonFloor(id, f) {
  const D = DUN[id], boss = D.boss[f], w = boss ? 24 : 34 + ri(0, 8), h = boss ? 20 : 26 + ri(0, 6), m = new GMap('dun', w, h, G.WALL, ri(1, 1e6));
  let ti = 0; D.themes.forEach((t, i) => { if (f >= t[0]) ti = i; });
  Object.assign(m, { dun: id, floor: f, theme: D.themes[ti], ti, objs: {}, soil: {}, fish: D.fish, name: `${D.themes[ti][1]}, floor ${f}` });
  if (boss) m.blob(w / 2, h / 2, w / 2 - 2, h / 2 - 2, G.CAVE);
  else {
    const c = new Uint8Array(w * h); for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) c[y * w + x] = x < 2 || y < 3 || x > w - 3 || y > h - 3 || chance(.43) ? 1 : 0;
    for (let k = 0; k < 5; k++) { const o = c.slice(); for (let y = 1; y < h - 1; y++) for (let x = 1; x < w - 1; x++) { let n = 0; for (let j = -1; j < 2; j++) for (let i = -1; i < 2; i++) n += o[(y + j) * w + x + i]; c[y * w + x] = n >= 5 || x < 2 || y < 3 || x > w - 3 || y > h - 3 ? 1 : 0; } }
    const seen = new Uint8Array(w * h); let best = []; for (let i = 0; i < w * h; i++) if (!c[i] && !seen[i]) { const q = [i]; seen[i] = 1; for (let k = 0; k < q.length; k++) for (const d of [1, -1, w, -w]) { const n = q[k] + d; if (!c[n] && !seen[n]) { seen[n] = 1; q.push(n); } } if (q.length > best.length) best = q; }
    if (best.length < 170) return dungeonFloor(id, f);
    best.forEach(i => m.g[i] = G.CAVE);
    if (chance(.4)) { const p = pick(best); m.blob(p % w, p / w | 0, ri(2, 4), 2, id === 'volcano' ? G.LAVA : G.WATER, [G.CAVE]); }
  }
  const open = []; const reach = new Set(); let start;
  const all = []; for (let y = 1; y < h - 1; y++) for (let x = 1; x < w - 1; x++) if (m.at(x, y) === G.CAVE) all.push([x, y]);
  const comp = (sx, sy) => { const q = [[sx, sy]], s = new Set([K(sx, sy)]); for (let i = 0; i < q.length; i++) for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const X = q[i][0] + a, Y = q[i][1] + b, k = K(X, Y); if (!s.has(k) && m.at(X, Y) === G.CAVE) { s.add(k); q.push([X, Y]); } } return q; };
  let area = []; for (let i = 0; i < 8 && area.length < all.length * .5; i++) { const s = pick(all), a = comp(...s); if (a.length > area.length) area = a; }
  start = boss ? area.reduce((a, b) => b[1] > a[1] || b[1] === a[1] && Math.abs(b[0] - w / 2) < Math.abs(a[0] - w / 2) ? b : a) : pick(area); m.start = start; m.up = K(...start); m.objs[m.up] = { t: 'ladderup' };
  for (const [x, y] of area) if (Math.abs(x - start[0]) + Math.abs(y - start[1]) > 3) { open.push([x, y]); reach.add(K(x, y)); }
  open.sort(() => Math.random() - .5); m.open = open; m.monsters = [];
  if (boss) { m.boss = 1; return m; }
  const lv = D.lv(f), nr = Math.floor(open.length * .13), rc = D.rock[ti];
  for (let i = 0; i < nr && open.length; i++) { const [x, y] = open.pop(); m.objs[K(x, y)] = dungeonRock(id, f, lv, rc); }
  if (chestFloor(id, f)) { const p = open.pop(); m.objs[K(...p)] = { t: 'dchest', tier: clamp(Math.floor(lv / 20 + rnd(-.4, 1)), 0, 5) }; }
  for (let i = 0; i < 4; i++) if (chance(.4)) { const p = open.pop(); m.objs[K(...p)] = { t: 'pot', v: ri(0, 2) }; }
  if (chance(.35)) { const p = open.pop(); m.objs[K(...p)] = { t: 'dig' }; }
  if (id === 'caves' && chance(.5)) { const p = open.pop(); m.objs[K(...p)] = { t: 'forage', id: pick(['cave_moss', 'straw_mushroom', 'cave_moss']) }; }
  const pool = D.mons.filter(q => q[0] <= f).slice(-6), n = 4 + ri(0, 4) + Math.floor(f / 30);
  for (let i = 0; i < n; i++) { const p = open[Math.floor(open.length * i / n)]; if (p) m.monsters.push(makeMonster(pick(pool), lv, p[0], p[1])); }
  m.ladderRock = null; const rocks = Object.keys(m.objs).filter(k => m.objs[k].t === 'rock'); if (rocks.length) m.ladderRock = pick(rocks); else m.objs[K(...open.pop())] = { t: 'ladder' };
  if (f % 5 === 0) { const p = open.find(p => !m.objs[K(...p)]); if (p) m.objs[K(...p)] = { t: 'ladder' }; }
  m.lights = open.filter((p, i) => i % 34 === 0 && m.at(p[0], p[1] - 1) !== G.CAVE).slice(0, 6); return m;
}
function dungeonRock(id, f, lv, rc) {
  const tiers = id === 'caves' ? [[1, 0], [20, 1], [45, 2], [75, 5]] : id === 'temple' ? [[1, 1], [1, 2], [30, 5]] : [[1, 2], [50, 5]], av = tiers.filter(t => f >= t[0]).map(t => t[1]);
  const o = { t: 'rock', c: rc, v: ri(0, 5), hp: Math.round(3 + lv * .34) };
  if (chance(.2)) { o.ore = ORES[chance(.6) ? av[av.length - 1] : pick(av)]; if (o.ore === 'starmetal_ore' && chance(.65)) o.ore = 'gold_ore'; if (o.ore === 'copper_ore' && chance(.3) || o.ore === 'iron_ore' && chance(.15)) o.ore = 'tin_ore'; else if ((o.ore === 'iron_ore' && lv > 14 || o.ore === 'gold_ore') && chance(.3)) o.ore = 'silver_ore'; o.hp = Math.round(o.hp * 1.3); } else if (chance(.05)) o.ore = 'coal'; else if (chance(.05 + lv * .0006)) { const gs = Object.values(GEMS).filter(g => g.pw > 0 && g.pw <= Math.max(lv + 3, f * .64) && g.pw >= lv * .35 - 6); if (gs.length) { o.ore = pick(gs).id; o.gem = 1; } }
  return o;
}
function makeMonster(q, lv, x, y, boss) {
  const [, type, c1, c2, drop, nm] = q, base = 14 + lv * 4 + lv * lv * .06, mul = { slime: .8, bat: .55, golem: 1.7, ghost: .8, fire: .7, imp: .7, mimic: 1.4, lion: 1.5 }[type] || 1, df = DIFF[S.diff];
  const hp = Math.round(base * mul * df.hp * (boss ? 9 : rnd(.9, 1.1)));
  return { type, c1, c2, drop, name: nm || cap(type), x: x * T + 8, y: y * T + 12, hp, max: hp, dmg: Math.round((5 + lv * .72) * df.dmg * (boss ? 1.35 : 1)), spd: ({ slime: .42, bat: .85, golem: .3, ghost: .55, fire: .6, spider: .8, snake: .75, imp: .9, crab: .5, frog: .5, mushroom: .35, jelly: .4, lion: .7, naga: .55, mimic: 0 }[type] || .5), lv, boss, t: rnd(100), vx: 0, vy: 0, hurt: 0, cd: 60, state: 0, xp: Math.round((4 + lv * 1.1) * (boss ? 14 : 1)) };
}
// ---------- ground painter: noise-warped tile borders so coasts and paths look organic ----------
const GCOL = { Spring: { grass: '44a81c', jungle: '1f8a30' }, Summer: { grass: '6cb41a', jungle: '3a9224' }, Autumn: { grass: 'c89a34', jungle: 'a8742a' }, Winter: { grass: 'dfeaf4', jungle: 'ccdde9' },
};
// ---------- buildings ----------
function houseSprite(o) {
  if (ruined(o.k)) return ruinSprite(o, sitePhase(o.k));
  if (o.k === 'fit') return pieceSprite(o.pk, o.o); if (o.k === 'folk') return personSprite(o.id, o.lk, o.back ? 3 : 0, 0); if (o.k === 'bed') return pieceSprite('bigbed', { v: S.houseLv, a: ['a8622e', '9a5228', '8a4426', '7a3a2a', 'b87a30'][S.houseLv], b: ['4a8f9a', '3a6ab0', 'c8483a', '7a4aa0', 'd8942a'][S.houseLv] }); if (o.k === 'kitchen') return pieceSprite('range', { a: ['a8622e', '9a5228', '8a4426', '7a3a2a', 'b87a30'][S.houseLv] }); if (o.k === 'calendar' || o.k === 'album') return pieceSprite(o.k);
  const wide = worldSprite(o); if (wide) return wide;
  return spr('bld' + o.k + o.x + (o.k === 'glass' ? S.flags.greenhouse : '') + (o.k === 'lighthouse' ? restoreCount() : '') + (o.k === 'home' ? S.houseLv : ''), () => {
    const W = o.w * 16 + 8, H = 104, p = new Px(W, H), x0 = 4, x1 = W - 5, by = H - 2, cx = W >> 1;
    if (['statue', 'board', 'trishaw', 'bed', 'kitchen', 'calendar', 'altar', 'boat'].includes(o.k)) return propSprite(o);
    if (o.k === 'cave' || o.k === 'volcano') { const c = o.k === 'cave' ? 'a08868' : '6a4a4c'; { const rk = tx('rock', o.k === 'cave' ? '9c7820' : '6a4a48'); p.ell(cx, by - 14, W / 2 - 4, 40, c, 1); p.map((v, x, y) => { const q = texRaw['rock' + (o.k === 'cave' ? '9c7820' : '6a4a48')][(y & 127) * 128 + (x & 127)]; return tone(q, y < by - 38 ? .5 : x > cx + W / 4 ? -.7 : 0); }); if (o.k === 'cave') for (let x = 0; x < W; x++) for (let y = 0; y < H; y++) if (p.get(x, y) !== -1) { for (let k = 0; k < 3 + hash2(x >> 1, 4) * 5; k++) p.set(x, y + k - 1, tone('44a81c', .9 - k * .35)); break; } } p.ell(cx, by - 4, 16, 24, '1a1020', 1).rect(cx - 16, by - 4, 33, 6, '1a1020'); p.rect(cx - 19, by - 28, 4, 30, '853').rect(cx + 16, by - 28, 4, 30, '853').rect(cx - 21, by - 31, 43, 5, 'a63'); if (o.k === 'volcano') { p.ell(cx, by - 2, 10, 5, 'e52', 1).ell(cx, by - 1, 6, 3, 'fc4', 1); } p.map((v, x, y) => y > by ? -1 : v); return p.out().canvas(); }
    if (o.k === 'temple') { const c = '8a9a80'; for (let i = 0; i < 5; i++) p.box(x0 + i * 9, by - 18 - i * 14, x1 - x0 - i * 18, 18, c); p.rect(cx - 9, by - 28, 19, 30, '10202a').rect(cx - 12, by - 32, 25, 5, 'da4').box(cx - 13, by - 28, 4, 30, 'a8b898').box(cx + 10, by - 28, 4, 30, 'a8b898'); p.ell(cx, by - 62, 7, 7, 'da4').set(cx - 3, by - 63, '211').set(cx + 3, by - 63, '211').rect(cx - 3, by - 59, 7, 1, '211'); for (let i = 0; i < 26; i++) { const x = hash2(i, 5) * W | 0, y = by - 8 - hash2(i, 6) * 60 | 0; if (p.get(x, y) !== -1 && p.get(x, y) !== 0x10202a) p.line(x, y, x, y + 3 + hash2(i, 7) * 6, '5a4'); } return p.out().canvas(); }
    if (o.k === 'lighthouse') { const n = restoreCount(), lit = n >= 8; for (let y = 0; y < 84; y++) { const w = lerp(11, 19, y / 84); for (let x = -w; x <= w; x++) p.set(cx + x, by - 84 + y, tone((y / 12 | 0) % 2 ? (n > 3 ? 'e2574c' : 'a8746a') : (n > 1 ? 'fff' : 'c8bfae'), x < -w * .4 ? .8 : x > w * .5 ? -1.2 : 0)); } p.rect(cx - 15, by - 86, 31, 3, '643').rect(cx - 9, by - 98, 19, 12, lit ? 'ffe680' : n > 5 ? 'bde' : '7a8a90').poly([[cx - 12, by - 98], [cx, by - 104], [cx + 13, by - 98]], 'b43'); p.rect(cx - 5, by - 16, 11, 18, '643').rect(cx - 4, by - 15, 9, 17, '953').set(cx + 3, by - 7, 'fc4'); if (n < 4) for (let i = 0; i < 7; i++) p.line(cx - 10 + i * 3, by - 70 + i * 8, cx - 6 + i * 3, by - 64 + i * 8, '875'); return p.out().canvas(); }
    if (o.k === 'glass') { const ok = S.flags.greenhouse, fr = ok ? 'f4f0e4' : 'a08468', gl = ok ? '8ae0d8' : '6a8484', yb = by - 8, yt = yb - 34; for (let y = yb; y <= by; y++) for (let x = x0 - 1; x <= x1 + 1; x++) { const r = (y - yb) >> 2, u = (x + r * 5) % 10; p.set(x, y, tone('b0785a', u === 9 || (y - yb) % 4 === 3 ? -2.2 : (hash2((x + r * 5) / 10 | 0, r, 5) - .5) * 1.1)); }
      const pane = (x, y, t) => { const u = (x * 2 + y * 3) % 46; let c = tone(gl, t + (u < 5 ? 1.5 : u < 8 ? .8 : 0)); if (ok && y > yb - 13 - hash2(x >> 2, 3) * 12) c = tone(['2f9a22', '43b01c', '1d8626'][(x >> 2) % 3], hash2(x, y) * 1.4 - .5); return c; }; for (let y = yt; y < yb; y++) for (let x = x0; x <= x1; x++) p.set(x, y, pane(x, y, 0)); const T0 = yt - 30; for (let y = T0; y < yt; y++) { const t = (y - T0) / 30, a = lerp(x0 + 24, x0 - 4, t), b = lerp(x1 - 24, x1 + 4, t); for (let x = Math.round(a); x <= b; x++) p.set(x, y, tone(gl, (x < cx ? .5 : -.4) + ((x * 2 + y * 3) % 46 < 6 ? 1.3 : 0))); }
      const bm = (ax, ay, bx, by2) => p.line(ax + 1, ay + 1, bx + 1, by2 + 1, OUTC, 2).line(ax, ay, bx, by2, fr, 2); for (let i = 0; i <= 6; i++) { const t = i / 6; bm(lerp(x0 + 24, x1 - 24, t), T0, lerp(x0 - 3, x1 + 3, t), yt); bm(lerp(x0, x1, t), yt, lerp(x0, x1, t), yb); } bm(x0 + 10, T0 + 15, x1 - 10, T0 + 15); bm(x0 + 22, T0 - 1, x1 - 22, T0 - 1); p.rect(x0 - 5, yt - 1, x1 - x0 + 11, 4, OUTC).rect(x0 - 4, yt, x1 - x0 + 9, 2, fr); bm(x0, yt + 18, x1, yt + 18);
      if (!ok) { for (let i = 0; i < 9; i++) { const X = x0 + 5 + i * 11 + hash2(i, 1) * 5, Y = yt - 18 + hash2(i, 2) * 40; p.poly([[X, Y], [X + 8, Y + 2], [X + 4, Y + 6], [X + 7, Y + 11], [X, Y + 8]], '22303a'); } for (let i = 0; i < 26; i++) { let x = x0 + hash2(i, 4) * (x1 - x0), y = by; for (let k = 0; k < 10 + hash2(i, 5) * 42; k++) { y--; x += Math.sin(k * .5 + i) * .7; p.set(x, y, tone('3a9a1e', k % 4 ? -.4 : .6)); if (k % 4 === 0) p.set(x + 1, y, tone('5ab81c', .5)).set(x - 1, y, '2a8a1a'); } } }
      p.rect(cx - 10, yb - 28, 21, 30, OUTC).rect(cx - 9, yb - 27, 19, 29, fr).rect(cx - 6, yb - 23, 13, 25, ok ? '6acac8' : '3a4a50').rect(cx, yb - 23, 1, 25, OUTC).set(cx + 3, yb - 9, 'ffd23a').set(cx - 2, yb - 9, 'ffd23a'); return p.out().canvas(); }
    const wall = o.k === 'home' ? ['c88a44', 'd89a4c', 'f0c878', 'f8dca0', 'fff0d0'][S.houseLv] : o.wall, rf = o.k === 'home' ? ['b8882c', 'a85a2c', 'd0482a', 'b8302c', '1f7a88'][S.houseLv] : o.roof;
    const hk = o.k.replace(/^fb(coop|barn|shed)\d*$/, 'fb$1'); return drawHouse(o, HOUSESTYLE[o.k] || HOUSESTYLE[hk] || styleFor(o), wall, rf);
  });
}
function propSprite(o) {
  const W = o.w * 16 + 8, p = new Px(W, 72), cx = W >> 1, by = 70;
  switch (o.k) {
    case 'statue': { for (let y = 0; y < 13; y++) for (let x = -26; x <= 26; x++) { const e = (x / 26) ** 2 + ((y - 6) / 7) ** 2; if (e < 1 || y > 6 && Math.abs(x) < 26 - (y - 6) * .4) { const u = (x + 40) % 9; p.set(cx + x, by - 14 + y, tone('b8a48c', y > 7 ? (u === 8 ? -2 : -.5 - (x > 8 ? .7 : 0)) : .7)); } } p.ell(cx, by - 9, 22, 5, '1f7ab0', 1).ell(cx, by - 8.6, 20, 4, '3aa8d8', 1); for (let i = 0; i < 5; i++) p.rect(cx - 16 + i * 7, by - 10 + i % 3, 4, 1, 'c8f4ff'); OL(p, cx - 9, by - 24, 19, 17, 'c0ac94'); OL(p, cx - 11, by - 26, 23, 5, 'd8c4a8'); p.rect(cx - 5, by - 18, 10, 6, 'e8b83a').rect(cx - 4, by - 17, 8, 4, 'c08a20');
      const body = []; for (let i = 0; i < 64; i++) { const t = i / 63; body.push([cx + Math.sin(t * 7.2 + .4) * (9 - t * 4), by - 27 - t * 32, 5.2 - t * 1.6]); } body.forEach(([x, y, r], i) => p.ell(x, y, r, r * .8, tone('2f9a80', i % 6 < 2 ? .5 : -.2))); body.forEach(([x, y, r], i) => { if (i % 5 === 0) p.set(x - 1, y, 'ffd23a').set(x + 1, y, 'f0b01a'); }); const [hx_, hy] = body[63]; p.poly([[hx_ - 10, hy + 6], [hx_ - 6, hy - 8], [hx_ + 8, hy - 8], [hx_ + 11, hy + 6]], '1f7a68', x => tone('1f7a68', (x | 0) % 4 === 0 ? 1 : 0)).ell(hx_ + 1, hy - 1, 6, 5, '3ab094').rect(hx_ + 5, hy - 1, 5, 4, '3ab094').set(hx_ + 3, hy - 3, 'ff4a2a').set(hx_ + 4, hy - 3, 'ff4a2a').rect(hx_ + 6, hy + 3, 4, 1, 'fff4e0'); p.poly([[hx_ - 5, hy - 7], [hx_ - 4, hy - 12], [hx_ - 1, hy - 9], [hx_ + 1, hy - 13], [hx_ + 3, hy - 9], [hx_ + 6, hy - 12], [hx_ + 7, hy - 7]], 'ffcf3a'); break; }
    case 'board': for (const x of [4, W - 10]) OL(p, x, by - 40, 6, 40, '8a4f24'); OL(p, 1, by - 38, W - 2, 26, 'b0702c'); p.rect(3, by - 36, W - 6, 22, 'd89a50'); for (const [x, y, w, h, c] of [[5, 34, 10, 10, 'fff4d8'], [17, 35, 8, 12, 'ffe6a0'], [27, 33, 9, 9, 'fff4d8'], [7, 22, 8, 7, 'd8ecff'], [27, 22, 8, 7, 'ffd8d0']]) { OL(p, x, by - y, w, h, c); p.rect(x + 2, by - y + 3, w - 4, 1, '8a6a50').rect(x + 2, by - y + 5, w - 5, 1, 'b09070').set(x + (w >> 1), by - y + 1, 'e8302a'); } shingles(p, (x, y) => Math.abs(x - cx) < 14 + (y - by + 46) * 1.1 ? { t: x < cx ? .3 : -.6 } : 0, 0, by - 46, W, by - 38, 'c8442a'); break;
    case 'trishaw': for (const x of [12, 40]) { for (let i = 0; i < 26; i++) p.set(x + Math.cos(i / 26 * TAU) * 8, by - 9 + Math.sin(i / 26 * TAU) * 8, '333').set(x + Math.cos(i / 26 * TAU) * 7, by - 9 + Math.sin(i / 26 * TAU) * 7, '555'); p.line(x - 6, by - 9, x + 6, by - 9, '999').line(x, by - 15, x, by - 3, '999'); } p.box(20, by - 24, 24, 14, 'd44').poly([[18, by - 26], [22, by - 40], [46, by - 40], [48, by - 26]], '3a8').rect(18, by - 27, 30, 3, 'fc4').line(12, by - 9, 14, by - 26, '888', 2).rect(8, by - 27, 9, 2, '444').rect(9, by - 20, 8, 3, '532'); break;
    case 'bed': { const lv = S.houseLv, c = ['5b8', '48b', 'c55', '95c', 'fb4'][lv]; p.box(2, by - 44, W - 5, 14, 'a56a3a').rect(4, by - 32, W - 9, 12, 'fff').box(7, by - 30, 11, 7, 'e8f0ff').box(21, by - 30, 11, 7, 'e8f0ff').box(2, by - 22, W - 5, 22, c).rect(4, by - 20, W - 9, 3, tone(c, 2)); for (let x = 6; x < W - 8; x += 6) p.rect(x, by - 12, 2, 2, tone(c, 2)).rect(x + 3, by - 7, 2, 2, tone(c, 2)); break; }
    case 'kitchen': p.box(2, by - 22, W - 5, 22, 'b87a48').rect(2, by - 25, W - 4, 4, 'e8dcc8'); for (let x = 5; x < W - 12; x += 16) p.box(x, by - 18, 13, 15, 'c98a54').set(x + 10, by - 11, 'fc4'); p.box(6, by - 36, 14, 12, '778').rect(9, by - 40, 8, 5, 'b64').ell(13, by - 41, 3, 2, 'fff').ell(34, by - 28, 6, 4, 'd8e8ee').rect(33, by - 37, 2, 7, 'aab').ell(56, by - 29, 4, 4, 'f93').ell(62, by - 28, 3, 3, '6b4'); break;
    case 'calendar': p.box(5, by - 30, 14, 16, 'fed').rect(5, by - 30, 14, 4, 'd44'); for (let i = 0; i < 9; i++) p.rect(7 + i % 3 * 4, by - 24 + (i / 3 | 0) * 3, 2, 2, i === 4 ? 'd44' : '997'); break;
    case 'altar': p.box(4, by - 10, W - 9, 10, '9aa4c8').box(10, by - 20, W - 21, 11, 'a8b4d8').box(18, by - 32, W - 37, 13, 'b8c4e8').ell(cx, by - 42, 9, 9, 'aef').ell(cx - 3, by - 45, 2.4, 2.4, 'fff', 1); break;
    case 'boat': p.poly([[2, by - 16], [W - 4, by - 18], [W - 14, by - 2], [12, by - 2]], 'b06a3a', (x, y) => tone('b06a3a', y % 5 === 0 ? -1.4 : y < by - 12 ? .7 : 0)).rect(2, by - 18, W - 6, 3, 'fc4').rect(cx - 1, by - 60, 3, 44, '853').poly([[cx + 3, by - 58], [cx + 3, by - 22], [cx + 28, by - 24]], 'fff', (x, y) => tone(y % 12 < 6 ? 'fff' : 'f07a5a', 0)).poly([[cx - 2, by - 52], [cx - 2, by - 24], [cx - 20, by - 25]], 'ffe'); break;
  }
  return p.out().canvas();
}
const BUILDS = { coop: { n: 'Coop', w: 6, d: 3, cost: 4000, wood: 200, stone: 80, cap: 4, up: 3, d_: 'Home for chickens, ducks, quail and other small animals.' }, barn: { n: 'Barn', w: 8, d: 3, cost: 7000, wood: 300, stone: 120, cap: 4, up: 3, d_: 'Home for cows, goats, sheep and buffalo.' }, silo: { n: 'Rice Store', w: 4, d: 2, cost: 9000, wood: 100, stone: 200, cap: 0, up: 1, d_: 'Feeds every animal by itself each morning.' }, shed: { n: 'Processing Shed', w: 5, d: 3, cost: 25000, wood: 300, stone: 300, cap: 0, up: 1, d_: 'Every machine on the farm finishes 15% faster.' }, pond: { n: 'Fish Pond', w: 5, d: 4, cost: 5000, wood: 40, stone: 200, cap: 0, up: 3, d_: 'Home for one kind of fish. They have young, and in the morning they leave roe. You can fill your watering can here.' }, statuegold: { n: 'Golden Naga Statue', w: 3, d: 2, cost: 1000000, wood: 0, stone: 500, cap: 0, up: 1, d_: 'Gives one Sea Pearl Shard every Sunday. Pure vanity otherwise.' } };
let buildSprite = (k, lv) => k === 'pond' ? pondSprite(lv) : spr('fb' + k + lv, () => { if (k === 'silo') { const p = new Px(64, 124), cx = 28, by = 122, st = 'd8a45c', bd = '8a5430'; // a round rice store: woven bamboo between hoops, a deep thatched cone, up on stone feet away from the rats
    for (const x of [9, 20, 34, 45]) { p.rect(x - 1, by - 12, 6, 12, OUTC).rect(x, by - 12, 4, 11, tone(bd, x < 28 ? .4 : -.6)).ell(x + 1.5, by - 2, 5, 3, OUTC, 1).ell(x + 1.5, by - 2.4, 4, 2, 'a89a88', 1).ell(x + 1.5, by - 11, 6, 2, 'c8bca8', 1); }
    for (let y = 0; y < 62; y++) { const w = 21 + Math.sin(y / 61 * Math.PI) * 2.4; for (let x = -Math.round(w); x <= Math.round(w); x++) { const u = x / w, a = Math.asin(clamp(u, -1, 1)) * 14 + 60 | 0, hoop = y % 17 < 3, q = Math.floor(a / 4) + Math.floor(y / 3), t = (u < -.6 ? .5 : u < -.1 ? .9 : u < .45 ? 0 : u < .8 ? -1.1 : -2) + (hoop ? (y % 17 === 2 ? -1.8 : .2) : q % 2 ? (y % 3 === 2 ? -1.1 : .35) : (a % 4 === 0 ? -1.2 : -.3)) + (y < 9 ? -2.2 + y * .16 : 0) + (y > 58 ? -1 : 0); p.set(cx + x, by - 74 + y + Math.round((1 - u * u) * 3), tone(hoop ? bd : st, t)); } }
    for (let y = 0; y < 56; y++) { const f = y / 55, w = 1.5 + Math.pow(f, 1.12) * 27; for (let x = -Math.round(w); x <= Math.round(w); x++) { const u = x / w, Y = by - 122 + 7 + y + Math.round((1 - u * u) * 5 * f), row = (y + (hash2(x + 40 >> 1, 4, 3) * 4 | 0)) % 11; if (y > 51 && hash2(x, 7, 2) > .62) continue; p.set(cx + x, Y, tone('d8b050', (u < -.5 ? .6 : u < .1 ? .3 : u < .6 ? -.6 : -1.5) + (hash2(Math.round(u * 24) + 30, y >> 3, 9) - .5) * 1.7 + (row > 9 ? -1.8 : row === 0 ? .6 : 0) - (y > 50 ? .8 : 0))); } }
    p.rect(cx - 3, by - 119, 7, 5, OUTC).rect(cx - 2, by - 118, 5, 3, 'a8622c').ell(cx, by - 119, 2, 2, 'e8b83a');
    p.rect(cx - 8, by - 52, 17, 24, OUTC).rect(cx - 7, by - 51, 15, 22, 'f0dcb0').rect(cx - 5, by - 49, 11, 20, '9a5a30'); for (const y of [44, 36]) p.rect(cx - 5, by - y, 11, 2, '6a3a20'); p.rect(cx + 3, by - 41, 2, 2, 'ffd23a');
    for (const x of [cx - 6, cx + 5]) p.line(x + (x < cx ? 1 : -1), by - 28, x + 7, by, OUTC, 4).line(x + (x < cx ? 1 : -1), by - 28, x + 7, by, 'b87838', 2); for (let i = 0; i < 5; i++) p.rect(cx - 5 + i * 1.6, by - 25 + i * 5.4, 13, 2, tone('c88a44', i % 2 ? 0 : .5));
    for (const [x, y, c] of [[51, 6, 'e8d4a4'], [57, 5, 'dcc494'], [54, 13, 'f0dcb0']]) { p.ell(x, by - y, 5, 5.5, c).rect(x - 1, by - y - 6, 3, 2, 'a8622c'); } for (let i = 0; i < 9; i++) p.set(44 + hash2(i, 3) * 16, by - hash2(i, 4) * 2, 'f0c040'); return p.out().canvas(); } if (k === 'statuegold') { const p = new Px(56, 84); p.box(8, 66, 40, 16, 'b8a888'); for (let i = 0; i < 40; i++) p.ell(28 + Math.sin(i * .3) * 9, 64 - i, 6 - i * .09, 4, i % 4 ? 'fc3' : 'fe9'); p.ell(34, 22, 8, 7, 'fc3').set(37, 20, 'd33').set(38, 20, 'd33').poly([[28, 18], [22, 6], [33, 15]], 'fe9'); return p.out().canvas(); }
  const o = { k: 'fb' + k + lv, x: 0, w: BUILDS[k].w, door: BUILDS[k].w >> 1, wall: { coop2: 'f4e0b0', coop3: 'fff0d4', barn2: 'b83c38', barn3: 'b0523e' }[k + lv] || { coop: 'e8b868', barn: 'c8544a', shed: '8a9ab0' }[k], roof: { coop2: 'c8503a', coop3: '2f8a8a', barn2: '6a7a98', barn3: '3f6a5a' }[k + lv] || { coop: 'a8744a', barn: 'f0e0c0', shed: '556a88' }[k], icon: { coop: 'egg', barn: 'cow_milk', shed: 'copper_bar' }[k] }; return houseSprite(o); });
