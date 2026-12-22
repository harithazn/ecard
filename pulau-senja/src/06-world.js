// ---------- ground types ----------
const G = { VOID: 0, GRASS: 1, SAND: 2, WATER: 3, DIRT: 4, STONE: 5, PLANK: 6, CLIFF: 7, JUNGLE: 8, MUD: 9, CAVE: 10, WALL: 11, LAVA: 12, FLOOR: 13, HWALL: 14, ASH: 15, MIST: 16, SOIL: 17 };
const SOLIDG = new Set([G.VOID, G.WATER, G.CLIFF, G.WALL, G.LAVA, G.HWALL]);
const HARD = new Set([G.PLANK, G.STONE, G.FLOOR, G.HWALL, G.SOIL, G.VOID]);
const TILLABLE = new Set([G.GRASS, G.DIRT, G.JUNGLE, G.SAND, G.MUD, G.ASH, G.MIST, G.SOIL]);
class GMap {
  constructor(id, w, h, base, seed) { this.id = id; this.w = w; this.h = h; this.g = new Uint8Array(w * h).fill(base); this.seed = seed || strSeed(id); this.blds = []; this.exits = []; this.lights = []; this.solidSet = new Set(); this.signs = []; }
  at(x, y) { return x < 0 || y < 0 || x >= this.w || y >= this.h ? G.VOID : this.g[y * this.w + x]; }
  set(x, y, t) { if (x >= 0 && y >= 0 && x < this.w && y < this.h) this.g[y * this.w + x] = t; }
  rect(x, y, w, h, t) { for (let j = y; j < y + h; j++) for (let i = x; i < x + w; i++) this.set(i, j, t); return this; }
  blob(cx, cy, rx, ry, t, only) { for (let y = Math.floor(cy - ry - 2); y <= cy + ry + 2; y++) for (let x = Math.floor(cx - rx - 2); x <= cx + rx + 2; x++) { const d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 + (vnoise(x * .35, y * .35, this.seed) - .5) * .7; if (d < 1 && (!only || only.includes(this.at(x, y)))) this.set(x, y, t); } return this; }
  path(pts, w, t, skip) { for (let i = 0; i + 1 < pts.length; i++) { const [ax, ay] = pts[i], [bx, by] = pts[i + 1], n = Math.ceil(Math.max(Math.abs(bx - ax), Math.abs(by - ay)) * 2) || 1; for (let k = 0; k <= n; k++) { const x = Math.round(lerp(ax, bx, k / n)), y = Math.round(lerp(ay, by, k / n)); for (let a = 0; a < w; a++) for (let b = 0; b < w; b++) { const X = x + a - (w >> 1), Y = y + b - (w >> 1); if (!skip || !skip.includes(this.at(X, Y))) this.set(X, Y, t); } } } return this; }
  // building: footprint x..x+w-1, bottom row y, d rows deep; door offset
  bld(o) { this.blds.push(o); for (let j = 0; j < o.d; j++) for (let i = 0; i < o.w; i++) this.solidSet.add(K(o.x + i, o.y - j)); if (o.door !== undefined) { const k = K(o.x + o.door, o.y); this.solidSet.add(k); this.rect(o.x + o.door - (o.big ? 1 : 0), o.y + 1, o.big ? 3 : 1, 1, this.id === 'beach' ? G.SAND : G.DIRT); } return this; }
  exit(x, y, w, h, to, tx, ty) { this.exits.push({ x, y, w, h, to, tx, ty }); return this; }
}
const MAPS = {};
const MAPDEFS = {
  farm() {
    const m = new GMap('farm', 72, 52, G.GRASS);
    m.rect(0, 0, 72, 3, G.CLIFF).rect(0, 0, 2, 52, G.CLIFF).rect(70, 0, 2, 52, G.CLIFF).rect(0, 49, 72, 3, G.CLIFF);
    for (let i = 0; i < 72; i++) { if (vnoise(i * .3, 1, 9) > .5) m.set(i, 3, G.CLIFF); }
    m.blob(54, 13, 8, 5, G.WATER).blob(14, 40, 6, 4, G.WATER);
    m.rect(34, 0, 3, 6, G.DIRT).rect(34, 46, 3, 6, G.DIRT).rect(66, 24, 6, 3, G.DIRT);
    m.path([[35, 5], [35, 25], [35, 47]], 2, G.DIRT).path([[13, 13], [20, 16], [35, 25], [68, 25]], 2, G.DIRT);
    m.bld({ k: 'home', x: 9, y: 11, w: 7, d: 4, door: 3, act: 'house' });
    m.bld({ k: 'glass', x: 24, y: 11, w: 7, d: 4, door: 3, act: 'greenhouse' });
    m.exit(34, 0, 3, 1, 'jungle', 35, 56).exit(34, 51, 3, 1, 'beach', 11, 3).exit(71, 24, 1, 3, 'village', 2, 25);
    m.lights = [[17, 12]]; m.farm = 1; m.fish = 'r'; return m;
  },
  village() {
    const m = new GMap('village', 74, 52, G.GRASS);
    m.rect(0, 0, 74, 2, G.CLIFF).rect(0, 50, 74, 2, G.CLIFF);
    m.path([[0, 25], [73, 25]], 3, G.DIRT).path([[37, 0], [37, 51]], 3, G.DIRT).path([[6, 17], [68, 17]], 2, G.DIRT).path([[6, 41], [68, 41]], 2, G.DIRT);
    m.path([[12, 17], [12, 41]], 2, G.DIRT).path([[62, 17], [62, 41]], 2, G.DIRT);
    m.rect(28, 20, 19, 11, G.STONE); m.blob(20, 32, 4, 3, G.WATER).blob(54, 32, 4, 2.6, G.WATER);
    const S = [['store', 4, 'Mak Siti\'s Kedai', '3a8', 'd64', 'kangkung'], ['clinic', 13, 'Clinic', 'eef', '5ab', 'jamu_tonic'], ['museum', 22, 'Museum', 'ecb', '954', 'bronze_drum'], ['cafe', 43, 'Warung Ravi', 'fc6', 'c43', 'nasi_lemak'], ['smith', 53, 'Mei Lin\'s Forge', '998', '556', 'hammer'], ['carpenter', 63, 'Jaya Carpentry', 'c95', '863', 'wood']];
    S.forEach(([k, x, n, wall, roof, ic]) => m.bld({ k, x, y: 15, w: 7, d: 3, door: 3, act: k, name: n, wall, roof, icon: ic }));
    [['dewi', 4, 'Dewi\'s Weaving House', '37a', 'fb5', 'royal_batik'], ['hall', 27, 'Village Hall', 'fed', 'b43', 'royal_seal'], ['home1', 14, '', 'da7', '864'], ['home2', 43, '', '8c9', '953'], ['home3', 53, '', 'f9a', '745'], ['home4', 63, '', 'adf', '864']].forEach(([k, x, n, wall, roof, ic]) => m.bld({ k, x, y: 39, w: 7, d: 3, door: 3, act: k, name: n, wall, roof, icon: ic }));
    m.bld({ k: 'statue', x: 36, y: 25, w: 3, d: 2, act: 'statue' });
    m.bld({ k: 'board', x: 31, y: 21, w: 2, d: 1, act: 'board', name: 'Notice board' }); m.bld({ k: 'trishaw', x: 42, y: 21, w: 3, d: 1, act: 'trishaw', name: 'Trishaw stop' });
    m.exit(0, 24, 1, 3, 'farm', 69, 25).exit(36, 0, 3, 1, 'mountain', 29, 42).exit(36, 51, 3, 1, 'beach', 41, 3).exit(73, 24, 1, 3, 'mangrove', 2, 23);
    m.lights = [[27, 19], [47, 19], [27, 31], [47, 31], [10, 24], [64, 24], [37, 8], [37, 44]]; m.fish = 'r'; return m;
  },
  beach() {
    const m = new GMap('beach', 84, 38, G.SAND);
    m.rect(0, 0, 84, 2, G.CLIFF); for (let x = 0; x < 84; x++) for (let y = 0; y < 38; y++) { const e = 20 + (vnoise(x * .12, 3, 5) - .5) * 7; if (y > e) m.set(x, y, G.WATER); else if (y < 5 + vnoise(x * .2, 8, 2) * 3 && y > 1) m.set(x, y, G.GRASS); }
    m.rect(0, 0, 2, 38, G.CLIFF).rect(82, 0, 2, 38, G.CLIFF);
    m.path([[11, 0], [11, 12], [41, 12], [41, 0]], 2, G.DIRT).path([[41, 12], [70, 12]], 2, G.DIRT);
    m.rect(40, 13, 3, 18, G.PLANK).rect(36, 28, 11, 3, G.PLANK);
    m.bld({ k: 'fishshop', x: 27, y: 10, w: 7, d: 3, door: 3, act: 'fishshop', name: 'Kapitan Bala\'s Boathouse', wall: '6bc', roof: '357', icon: 'red_snapper' });
    m.bld({ k: 'lighthouse', x: 68, y: 10, w: 5, d: 3, door: 2, act: 'lighthouse', name: 'Old Lighthouse' }); m.bld({ k: 'boat', x: 47, y: 30, w: 4, d: 2, act: 'boat', name: 'Kapitan Bala\'s boat' });
    m.exit(10, 0, 3, 1, 'farm', 35, 49).exit(40, 0, 3, 1, 'village', 37, 49); m.lights = [[39, 14], [43, 22], [36, 28], [26, 11], [34, 11]]; m.fish = 'o'; return m;
  },
  jungle() {
    const m = new GMap('jungle', 74, 60, G.JUNGLE); m.rect(0, 0, 74, 3, G.CLIFF).rect(0, 0, 2, 60, G.CLIFF).rect(0, 58, 74, 2, G.CLIFF).rect(72, 0, 2, 60, G.CLIFF);
    m.path([[24, 0], [22, 14], [28, 26], [20, 40], [24, 59]], 4, G.WATER, [G.CLIFF]); m.blob(26, 26, 5, 4, G.WATER);
    m.path([[35, 59], [35, 44], [38, 30], [73, 30]], 2, G.DIRT).path([[36, 42], [10, 42], [12, 18]], 2, G.DIRT).path([[40, 30], [50, 17]], 2, G.DIRT);
    m.rect(17, 41, 9, 2, G.PLANK).blob(52, 44, 7, 5, G.GRASS).blob(60, 12, 6, 4, G.GRASS).blob(12, 20, 6, 5, G.STONE);
    m.bld({ k: 'temple', x: 9, y: 14, w: 7, d: 4, door: 3, act: 'temple', name: 'Sunken Temple', big: 1 }); m.bld({ k: 'hut', x: 48, y: 14, w: 5, d: 3, door: 2, act: 'hut', name: 'Tok Rimba\'s Hut', wall: '864', roof: '7a4', icon: 'spirit_lotus' });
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
  ember() { const m = isle('ember', G.ASH, G.ASH); m.rect(16, 6, 26, 6, G.CLIFF); m.blob(14, 22, 3, 2, G.LAVA).blob(42, 20, 3, 2, G.LAVA); m.bld({ k: 'volcano', x: 27, y: 12, w: 5, d: 3, door: 2, act: 'volcano', name: 'Gunung Api', big: 1 }); m.bld({ k: 'eshop', x: 36, y: 29, w: 6, d: 3, door: 2, act: 'eshop', name: 'Ember Isle Trader', wall: '544', roof: 'c42', icon: 'emberfruit' }); m.fish = 'o'; return m; },
  mist() { const m = isle('mist', G.MIST, G.MIST); m.blob(20, 18, 4, 3, G.WATER); m.bld({ k: 'altar', x: 27, y: 16, w: 5, d: 2, act: 'altar', name: 'Altar of the First Tide' }); m.fish = 'd'; return m; },
  house() { const L = S ? S.houseLv : 0, w = 12 + L * 4, h = 10 + L * 2; const m = new GMap('house', w, h, G.VOID); m.rect(1, 1, w - 2, 3, G.HWALL).rect(1, 4, w - 2, h - 5, G.FLOOR); const d = w >> 1; m.set(d, h - 1, G.FLOOR); m.indoor = 1; m.door = [d, h - 2]; m.exit(d, h - 1, 1, 1, 'farm', 12, 12); m.bld({ k: 'bed', x: 2, y: 6, w: 2, d: 3, act: 'bed' }); m.bld({ k: 'kitchen', x: w - 6, y: 4, w: 4, d: 1, act: 'kitchen' }); m.bld({ k: 'calendar', x: 6, y: 3, w: 1, d: 1, act: 'calendar' }); return m; },
  greenhouse() { const m = new GMap('greenhouse', 20, 18, G.VOID); m.rect(1, 1, 18, 2, G.HWALL).rect(1, 3, 18, 14, G.FLOOR).rect(3, 4, 14, 11, G.SOIL); m.set(10, 17, G.FLOOR); m.rect(1, 3, 1, 3, G.WATER); m.indoor = 1; m.farm = 1; m.exit(10, 17, 1, 1, 'farm', 27, 12); m.fish = 'r'; return m; },
};
function isle(id, rim, inner) {
  const m = new GMap(id, 60, 48, G.WATER); m.blob(30, 23, 23, 17, rim).blob(30, 21, 17, 12, inner); m.rect(28, 36, 4, 9, G.PLANK).rect(25, 42, 10, 3, G.PLANK);
  m.path([[30, 36], [30, 18]], 2, id === 'coral' ? G.DIRT : id === 'ember' ? G.STONE : G.STONE); m.bld({ k: 'boat', x: 35, y: 44, w: 4, d: 2, act: 'boat', name: 'Boat home' }); m.lights = [[27, 40], [33, 40]]; return m;
}
let MAP = null;
function getMap(id) { if (!MAPS[id]) MAPS[id] = MAPDEFS[id](); return MAPS[id]; }
// ---------- dungeons ----------
const DUN = {
  caves: { floors: 100, lv: f => 1 + f * .5, themes: [[0, 'Mossy Halls', '6a6a58', '4a5248', 'cave'], [25, 'Crystal Galleries', '5d6480', '3f4468', 'cave'], [50, 'Bone Gardens', '85765f', '55483c', 'cave'], [75, 'Shadow Deep', '4a4260', '2a2440', 'cave']], rock: ['8a8878', '8088a0', 'a09080', '6a6288'], home: ['mountain', 18, 11], fish: 'c',
    mons: [[0, 'slime', '6d6', 'bfb', 'slime_jelly'], [0, 'bat', '547', '87a', 'bat_wing'], [5, 'mushroom', 'd43', 'fff', 'spore_dust'], [10, 'crab', 'a75', 'fa8', 'crab_claw_tip'], [15, 'frog', '7a4', 'dfb', 'frog_croak_sac'], [25, 'slime', '6bf', 'dff', 'slime_jelly'], [25, 'spider', '436', 'e3a', 'spider_silk'], [30, 'golem', '889', '6df', 'golem_core'], [38, 'bat', '247', '6bf', 'bat_wing'], [50, 'skeleton', 'edc', 'f44', 'bone_shard'], [55, 'snake', 'ba7', 'e64', 'snake_fang'], [60, 'mimic', 'a63', 'fc4', 'mimic_splinter'], [75, 'ghost', '96d', 'fbf', 'shadow_ink'], [78, 'imp', '537', 'f5a', 'imp_horn'], [85, 'spider', '213', 'a4f', 'shadow_ink']],
    boss: { 25: ['King Crab', 'crab', 'd42', 'fd5', 'king_crab_crown'], 50: ['Stone Guardian', 'golem', '788', '5be', 'stone_guardian_eye'], 75: ['Bone Naga', 'naga', 'dcb', 'f44', 'bone_naga_spine'], 100: ['Echo Queen', 'ghost', 'a7e', 'fdf', 'echo_queen_veil'] } },
  temple: { floors: 60, lv: f => 26 + f * .6, themes: [[0, 'Flooded Court', '5f8a80', '3a5a58', 'temple'], [20, 'Hall of Masks', '8a7a55', '5a4a38', 'temple'], [40, 'Drowned Throne', '4a7088', '2a4058', 'temple']], rock: ['7a9a90', 'a09070', '6a90a8'], home: ['jungle', 12, 16], fish: 't',
    mons: [[0, 'frog', '3a8', 'cfd', 'frog_croak_sac'], [0, 'jelly', 'e8d', 'fcf', 'jelly_tentacle'], [5, 'snake', '3a6', 'fd4', 'snake_fang'], [10, 'imp', '7a7', 'c33', 'toyol_sock', 'Toyol'], [20, 'mummy', 'dcb', '4f8', 'temple_bandage'], [25, 'golem', 'a95', '5fc', 'golem_core'], [30, 'mimic', '864', 'fd4', 'mimic_splinter'], [40, 'ghost', '8df', 'fff', 'ghost_wisp'], [45, 'mummy', '8ab', 'f84', 'cursed_coin']],
    boss: { 30: ['Priest King', 'mummy', 'da4', '4f8', 'priest_kings_staff'], 60: ['Lotus Leviathan Shade', 'naga', '39a', 'fbd', 'leviathan_scale'] } },
  volcano: { floors: 100, lv: f => 50 + f * .5, themes: [[0, 'Ash Tunnels', '6a5a55', '453a3a', 'volcano'], [35, 'Magma Veins', '6a4038', '40242a', 'volcano'], [70, 'Heart of Fire', '55283a', '2e1424', 'volcano']], rock: ['807068', '905048', '703848'], home: ['ember', 29, 14], fish: 'v',
    mons: [[0, 'lizard', 'a64', 'fc4', 'lizard_scale'], [0, 'slime', 'e42', 'fc3', 'magma_glob'], [8, 'bat', '422', 'f73', 'ash_feather'], [15, 'fire', 'f62', 'fe5', 'fire_essence'], [30, 'golem', '433', 'f62', 'golem_core'], [35, 'imp', 'c33', 'fd4', 'imp_horn'], [50, 'skeleton', '654', 'f84', 'bone_shard'], [60, 'snake', '311', 'f62', 'magma_glob'], [70, 'fire', '5bf', 'fff', 'fire_essence'], [80, 'lion', 'c42', 'fd4', 'ash_feather', 'Barong Cub']],
    boss: { 50: ['Molten Barong', 'lion', 'e63', 'fd4', 'molten_heart'], 100: ['Naga of Gunung Api', 'naga', 'fa2', 'e33', 'naga_gold_horn'] } },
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
  if (chance(.16 + luck() * .012)) { const p = open.pop(); m.objs[K(...p)] = { t: 'dchest', tier: clamp(Math.floor(lv / 20 + rnd(-.4, 1)), 0, 5) }; }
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
  const tiers = id === 'caves' ? [[1, 0], [20, 1], [45, 2], [75, 3]] : id === 'temple' ? [[1, 2], [1, 3], [30, 4]] : [[1, 3], [1, 4], [50, 5]], av = tiers.filter(t => f >= t[0]).map(t => t[1]);
  const o = { t: 'rock', c: rc, v: ri(0, 5), hp: Math.round(3 + lv * .34) };
  if (chance(.2)) { o.ore = ORES[chance(.6) ? av[av.length - 1] : pick(av)]; if (o.ore === 'copper_ore' && chance(.3) || o.ore === 'iron_ore' && chance(.15)) o.ore = 'tin_ore'; else if ((o.ore === 'iron_ore' && lv > 14 || o.ore === 'gold_ore') && chance(.3)) o.ore = 'silver_ore'; o.hp = Math.round(o.hp * 1.3); } else if (chance(.05)) o.ore = 'coal'; else if (chance(.05 + lv * .0006)) { const gs = Object.values(GEMS).filter(g => g.pw > 0 && g.pw <= lv + 3 && g.pw >= lv * .35 - 6); if (gs.length) { o.ore = pick(gs).id; o.gem = 1; } }
  return o;
}
function makeMonster(q, lv, x, y, boss) {
  const [, type, c1, c2, drop, nm] = q, base = 14 + lv * 4 + lv * lv * .06, mul = { slime: .8, bat: .55, golem: 1.7, ghost: .8, fire: .7, imp: .7, mimic: 1.4, lion: 1.5 }[type] || 1, df = DIFF[S.diff];
  const hp = Math.round(base * mul * df.hp * (boss ? 9 : rnd(.9, 1.1)));
  return { type, c1, c2, drop, name: nm || cap(type), x: x * T + 8, y: y * T + 12, hp, max: hp, dmg: Math.round((5 + lv * .72) * df.dmg * (boss ? 1.35 : 1)), spd: ({ slime: .42, bat: .85, golem: .3, ghost: .55, fire: .6, spider: .8, snake: .75, imp: .9, crab: .5, frog: .5, mushroom: .35, jelly: .4, lion: .7, naga: .55, mimic: 0 }[type] || .5), lv, boss, t: rnd(100), vx: 0, vy: 0, hurt: 0, cd: 60, state: 0, xp: Math.round((4 + lv * 1.1) * (boss ? 14 : 1)) };
}
// ---------- ground painter: noise-warped tile borders so coasts and paths look organic ----------
const GCOL = {
  Bloom: { grass: '7cc254', jungle: '4d9a4a' }, Sun: { grass: '96c24a', jungle: '5f9c40' }, Monsoon: { grass: '59ad5b', jungle: '3a8450' }, Harvest: { grass: 'b0b24a', jungle: '7d9440' },
};
const gcache = {};
function groundCanvas(m) {
  const sea = SEASONS[S ? S.season : 0], key = m.dun ? null : m.id + sea + (m.indoor ? S.houseLv : ''); if (key && gcache[key]) return gcache[key]; if (m.dun && m.canvas) return m.canvas;
  const W = m.w * T, H = m.h * T, c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d'), im = g.createImageData(W, H), d = im.data, sd = m.seed % 1000;
  // distance to land for water depth
  const dl = new Float32Array(m.w * m.h).fill(9); for (let y = 0; y < m.h; y++) for (let x = 0; x < m.w; x++) { const t = m.at(x, y); if (t !== G.WATER && t !== G.LAVA && t !== G.VOID && t !== G.PLANK) dl[y * m.w + x] = 0; }
  for (let k = 0; k < 2; k++) { for (let y = 0; y < m.h; y++) for (let x = 0; x < m.w; x++) { const i = y * m.w + x; if (x) dl[i] = Math.min(dl[i], dl[i - 1] + 1); if (y) dl[i] = Math.min(dl[i], dl[i - m.w] + 1); } for (let y = m.h - 1; y >= 0; y--) for (let x = m.w - 1; x >= 0; x--) { const i = y * m.w + x; if (x < m.w - 1) dl[i] = Math.min(dl[i], dl[i + 1] + 1); if (y < m.h - 1) dl[i] = Math.min(dl[i], dl[i + m.w] + 1); } }
  const dep = (px, py) => { const x = clamp(px / T - .5, 0, m.w - 1.01), y = clamp(py / T - .5, 0, m.h - 1.01), x0 = x | 0, y0 = y | 0, u = x - x0, v = y - y0, i = y0 * m.w + x0; return lerp(lerp(dl[i], dl[i + 1], u), lerp(dl[i + m.w], dl[i + m.w + 1], u), v); };
  const th = m.theme, col = { grass: GCOL[sea].grass, jungle: GCOL[sea].jungle, cave: th ? th[2] : '777', wall: th ? th[3] : '444' };
  const cliffC = m.id === 'ember' ? '7a5a58' : m.id === 'mist' ? '8a94b0' : 'a08868', topC = m.id === 'ember' ? '5a4448' : m.id === 'mist' ? 'a8bcc8' : col.jungle;
  const types = new Uint8Array(W * H);
  const wx = new Float32Array((W >> 1) + 2), nA = [];
  for (let py = 0; py < H; py++) for (let px = 0; px < W; px++) {
    const ex = m.at(px >> 4, py >> 4); let t = ex;
    if (!HARD.has(ex)) { const ox = (vnoise(px / 9, py / 9, sd) - .5) * 13, oy = (vnoise(px / 9, py / 9, sd + 7) - .5) * 13; const s = m.at(px + ox >> 4, py + oy >> 4); if (!HARD.has(s)) t = s; }
    types[py * W + px] = t;
  }
  const face = (x, y, t) => { for (let k = 1; k <= 22; k++) { if (y + k >= H) return 99; const q = types[(y + k) * W + x]; if (q !== t) return k; } return 99; };
  for (let py = 0; py < H; py++) for (let px = 0; px < W; px++) {
    const i = py * W + px, t = types[i], r = hash2(px, py, sd), n = vnoise(px / 22, py / 22, sd + 3), n2 = vnoise(px / 5, py / 5, sd + 5); let c = 0, up = py ? types[i - W] : t, lf = px ? types[i - 1] : t, rt = px < W - 1 ? types[i + 1] : t, dn = py < H - 1 ? types[i + W] : t;
    switch (t) {
      case G.GRASS: case G.JUNGLE: { const b = t === G.GRASS ? col.grass : col.jungle; c = tone(b, n > .62 ? .5 : n < .36 ? -.5 : 0); const tx = px % 8, ty = py % 6, h = hash2(px >> 3, py / 6 | 0, sd + 1); if (h > .72 && ((tx === 2 && ty > 1 && ty < 5) || (tx === 4 && ty > 2 && ty < 5) || (tx === 3 && ty === 4))) c = tone(b, h > .86 ? 1.1 : -1.1); else if (r > .985) c = tone(b, 1); const fl = hash2(px >> 4, py >> 4, sd + 9); if (fl > .965 && t === G.GRASS) { const qx = px % 16 - 7, qy = py % 16 - 7; if (Math.abs(qx) + Math.abs(qy) === 1) c = [0xffffff, 0xff9ab8, 0xffd75a][Math.floor(fl * 1e4) % 3]; if (!qx && !qy) c = 0xffc832; } if (dn !== t && dn !== G.GRASS && dn !== G.JUNGLE) c = tone(b, -1.6); break; }
      case G.SAND: c = tone('f2dca0', n > .6 ? .5 : n < .35 ? -.35 : 0); if (r > .985) c = tone('f2dca0', -1); if (r < .004) c = 0xffffff; if (n2 > .72 && py % 5 === 0) c = tone('f2dca0', -.5); if (up === G.WATER || dn === G.WATER || lf === G.WATER || rt === G.WATER) c = tone('f2dca0', -1); break;
      case G.DIRT: c = tone('c99a62', n2 > .66 ? .5 : n2 < .3 ? -.5 : 0); if (r > .98) c = tone('c99a62', -1.4); if (up !== t && up !== G.PLANK && up !== G.STONE) c = tone('c99a62', -1.3); break;
      case G.MUD: c = tone('8a7a58', n > .6 ? .4 : n < .38 ? -.7 : 0); if (n2 > .74) c = tone('7a9a58', .2); if (r > .985) c = tone('8a7a58', -1.4); break;
      case G.ASH: c = tone('7d706c', n > .6 ? .4 : n < .36 ? -.7 : 0); if (r > .99) c = 0xe86a3a; else if (r < .02) c = tone('7d706c', -1.4); break;
      case G.MIST: c = tone('93b8b0', n > .58 ? .7 : n < .36 ? -.5 : 0); if (r > .985) c = 0xe8fbff; break;
      case G.STONE: { const bx = (px + ((py >> 3) % 2) * 8) % 16, by = py % 8, h = hash2((px + ((py >> 3) % 2) * 8) >> 4, py >> 3, 5), b = m.id === 'jungle' ? '9aa088' : m.id === 'ember' ? '8a7a78' : m.id === 'mist' ? 'a8b0d0' : 'd8bf98'; c = tone(b, bx === 0 || by === 0 ? -1.3 : by === 1 ? .8 : h > .7 ? -.4 : h < .2 ? .4 : 0); break; }
      case G.PLANK: { const by = py % 8; c = tone('b98a58', by === 7 ? -2 : by === 0 ? .8 : hash2(px >> 3, py >> 3) > .7 ? -.4 : 0); if ((px + (py >> 3) * 11) % 32 === 0) c = tone('b98a58', -1.6); if (by === 3 && px % 16 === 2) c = tone('b98a58', -2.4); break; }
      case G.SOIL: c = tone('9a6a40', n2 > .6 ? .4 : n2 < .35 ? -.6 : 0); break;
      case G.CLIFF: { const f = face(px, py, t); if (f < 99 && f <= 21) { const st = vnoise(px / 3, py / 14, 4); c = tone(cliffC, f > 19 ? 1.6 : f < 3 ? -2.4 : st > .62 ? .7 : st < .35 ? -1.1 : 0); if ((py + Math.floor(vnoise(px / 10, 3, 2) * 9)) % 9 === 0) c = tone(cliffC, -1.6); } else { c = tone(topC, n > .6 ? 0 : -.8); if (hash2(px >> 2, py >> 2, 3) > .8) c = tone(topC, .5); } break; }
      case G.CAVE: { c = tone(col.cave, n > .62 ? .5 : n < .36 ? -.6 : 0); if (r > .985) c = tone(col.cave, -1.4); if (n2 > .78) c = tone(col.cave, .8); if (th[4] === 'temple' && (px % 16 === 0 || py % 16 === 0) && hash2(px >> 4, py >> 4, 2) > .25) c = tone(col.cave, -1.1); if (th[4] === 'volcano' && n2 < .1) c = 0xc0482a; if (up === G.WALL) c = tone(col.cave, -2); break; }
      case G.WALL: { const f = face(px, py, t); if (f <= 21) { const st = vnoise(px / 4, py / 12, 4); c = tone(mix(col.wall, col.cave, .35), f > 19 ? 1.8 : f < 3 ? -2 : st > .6 ? .6 : st < .35 ? -1 : 0); if (th[4] === 'temple' && ((py % 8 === 0) || (px + (py >> 3) % 2 * 6) % 12 === 0)) c = tone(col.wall, -1.4); if (th[1] === 'Crystal Galleries' && hash2(px >> 2, py >> 2, 6) > .95) c = 0x9adfff; } else c = tone(col.wall, -2.6 + (n2 > .7 ? .4 : 0)); break; }
      case G.LAVA: { const q = dep(px, py) + (n2 - .5) * .8; c = q < .5 ? 0x8a2a20 : q < .8 ? 0xe8542a : n2 > .6 ? 0xffc23a : 0xf5822e; break; }
      case G.WATER: { const q = dep(px, py) + (n - .5) * .7, base = m.dun ? (m.dun === 'temple' ? '2f8f9a' : '37608a') : m.id === 'mangrove' ? '4a8a78' : m.id === 'mist' ? '6a90c0' : m.id === 'jungle' || m.id === 'mountain' || m.id === 'village' || m.id === 'farm' ? '3f9fc4' : '2fa8c8'; c = q < .55 ? 0xe8fbf4 : q < .85 ? mix(base, 0xb8f0dc, .6) : q < 1.6 ? mix(base, 0x8ae6d6, .35) : q < 3 ? hx(base) : q < 5.5 ? mix(base, 0x1c5aa0, .3) : mix(base, 0x1c4a94, .5); break; }
      case G.FLOOR: { const by = py % 8, b = m.id === 'greenhouse' ? 'c0b090' : 'c8935a'; c = tone(b, by === 7 ? -1.1 : hash2(px >> 5, py >> 3, 4) > .6 ? .35 : 0); if ((px + (py >> 3) * 19) % 48 === 0) c = tone(b, -1.1); break; }
      case G.HWALL: { const gh = m.id === 'greenhouse'; if (gh) c = px % 16 < 2 || py % 16 < 2 ? 0xe8f0e8 : (px + py) % 23 < 3 ? 0xd8f8f0 : 0x9ad8c8; else { const yy = py - T; c = yy < 4 ? 0x6b4428 : yy > 40 ? tone('8a5a34', yy === 41 ? 1 : 0) : tone('eecf98', px % 8 === 0 ? -.8 : 0); if (yy > 12 && yy < 18 && !(px % 8 === 0)) c = ((px + yy) % 8 === 0 || (px - yy + 64) % 8 === 0) ? 0xc8543c : 0xf6dfae; } break; }
      default: c = m.indoor || m.dun ? 0x1a1020 : 0x2a5a88;
    }
    const o = i * 4; d[o] = c >> 16; d[o + 1] = c >> 8 & 255; d[o + 2] = c & 255; d[o + 3] = 255;
  }
  g.putImageData(im, 0, 0); if (key) gcache[key] = c; else m.canvas = c; return c;
}
// ---------- buildings ----------
function houseSprite(o) {
  return spr('bld' + o.k + o.x + (o.k === 'glass' ? S.flags.greenhouse : '') + (o.k === 'lighthouse' ? restoreCount() : '') + (o.k === 'home' ? S.houseLv : ''), () => {
    const W = o.w * 16 + 8, H = 104, p = new Px(W, H), x0 = 4, x1 = W - 5, by = H - 2, cx = W >> 1;
    const plank = (x, y, w, h, c) => { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) p.set(x + i, y + j, tone(c, (i % 6 === 5) ? -1 : j < 2 ? -1.2 : hash2(x + i / 6 | 0, 1) > .6 ? .3 : 0)); };
    const windowAt = (x, y) => { p.rect(x - 1, y - 1, 12, 14, '643').rect(x, y, 10, 12, '7ec8e0').rect(x, y, 10, 3, 'cdf').rect(x + 5, y, 1, 12, '643').rect(x, y + 6, 10, 1, '643'); p.rect(x - 4, y, 3, 12, 'c86a3a').rect(x + 11, y, 3, 12, 'c86a3a'); };
    const roof = (y0, y1, c, over = 0) => { for (let y = y0; y <= y1; y++) { const t = (y - y0) / (y1 - y0), a = lerp(x0 + 18, x0 - over, Math.pow(t, .8)), b = lerp(x1 - 18, x1 + over, Math.pow(t, .8)); for (let x = Math.round(a); x <= b; x++) { const row = (y - y0) % 5, k = (x + ((y - y0) / 5 | 0) * 4) % 8; p.set(x, y, tone(c, row === 4 ? -1.6 : k === 0 ? -1 : t < .2 ? 1 : x < a + 5 ? .6 : x > b - 6 ? -.8 : 0)); } } p.rect(x0 + 16, y0 - 2, x1 - x0 - 31, 3, tone(c, 1.6)); p.line(x0 + 17, y0 - 1, x0 + 10, y0 - 8, tone(c, 1), 2).line(x1 - 17, y0 - 1, x1 - 10, y0 - 8, tone(c, 1), 2); };
    if (['statue', 'board', 'trishaw', 'bed', 'kitchen', 'calendar', 'altar', 'boat'].includes(o.k)) return propSprite(o);
    if (o.k === 'cave' || o.k === 'volcano') { const c = o.k === 'cave' ? 'a08868' : '6a4a4c'; p.ell(cx, by - 14, W / 2 - 4, 40, c); for (let i = 0; i < 60; i++) { const x = hash2(i, 1) * W | 0, y = by - hash2(i, 2) * 52 | 0; if (p.get(x, y) !== -1) p.rect(x, y, 4, 1, tone(c, -1.4)); } p.ell(cx, by - 4, 16, 24, '1a1020', 1).rect(cx - 16, by - 4, 33, 6, '1a1020'); p.rect(cx - 19, by - 28, 4, 30, '853').rect(cx + 16, by - 28, 4, 30, '853').rect(cx - 21, by - 31, 43, 5, 'a63'); if (o.k === 'volcano') { p.ell(cx, by - 2, 10, 5, 'e52', 1).ell(cx, by - 1, 6, 3, 'fc4', 1); } p.map((v, x, y) => y > by ? -1 : v); return p.out().canvas(); }
    if (o.k === 'temple') { const c = '8a9a80'; for (let i = 0; i < 5; i++) p.box(x0 + i * 9, by - 18 - i * 14, x1 - x0 - i * 18, 18, c); p.rect(cx - 9, by - 28, 19, 30, '10202a').rect(cx - 12, by - 32, 25, 5, 'da4').box(cx - 13, by - 28, 4, 30, 'a8b898').box(cx + 10, by - 28, 4, 30, 'a8b898'); p.ell(cx, by - 62, 7, 7, 'da4').set(cx - 3, by - 63, '211').set(cx + 3, by - 63, '211').rect(cx - 3, by - 59, 7, 1, '211'); for (let i = 0; i < 26; i++) { const x = hash2(i, 5) * W | 0, y = by - 8 - hash2(i, 6) * 60 | 0; if (p.get(x, y) !== -1 && p.get(x, y) !== 0x10202a) p.line(x, y, x, y + 3 + hash2(i, 7) * 6, '5a4'); } return p.out().canvas(); }
    if (o.k === 'lighthouse') { const n = restoreCount(), lit = n >= 8; for (let y = 0; y < 84; y++) { const w = lerp(11, 19, y / 84); for (let x = -w; x <= w; x++) p.set(cx + x, by - 84 + y, tone((y / 12 | 0) % 2 ? (n > 3 ? 'e2574c' : 'a8746a') : (n > 1 ? 'fff' : 'c8bfae'), x < -w * .4 ? .8 : x > w * .5 ? -1.2 : 0)); } p.rect(cx - 15, by - 86, 31, 3, '643').rect(cx - 9, by - 98, 19, 12, lit ? 'ffe680' : n > 5 ? 'bde' : '7a8a90').poly([[cx - 12, by - 98], [cx, by - 104], [cx + 13, by - 98]], 'b43'); p.rect(cx - 5, by - 16, 11, 18, '643').rect(cx - 4, by - 15, 9, 17, '953').set(cx + 3, by - 7, 'fc4'); if (n < 4) for (let i = 0; i < 7; i++) p.line(cx - 10 + i * 3, by - 70 + i * 8, cx - 6 + i * 3, by - 64 + i * 8, '875'); return p.out().canvas(); }
    if (o.k === 'glass') { const ok = S.flags.greenhouse, c = ok ? '9ae0d0' : '7a8a80'; p.rect(x0, by - 34, x1 - x0, 34, c); for (let y = 0; y < 26; y++) { const a = lerp(x0 + 22, x0 - 1, y / 26), b = lerp(x1 - 22, x1 + 1, y / 26); for (let x = Math.round(a); x <= b; x++) p.set(x, by - 60 + y, tone(c, x < cx ? .8 : 0)); } for (let x = x0; x <= x1; x += 13) p.rect(x, by - 36, 2, 36, ok ? 'fff' : '8a7a68'); p.rect(x0, by - 36, x1 - x0, 2, ok ? 'fff' : '8a7a68').rect(x0, by - 6, x1 - x0, 7, 'b98a68').line(cx - 24, by - 60, x0, by - 36, ok ? 'fff' : '8a7a68').line(cx + 24, by - 60, x1, by - 36, ok ? 'fff' : '8a7a68'); if (!ok) for (let i = 0; i < 8; i++) p.poly([[8 + i * 13, by - 30 + hash2(i, 1) * 14], [14 + i * 13, by - 26 + hash2(i, 2) * 12], [9 + i * 13, by - 16 + hash2(i, 3) * 8]], '2a3a38'); else for (let i = 0; i < 9; i++) p.ell(12 + i * 12, by - 11, 5, 5, ['5b4', '4a4', '6c5'][i % 3]).set(12 + i * 12, by - 13, 'f58'); p.rect(cx - 7, by - 22, 15, 23, '643').rect(cx - 5, by - 20, 11, 21, ok ? 'cff' : '555'); return p.out().canvas(); }
    const wall = o.k === 'home' ? ['d8a868', 'e0b070', 'f0d8a0', 'fbe8c0', 'fff2d8'][S.houseLv] : o.wall, rf = o.k === 'home' ? ['a8874a', 'a8744a', 'c4543c', 'b0403c', '3a7a8a'][S.houseLv] : o.roof;
    for (let x = x0 + 5; x < x1 - 3; x += 20) p.rect(x, by - 9, 4, 10, '754'); p.rect(x0 + 2, by - 8, x1 - x0 - 3, 5, '3a2a28');
    p.box(x0, by - 12, x1 - x0 + 1, 4, '964'); plank(x0 + 3, by - 45, x1 - x0 - 5, 33, wall); roof(by - 82, by - 42, rf, 3); p.rect(x0 - 1, by - 42, x1 - x0 + 3, 2, tone(rf, -2.4));
    for (let x = x0; x < x1; x += 6) p.poly([[x, by - 40], [x + 6, by - 40], [x + 3, by - 36]], tone(wall, 1.4));
    const dx = x0 + (o.door !== undefined ? o.door : 3) * 16 + 8; p.rect(dx - 7, by - 35, 15, 24, '643').rect(dx - 5, by - 33, 11, 22, 'a56a3a').rect(dx, by - 33, 1, 22, '743').set(dx + 3, by - 22, 'fc4'); for (let i = 0; i < 4; i++) p.box(dx - 7, by - 11 + i * 3, 15, 3, 'b98a58');
    windowAt(x0 + 13, by - 33); windowAt(x1 - 23, by - 33); [x0 + 10, x1 - 26].forEach((x, i) => { p.rect(x, by - 19, 17, 3, '964'); for (let k = 0; k < 6; k++) p.ell(x + 1 + k * 3, by - 21, 1.4, 1.4, k % 2 ? ['f58', 'fc4'][i] : '5b4'); });
    if (o.icon && ITEMS[o.icon]) { p.box(dx - 11, by - 62, 23, 21, 'f0d8a0'); p.rect(dx - 12, by - 63, 25, 1, '643').rect(dx - 12, by - 41, 25, 1, '643').rect(dx - 12, by - 63, 1, 23, '643').rect(dx + 12, by - 63, 1, 23, '643'); const it = ITEMS[o.icon], q = new Px(16, 16); (ICON[it.art[0]] || ICON.rock)(q, it.art[1], it.art[2], it.art); q.out(); p.blit(q, dx - 7, by - 60); }
    if (o.icon === 'hammer') { p.box(dx - 11, by - 62, 23, 21, 'f0d8a0'); const q = new Px(16, 16); ICON.weapon_hammer(q, '889', '853'); q.out(); p.blit(q, dx - 7, by - 60); }
    return p.out().canvas();
  });
}
function propSprite(o) {
  const W = o.w * 16 + 8, p = new Px(W, 72), cx = W >> 1, by = 70;
  switch (o.k) {
    case 'statue': p.ell(cx, by - 8, 24, 9, 'b8a888').ell(cx, by - 10, 20, 6, '5bc8d8', 1).box(cx - 8, by - 26, 17, 16, 'b0a090'); for (let i = 0; i < 30; i++) p.ell(cx + Math.sin(i * .28) * 7, by - 28 - i, 4 - i * .07, 3, i % 4 ? '6a9a8a' : 'da4'); p.ell(cx + 6, by - 60, 6, 5, '6a9a8a').set(cx + 8, by - 62, 'fd4').poly([[cx + 2, by - 63], [cx - 2, by - 70], [cx + 6, by - 65]], 'da4'); break;
    case 'board': p.rect(6, by - 20, 3, 20, '853').rect(W - 10, by - 20, 3, 20, '853').box(3, by - 34, W - 7, 20, 'a87a48').rect(8, by - 31, 9, 8, 'fed').rect(20, by - 30, 9, 11, 'ffe').rect(9, by - 29, 6, 1, 'c54').rect(21, by - 28, 6, 1, '48a').rect(21, by - 26, 5, 1, '888'); break;
    case 'trishaw': for (const x of [12, 40]) { for (let i = 0; i < 26; i++) p.set(x + Math.cos(i / 26 * TAU) * 8, by - 9 + Math.sin(i / 26 * TAU) * 8, '333').set(x + Math.cos(i / 26 * TAU) * 7, by - 9 + Math.sin(i / 26 * TAU) * 7, '555'); p.line(x - 6, by - 9, x + 6, by - 9, '999').line(x, by - 15, x, by - 3, '999'); } p.box(20, by - 24, 24, 14, 'd44').poly([[18, by - 26], [22, by - 40], [46, by - 40], [48, by - 26]], '3a8').rect(18, by - 27, 30, 3, 'fc4').line(12, by - 9, 14, by - 26, '888', 2).rect(8, by - 27, 9, 2, '444').rect(9, by - 20, 8, 3, '532'); break;
    case 'bed': { const lv = S.houseLv, c = ['5b8', '48b', 'c55', '95c', 'fb4'][lv]; p.box(2, by - 44, W - 5, 14, 'a56a3a').rect(4, by - 32, W - 9, 12, 'fff').box(7, by - 30, 11, 7, 'e8f0ff').box(21, by - 30, 11, 7, 'e8f0ff').box(2, by - 22, W - 5, 22, c).rect(4, by - 20, W - 9, 3, tone(c, 2)); for (let x = 6; x < W - 8; x += 6) p.rect(x, by - 12, 2, 2, tone(c, 2)).rect(x + 3, by - 7, 2, 2, tone(c, 2)); break; }
    case 'kitchen': p.box(2, by - 22, W - 5, 22, 'b87a48').rect(2, by - 25, W - 4, 4, 'e8dcc8'); for (let x = 5; x < W - 12; x += 16) p.box(x, by - 18, 13, 15, 'c98a54').set(x + 10, by - 11, 'fc4'); p.box(6, by - 36, 14, 12, '778').rect(9, by - 40, 8, 5, 'b64').ell(13, by - 41, 3, 2, 'fff').ell(34, by - 28, 6, 4, 'd8e8ee').rect(33, by - 37, 2, 7, 'aab').ell(56, by - 29, 4, 4, 'f93').ell(62, by - 28, 3, 3, '6b4'); break;
    case 'calendar': p.box(5, by - 30, 14, 16, 'fed').rect(5, by - 30, 14, 4, 'd44'); for (let i = 0; i < 9; i++) p.rect(7 + i % 3 * 4, by - 24 + (i / 3 | 0) * 3, 2, 2, i === 4 ? 'd44' : '997'); break;
    case 'altar': p.box(4, by - 10, W - 9, 10, '9aa4c8').box(10, by - 20, W - 21, 11, 'a8b4d8').box(18, by - 32, W - 37, 13, 'b8c4e8').ell(cx, by - 42, 9, 9, 'aef').ell(cx - 3, by - 45, 2.4, 2.4, 'fff', 1); break;
    case 'boat': p.poly([[2, by - 16], [W - 4, by - 18], [W - 14, by - 2], [12, by - 2]], 'b06a3a', (x, y) => tone('b06a3a', y % 5 === 0 ? -1.4 : y < by - 12 ? .7 : 0)).rect(2, by - 18, W - 6, 3, 'fc4').rect(cx - 1, by - 60, 3, 44, '853').poly([[cx + 3, by - 58], [cx + 3, by - 22], [cx + 28, by - 24]], 'fff', (x, y) => tone(y % 12 < 6 ? 'fff' : 'f07a5a', 0)).poly([[cx - 2, by - 52], [cx - 2, by - 24], [cx - 20, by - 25]], 'ffe'); break;
  }
  return p.out().canvas();
}
const BUILDS = { coop: { n: 'Coop', w: 5, d: 3, cost: 4000, wood: 200, stone: 80, cap: 4, up: 3, d_: 'Home for chickens, ducks, quail and other small animals.' }, barn: { n: 'Barn', w: 6, d: 3, cost: 7000, wood: 300, stone: 120, cap: 4, up: 3, d_: 'Home for cows, goats, sheep and buffalo.' }, silo: { n: 'Rice Store', w: 3, d: 2, cost: 9000, wood: 100, stone: 200, cap: 0, up: 1, d_: 'Feeds every animal by itself each morning.' }, shed: { n: 'Processing Shed', w: 5, d: 3, cost: 25000, wood: 300, stone: 300, cap: 0, up: 1, d_: 'Every machine on the farm finishes 15% faster.' }, statuegold: { n: 'Golden Naga Statue', w: 3, d: 2, cost: 1000000, wood: 0, stone: 500, cap: 0, up: 1, d_: 'Gives one Sea Pearl Shard every Sunday. Pure vanity otherwise.' } };
const buildSprite = (k, lv) => spr('fb' + k + lv, () => { if (k === 'silo') { const p = new Px(56, 84); p.box(12, 34, 32, 40, 'c98a54'); for (let y = 38; y < 74; y += 7) p.rect(12, y, 32, 1, '864'); p.poly([[6, 36], [28, 8], [50, 36]], 'd8b050', (x, y) => tone('d8b050', y % 5 === 0 ? -1.4 : 0)).rect(14, 74, 4, 8, '754').rect(38, 74, 4, 8, '754').rect(22, 52, 12, 20, '643'); return p.out().canvas(); } if (k === 'statuegold') { const p = new Px(56, 84); p.box(8, 66, 40, 16, 'b8a888'); for (let i = 0; i < 40; i++) p.ell(28 + Math.sin(i * .3) * 9, 64 - i, 6 - i * .09, 4, i % 4 ? 'fc3' : 'fe9'); p.ell(34, 22, 8, 7, 'fc3').set(37, 20, 'd33').set(38, 20, 'd33').poly([[28, 18], [22, 6], [33, 15]], 'fe9'); return p.out().canvas(); }
  const o = { k: 'fb' + k + lv, x: 0, w: BUILDS[k].w, door: BUILDS[k].w >> 1, wall: { coop: 'e8b868', barn: 'c8544a', shed: '8a9ab0' }[k], roof: { coop: 'a8744a', barn: 'f0e0c0', shed: '556a88' }[k], icon: { coop: 'egg', barn: 'cow_milk', shed: 'copper_bar' }[k] }; return houseSprite(o); });
