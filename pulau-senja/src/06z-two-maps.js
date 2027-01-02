// ---------- Banana Creek 2: the map of the world. Nine places, and every one has something that is only there ----------
// farm: your land. village: the creek and the people. beach: the pier. forest: wood, wild things and the old house. mountain: caves and buffalo. mangrove: the tide. boat house: winter. the rig. Where lost things go.
Object.assign(MAPNAMES, { jungle: 'Greenveil Forest', sea: 'the Boat House', rig: 'the Rig', under: 'Where Lost Things Go' }); BIOME.sea = 'beach'; BIOME.under = 'jungle';
// the low round wall that everybody sits on, with earth and small flowers inside. back = the half behind the trunk
const ringWall = (g, cx, cy, back) => { const RX = 34, RY = 10, px = (x, y, c, w = 1, h = 1) => { g.fillStyle = '#' + c; g.fillRect(cx + x, cy + y, w, h); };
  if (back) { for (let y = -RY; y <= RY; y++) { const w = Math.round(RX * Math.sqrt(1 - y * y / (RY + .5) ** 2)); px(-w - 1, y, '4a4038', w * 2 + 3); px(-w, y, 'd8ccb8', w * 2 + 1); const v = w - (y < 0 ? 4 : 5); if (v > 0 && y > -RY + 1 && y < RY - 1) { px(-v, y, y < 0 ? '5a3a24' : '6e4a2c', v * 2 + 1); } } for (let i = 0; i < 26; i++) { const x = Math.round((hash2(i, 5) - .5) * 52), y = Math.round((hash2(i, 9) - .5) * 11); px(x, y, ['4a9a34', '86c83c', '2a6a34'][i % 3], 2, 2); if (i % 5 === 0) px(x, y - 2, ['ff9ac0', 'ffe27a', 'f8f4ff'][i % 3], 2, 2); } return; }
  for (let x = -RX; x <= RX; x++) { const y = Math.round(RY * Math.sqrt(Math.max(0, 1 - x * x / (RX + .5) ** 2))), k = Math.floor((x + RX + 3) / 9), e = (x + RX + 3) % 9; px(x, y - 3, '4a4038'); px(x, y - 2, e ? 'f4ead8' : 'b8a890'); px(x, y - 1, e ? 'd8ccb8' : '9a8a78', 1, 2); px(x, y + 1, '8a7a6a'); px(x, y + 2, e ? ['b8a890', 'a89880', 'c0b098'][k % 3] : '7a6a5c', 1, 4); px(x, y + 6, '8a7a6a'); px(x, y + 7, '4a4038'); } px(-RX - 1, -2, '4a4038', 1, 9); px(RX + 1, -2, '4a4038', 1, 9);
  for (const [x, c] of [[-22, '5a9ad8'], [16, 'e8785a']]) { const y = Math.round(RY * Math.sqrt(1 - x * x / (RX + .5) ** 2)); px(x, y - 5, '4a4038', 9, 5); px(x + 1, y - 4, c, 7, 3); px(x + 1, y - 4, 'f8f0e0', 7, 1); } };
const seaFish = () => S && S.season === 3 ? 'w' : 'o';
const OUTMAPS = ['village', 'beach', 'jungle', 'mountain', 'mangrove', 'farm', 'sea'];
// ---- Banana Creek: from the forest, past the farm, through the village, to the sea. In summer the water sinks, first at the sea and then further up every week
const CREEKS = { beach: [0, .16], village: [.16, .5], farm: [.5, .64], jungle: [.64, 1] };
const creekLow = () => !S || S.season !== 1 ? 0 : [.22, .5, .78, 1.01][Math.min(3, (S.day - 1) / 7 | 0)];
const creekBed = new Map(); // map id -> tiles that you can walk on today because the water is gone
function creek(m, pts, w) { // drawn from the source down to the sea
  m.path(pts, w, G.WATER, [G.CLIFF, G.PLANK]); const [a, b] = CREEKS[m.id], low = creekLow(), bed = new Set(); let len = 0; const L = pts.map((p, i) => len += i ? Math.hypot(p[0] - pts[i - 1][0], p[1] - pts[i - 1][1]) : 0); m.creek = new Map();
  for (let y = 0; y < m.h; y++) for (let x = 0; x < m.w; x++) { if (m.at(x, y) !== G.WATER) continue; let best = 99, at = 0; for (let i = 0; i + 1 < pts.length; i++) { const [ax, ay] = pts[i], [bx, by] = pts[i + 1], dx = bx - ax, dy = by - ay, t = clamp(((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy || 1), 0, 1), d = Math.hypot(x - ax - dx * t, y - ay - dy * t); if (d < best) { best = d; at = (L[i] + (L[i + 1] - L[i]) * t) / len; } } if (best > w) continue; const o = lerp(b, a, at); m.creek.set(K(x, y), o); if (low && o < low - (hash2(x >> 1, y >> 1, 4) - .5) * .04) { if (hash2(x, y, 9) > .9) continue; m.set(x, y, G.MUD); bed.add(K(x, y)); } }
  if (low) m.year = 'low' + low; creekBed.set(m.id, bed); return m;
}
// ---- the mangrove has a tide: low water in the morning, high from noon on
const TIDEAT = [300, 720]; const tideLow = () => !!S && S.time >= TIDEAT[0] && S.time < TIDEAT[1];
Object.assign(MAPDEFS, {
  farm() {
    const m = new GMap('farm', 86, 64, G.GRASS);
    m.rect(0, 0, 86, 3, G.CLIFF).rect(0, 0, 2, 64, G.CLIFF).rect(84, 0, 2, 64, G.CLIFF).rect(0, 61, 86, 3, G.CLIFF);
    for (let i = 0; i < 86; i++) { if (vnoise(i * .3, 1, 9) > .5) m.set(i, 3, G.CLIFF); }
    for (let y = 14; y < 59; y++) for (let x = 4; x < 82; x++) { const e = Math.min(x - 3, 82 - x, 59 - y, y - 13); if (e + (vnoise(x * .3, y * .3, 12) - .5) * 5 > 1 && vnoise(x * .17, y * .17, 31) < .2) m.set(x, y, G.DIRT); }
    m.rect(56, 0, 7, 4, G.GRASS).rect(82, 4, 4, 8, G.GRASS); creek(m, [[59, 0], [60, 6], [68, 9], [77, 8], [86, 8]], 5); m.blob(13, 52, 6, 4, G.WATER);
    m.rect(34, 0, 3, 6, G.DIRT).rect(34, 58, 3, 6, G.DIRT).rect(80, 24, 6, 3, G.DIRT);
    m.path([[35, 5], [35, 25], [35, 59]], 2, G.DIRT).path([[13, 13], [20, 16], [35, 25], [82, 25]], 2, G.DIRT);
    m.bld({ k: 'home', x: 9, y: 11, w: 7, d: 4, door: S && S.houseLv > 1 ? 4 : 3, act: 'house' }); m.bld({ k: 'container', x: 20, y: 11, w: 8, d: 3, door: 5, act: 'home8', name: 'The steel cabin' });
    m.bld({ k: 'glass', x: 42, y: 13, w: 7, d: 4, door: 3, act: 'greenhouse' });
    m.exit(34, 0, 3, 1, 'jungle', 35, 56).exit(34, 63, 3, 1, 'beach', 11, 3).exit(85, 24, 1, 3, 'village', 2, 25); m.farm = 1; m.fish = 'r'; return m;
  },
  village() {
    const m = new GMap('village', 84, 62, G.GRASS); m.rect(0, 0, 84, 2, G.CLIFF).rect(0, 60, 84, 2, G.CLIFF).rect(82, 0, 2, 62, G.CLIFF).rect(0, 0, 1, 4, G.CLIFF).rect(0, 12, 1, 12, G.CLIFF).rect(0, 27, 1, 35, G.CLIFF).rect(29, 59, 7, 3, G.GRASS);
    creek(m, [[0, 7], [13, 7], [24, 12], [31, 20], [34, 30], [31, 42], [33, 52], [32, 62]], 5);
    m.path([[0, 25], [30, 25]], 3, G.DIRT, [G.WATER]).path([[37, 25], [46, 26]], 3, G.DIRT, [G.WATER]).path([[66, 26], [74, 28], [83, 31]], 3, G.DIRT).path([[38, 0], [38, 25]], 3, G.DIRT).path([[40, 21], [70, 21]], 2, G.DIRT).path([[43, 17], [43, 21]], 2, G.DIRT).path([[69, 21], [69, 26]], 2, G.DIRT).path([[76, 24], [76, 28]], 2, G.DIRT).path([[48, 28], [48, 61]], 3, G.DIRT).path([[39, 44], [78, 44]], 2, G.DIRT).path([[38, 57], [70, 57]], 2, G.DIRT);
    m.path([[16, 26], [15, 36], [17, 46], [28, 46]], 2, G.DIRT, [G.WATER]).path([[35, 46], [48, 45]], 2, G.DIRT, [G.WATER]).rect(27, 24, 12, 3, G.PLANK).rect(27, 45, 10, 2, G.PLANK);
    m.square(56, 27.5, 12, 6, G.STONE, [G.GRASS, G.DIRT]); m.blob(9, 34, 5, 3, G.JUNGLE).blob(6, 54, 5, 4, G.JUNGLE).blob(77, 50, 4, 5, G.JUNGLE);
    m.square(43, 30.4, 4.6, 3, G.STONE, [G.GRASS, G.DIRT]); // the small round with the fountain, beside the big square
    for (const [k, x, y, n, wall, roof, ic] of [['store', 4, 20, 'Rosie\'s Seeds', '3a8', 'd64', 'carrot'], ['carpenter', 15, 20, 'Miles\' Workshop', 'c95', '863', 'wood'], ['clinic', 41, 16, 'Clinic', 'eef', '5ab', 'jamu_tonic'], ['hall', 51, 18, 'Village Hall', 'fed', 'b43', 'royal_seal'], ['museum', 62, 18, 'Museum', 'ecb', '954', 'bronze_drum'], ['smith', 72, 23, 'Mei Lin\'s Forge', '998', '556', 'hammer'], ['cafe', 38, 41, 'Ravi\'s Kitchen', 'fc6', 'c43', 'steamed_rice'], ['bakery', 51, 41, 'Bonnie\'s Cakes', 'fbe0c0', 'c87a4a', 'chocolate_cake'], ['dewi', 61, 41, 'Talia\'s Weaving House', '37a', 'fb5', 'royal_batik']]) m.bld({ k, x, y, w: 7, d: 3, door: DOOR2[k] || 3, act: k, name: n, wall, roof, icon: ic });
    for (const [k, x, y, wall, roof] of [['home1', 38, 54, 'da7', '864'], ['home2', 71, 41, '8c9', '953'], ['home3', 52, 54, 'f9a', '745'], ['home4', 63, 54, 'adf', '864'], ['home5', 18, 43, 'b8a890', '6a5a5a']]) m.bld({ k, x, y, w: 7, d: 3, door: DOOR2[k] || 3, act: k, name: '', wall, roof });
    if (S && S.two && (S.two.house || S.two.hs && S.two.hs.st >= 3)) m.bld({ k: 'home9', x: 6, y: 47, w: 7, d: 3, door: 3, act: 'home9', name: 'Granny Joy\'s house', wall: 'f4dca8', roof: 'c8603a' });
    m.bld({ k: 'greattree', x: 54, y: 28, w: 4, d: 1, act: 'greattree', name: 'The old rain tree' }); m.bld({ k: 'board', x: 47, y: 22, w: 2, d: 1, act: 'board', name: 'Notice board' }); m.bld({ k: 'statue', x: 41, y: 31, w: 4, d: 2, act: 'statue', name: 'The sea serpent fountain' }); m.bld({ k: 'trishaw', x: 55, y: 45, w: 3, d: 1, look: 'Ravi\'s three wheels. Two of them go where he wants.' });
    m.exit(0, 24, 1, 3, 'farm', 83, 25).exit(37, 0, 3, 1, 'mountain', 29, 42).exit(47, 61, 3, 1, 'beach', 41, 3).exit(83, 30, 1, 3, 'mangrove', 2, 23);
    m.lights = [[26, 23], [39, 23], [46, 23], [66, 23], [46, 32], [66, 31], [12, 24], [50, 46], [70, 46], [26, 48], [50, 58], [40, 8], [77, 27]]; m.fish = 'r'; return m;
  },
  beach() {
    const m = new GMap('beach', 84, 38, G.SAND); m.rect(0, 0, 84, 2, G.CLIFF); for (let x = 0; x < 84; x++) for (let y = 0; y < 38; y++) { const e = 20 + (vnoise(x * .12, 3, 5) - .5) * 7; if (y > e) m.set(x, y, G.WATER); else if (y < 5 + vnoise(x * .2, 8, 2) * 3 && y > 1) m.set(x, y, G.GRASS); }
    m.rect(0, 0, 2, 38, G.CLIFF).rect(82, 0, 2, 38, G.CLIFF).rect(23, 0, 8, 2, G.SAND); creek(m, [[27, 0], [26, 8], [28, 15], [27, 23]], 5);
    m.path([[11, 0], [11, 12], [24, 12]], 2, G.DIRT, [G.WATER]).path([[30, 12], [41, 12], [41, 0]], 2, G.DIRT, [G.WATER]).path([[41, 12], [58, 12]], 2, G.DIRT).rect(22, 11, 11, 2, G.PLANK); m.rect(40, 13, 3, 18, G.PLANK).rect(36, 28, 11, 3, G.PLANK);
    m.bld({ k: 'fishshop', x: 49, y: 10, w: 7, d: 3, door: 4, act: 'fishshop', name: 'Captain Bala\'s Shed', wall: '6bc', roof: '357', icon: 'red_snapper' }); m.bld({ k: 'boat', x: 47, y: 30, w: 4, d: 2, act: 'boat', name: 'Captain Bala\'s boat' });
    m.exit(10, 0, 3, 1, 'farm', 35, 61).exit(40, 0, 3, 1, 'village', 48, 59); m.lights = [[39, 14], [42, 22], [36, 28], [47, 11], [57, 11]]; m.fish = 'o'; return m;
  },
  jungle() {
    const m = new GMap('jungle', 80, 62, G.JUNGLE); m.rect(0, 0, 80, 3, G.CLIFF).rect(0, 0, 2, 62, G.CLIFF).rect(0, 60, 80, 2, G.CLIFF).rect(78, 0, 2, 62, G.CLIFF).rect(20, 0, 8, 3, G.JUNGLE).rect(55, 59, 8, 3, G.JUNGLE);
    creek(m, [[23, 0], [22, 9], [28, 20], [40, 32], [52, 42], [57, 52], [59, 62]], 5); m.blob(28, 20, 5, 3, G.WATER, [G.JUNGLE]);
    m.path([[35, 61], [35, 46], [37, 34]], 2, G.DIRT, [G.WATER]).path([[37, 34], [44, 27], [50, 20], [79, 20]], 2, G.DIRT, [G.WATER]).path([[36, 46], [12, 46], [11, 30]], 2, G.DIRT).path([[50, 20], [54, 13]], 2, G.DIRT).rect(36, 28, 9, 6, G.JUNGLE); m.rect(37, 26, 3, 9, G.PLANK);
    m.path([[38, 26], [50, 20]], 2, G.DIRT, [G.WATER, G.PLANK]); creek(m, [[23, 0], [22, 9], [28, 20], [40, 32], [52, 42], [57, 52], [59, 62]], 5); m.blob(66, 40, 8, 6, G.GRASS).blob(66, 9, 6, 4, G.GRASS).blob(12, 18, 6, 4, G.GRASS);
    m.bld({ k: 'oldhouse', x: 8, y: 28, w: 7, d: 3, door: 4, act: 'oldhouse', name: 'The old house', wall: '6a5a6a', roof: '3c3048' }); m.bld({ k: 'hut', x: 52, y: 11, w: 5, d: 3, door: 2, act: 'hut', name: 'Old Moss\'s Hut', wall: '864', roof: '7a4', icon: 'moonfruit' });
    if (S && S.two && S.two.gus >= 4 && S.season === 1 && S.day >= 24) m.bld({ k: 'lostdoor', x: 21, y: 5, w: 3, d: 1, door: 1, act: 'lostdoor', name: 'A door' });
    m.exit(34, 61, 3, 1, 'farm', 35, 3).exit(79, 19, 1, 3, 'mountain', 2, 31); m.lights = [[50, 12], [58, 12], [33, 44], [47, 24]]; m.fish = 'r'; return m;
  },
  mountain() {
    const m = new GMap('mountain', 70, 46, G.GRASS); m.rect(0, 0, 70, 9, G.CLIFF).rect(0, 44, 70, 2, G.CLIFF).rect(68, 0, 2, 46, G.CLIFF).rect(0, 0, 2, 46, G.CLIFF).blob(56, 11, 12, 5, G.CLIFF).blob(6, 12, 6, 5, G.CLIFF);
    m.path([[29, 45], [29, 22], [18, 12]], 2, G.DIRT).path([[0, 31], [29, 31]], 2, G.DIRT).path([[29, 27], [44, 27], [51, 25]], 2, G.DIRT).path([[29, 20], [37, 15]], 2, G.DIRT).blob(39, 13, 5, 3, G.STONE);
    m.bld({ k: 'cave', x: 16, y: 9, w: 5, d: 3, door: 2, act: 'caves', name: 'Echo Caves', big: 1 }); m.bld({ k: 'home6', x: 48, y: 23, w: 7, d: 3, door: 4, act: 'home6', name: 'Benny\'s place', wall: 'c86a4a', roof: '7a4a34' });
    for (const [i, [x, y]] of [[36, 11], [41, 11], [44, 14]].entries()) m.bld({ k: 'pillar' + i, x, y, w: 2, d: 1, act: 'ruin', name: 'Old steps' });
    m.exit(28, 45, 3, 1, 'village', 38, 3).exit(0, 30, 1, 3, 'jungle', 77, 20); m.lights = [[15, 11], [21, 11], [46, 25], [35, 16]]; m.fish = null; return m;
  },
  mangrove() {
    const low = tideLow(), m = new GMap('mangrove', 64, 50, G.MUD); m.rect(0, 0, 64, 2, G.CLIFF).rect(0, 48, 64, 2, G.CLIFF).rect(62, 0, 2, 50, G.CLIFF).rect(0, 0, 2, 50, G.CLIFF); m.rect(0, 22, 3, 3, G.DIRT);
    for (let y = 2; y < 48; y++) for (let x = 6; x < 62; x++) { const v = vnoise(x * .13, y * .13, 21); if (v > .54 || !low && v > .3) m.set(x, y, G.WATER); }
    m.path([[2, 23], [20, 23]], 2, G.PLANK).rect(18, 20, 8, 6, G.PLANK).blob(44, 11, 5, 4, G.JUNGLE).blob(52, 27, 5, 4, G.JUNGLE).blob(13, 39, 5, 4, G.JUNGLE).blob(33, 40, 4, 3, G.JUNGLE).blob(30, 9, 3, 2.5, G.JUNGLE);
    m.rect(9, 9, 9, 6, G.PLANK).path([[13, 14], [13, 23]], 2, G.PLANK); m.bld({ k: 'home7', x: 10, y: 11, w: 7, d: 3, door: 3, act: 'home7', name: 'Elder Marlin\'s house', wall: '8aa8a0', roof: '4a6a6a' });
    m.bld({ k: 'tidepole', x: 24, y: 21, w: 1, d: 1, act: 'tidepole', name: 'The tide pole' }); m.bld({ k: 'rowboat', x: 26, y: 24, w: 3, d: 1, act: 'rowboat', name: 'A small boat', cond: () => !P.row });
    m.year = low ? 'low' : 'high'; m.tidal = 1; m.exit(0, 22, 1, 3, 'village', 80, 31); m.lights = [[17, 20], [25, 20], [18, 25], [9, 14]]; m.fish = 'm'; return m;
  },
  // ---- Captain Bala's boat house, far out. Only winter is worth the trip: salmon come through, and the big crabs walk
  sea() {
    const m = new GMap('sea', 72, 50, G.WATER); m.rect(28, 18, 16, 8, G.PLANK).rect(28, 26, 6, 3, G.PLANK).rect(32, 26, 10, 3, G.PLANK).rect(25, 21, 4, 4, G.PLANK).rect(33, 28, 3, 8, G.PLANK).rect(28, 35, 14, 2, G.PLANK).rect(14, 22, 13, 2, G.PLANK).rect(43, 22, 14, 2, G.PLANK);
    m.bld({ k: 'boathouse', x: 31, y: 21, w: 8, d: 3, door: 3, act: 'boathouse', name: 'The boat house', wall: '7a8a90', roof: '3a4a5a' });
    [[13, 19], [19, 19], [47, 19], [53, 19]].forEach(([x, y], i) => m.bld({ k: 'pen' + i, x, y: y + 2, w: 5, d: 3, pen: 1, act: 'pen' + i, name: 'Salmon pen' })); [[10, 32], [18, 40], [30, 44], [46, 42], [58, 36], [62, 14], [8, 12], [36, 7]].forEach(([x, y], i) => m.bld({ k: 'pot' + i, x, y, w: 1, d: 1, act: 'pot' + i, name: 'Crab pot' }));
    m.bld({ k: 'boat', x: 42, y: 36, w: 4, d: 2, act: 'boat', name: 'Captain Bala\'s boat' }); m.bld({ k: 'rowboat', x: 24, y: 36, w: 3, d: 1, act: 'rowboat', name: 'His father\'s rowing boat', cond: () => !P.row });
    m.exit(71, 20, 1, 8, 'rig', 26, 30); m.lights = [[27, 21], [43, 25], [32, 28], [41, 36], [14, 23], [56, 23]]; m.fish = seaFish(); return m;
  },
  rig() {
    const m = new GMap('rig', 50, 40, G.WATER); m.steel = 1; m.rect(11, 12, 28, 14, G.PLANK).rect(7, 13, 5, 8, G.PLANK).rect(25, 25, 3, 8, G.PLANK).rect(20, 31, 13, 3, G.PLANK);
    m.bld({ k: 'rigtower', x: 14, y: 17, w: 6, d: 3, act: 'rigtower', name: 'The drill' }); m.bld({ k: 'rigmess', x: 27, y: 16, w: 7, d: 3, door: 4, act: 'mess', name: 'The cabins' }); m.bld({ k: 'rigcrane', x: 36, y: 23, w: 2, d: 1, look: 'It is asleep, and it is still holding on to its hook.' }); m.bld({ k: 'rigflare', x: 9, y: 14, w: 1, d: 1, look: 'You can see this flame from the pier at home, if you know where to look.' }); m.bld({ k: 'rigvalve', x: 8, y: 18, w: 2, d: 1, act: 'rigvalve', name: 'The big tap' });
    m.bld({ k: 'tubestack', x: 13, y: 24, w: 3, d: 1, look: 'Somebody with yellow eyes lives in the biggest pipe.' }); m.bld({ k: 'drums', x: 36, y: 16, w: 2, d: 1, look: 'Tomatoes in an oil drum. They taste of sun and only a little of Tuesday.' }); m.bld({ k: 'hose', x: 22, y: 16, w: 2, d: 1, look: 'In case of fire. There is a fire. It is on purpose.' }); m.bld({ k: 'rigcrates', x: 29, y: 24, w: 2, d: 1, look: 'Oranges, for the crew. One crate says DO NOT OPEN and has been opened.' });
    m.bld({ k: 'rowboat', x: 22, y: 34, w: 3, d: 1, act: 'rowboat', name: 'His father\'s rowing boat' }); m.lights = [[25, 13], [35, 13], [12, 22], [33, 24], [22, 31], [31, 31]]; m.marks = [['deckrose', 21.5, 21]]; m.fish = seaFish(); return m;
  },
  // ---- under the creek
  under() {
    const m = new GMap('under', 34, 26, G.VOID); m.blob(17, 13, 14, 9.5, G.MIST).blob(8, 17, 3, 2, G.WATER, [G.MIST]).blob(26, 8, 3, 1.6, G.WATER, [G.MIST]); m.rect(16, 21, 3, 4, G.MIST); m.indoor = 1; m.door = [17, 22]; m.objs = {}; m.soil = {};
    m.bld({ k: 'lostpile0', x: 6, y: 11, w: 3, d: 1, act: 'lostpile', name: 'Left shoes' }); m.bld({ k: 'lostpile1', x: 24, y: 16, w: 3, d: 1, act: 'lostpile', name: 'Umbrellas' }); m.bld({ k: 'lostpile2', x: 10, y: 6, w: 3, d: 1, act: 'lostpile', name: 'Keys' }); m.bld({ k: 'losttable', x: 15, y: 10, w: 4, d: 1, act: 'lostshop', name: 'The table' });
    m.exit(16, 24, 3, 1, 'jungle', 22, 7); m.lights = [[12, 9], [21, 9], [9, 15], [25, 14]]; m.fish = null; return m;
  },
});
for (const id of ['coral', 'ember', 'mist', 'bandar', 'stilt', 'highland', 'padang', 'city']) MAPNAMES[id] = MAPNAMES[id] || id;
Object.assign(HOUSESTYLE, { oldhouse: { plan: 'tower', mat: 'shake', wall: 'board', x: ['chimney', 'ivy'] }, boathouse: { plan: 'cabin', mat: 'shake', wall: 'plank', base: 'stilt', x: ['chimney', 'buoys', 'barrel'] }, home5: { plan: 'cabin', mat: 'shake', wall: 'log', flip: 1, x: ['chimney', 'woodpile'] }, home6: { plan: 'hall', mat: 'shake', wall: 'plank', x: ['hay', 'barrel', 'hang'] }, home7: { plan: 'raised', mat: 'thatch', wall: 'plank', base: 'stilt', x: ['hang', 'lantern'] }, home9: { plan: 'ell', mat: 'tile', wall: 'board', x: ['chimney', 'planter', 'hang'] } });
// ---------- pictures for what the first game did not have ----------
const steel = (p, x0, y0, w, h, c) => { for (let y = y0; y < y0 + h; y++) for (let x = x0; x < x0 + w; x++) { const r = (x - x0) % 6; p.set(x, y, tone(c, (r === 0 ? -1.5 : r === 1 ? .9 : r === 2 ? .5 : r === 5 ? -.7 : 0) + (y - y0 < 2 ? .6 : y0 + h - y < 4 ? -1 : 0) + (hash2(x, y >> 1, 3) > .985 ? -1.6 : 0))); } };
const TWOART = {
  container: o => { const W = o.w * 16 + 8, H = 96, p = new Px(W, H), by = H - 2, x0 = 5, w = W - 10, c = '3f8f8a';
    for (let x = x0 + 4; x < x0 + w; x += 24) p.box(x, by - 5, 9, 5, '8a8a92'); steel(p, x0, by - 41, w, 37, c); // the roof, seen from above, with a small garden on it
    for (let y = by - 62; y < by - 41; y++) for (let x = x0 - 1; x < x0 + w + 1; x++) p.set(x, y, tone('56a8a0', ((x - x0) % 6 === 0 ? -1 : (x - x0) % 6 === 1 ? .7 : 0) + (y === by - 42 ? -2 : y === by - 62 ? 1.4 : 0))); for (let i = 0; i < 5; i++) { const x = x0 + 8 + i * 12; p.box(x, by - 58, 10, 7, '9a6438'); for (let k = 0; k < 9; k++) p.set(x + 1 + hash2(i, k) * 8 | 0, by - 59 - hash2(k, i) * 4 | 0, ['5ab83a', '3f9a2c', 'f06a8a', 'ffd84a'][(k + i) % 4]); }
    p.rect(x0 + w - 18, by - 78, 5, 22, '7a828a').rect(x0 + w - 20, by - 80, 9, 3, '5a626a').rect(x0 + w - 17, by - 78, 1, 22, 'a8b0b8'); // the stove pipe
    p.box(x0, by - 41, 3, 37, '2f6e6a').box(x0 + w - 3, by - 41, 3, 37, '2f6e6a'); const win = (x, y) => { p.box(x, y, 19, 15, 'f4ead0').rect(x + 2, y + 2, 15, 11, '8ad4e8').rect(x + 2, y + 2, 4, 9, 'f8c0b0').rect(x + 13, y + 2, 4, 9, 'f8c0b0').rect(x + 9, y + 2, 1, 11, 'f4ead0').rect(x + 6, y + 3, 2, 3, 'e8fbff'); p.box(x - 1, y + 15, 21, 4, '9a6438'); for (let k = 0; k < 10; k++) p.set(x + k * 2, y + 14 - (k % 3 ? 1 : 0), ['e8486a', '5ab83a', 'ffd84a'][k % 3]); }; win(x0 + 9, by - 36); win(x0 + 38, by - 36);
    const dx = 4 + 5 * 16 - 1; p.box(dx, by - 34, 18, 31, 'e8a23a').rect(dx + 2, by - 32, 14, 9, 'f8c868').rect(dx + 13, by - 18, 2, 3, '6a4020').rect(dx - 2, by - 3, 22, 3, 'b07a42'); for (let x = dx - 5; x < dx + 24; x++) p.rect(x, by - 41 + Math.abs((x - dx - 9) >> 3), 1, 5, (x >> 2) % 2 ? 'fff0d0' : 'e86a4a');
    // the wall that Finn was allowed to paint: a sun, a buffalo, a very small house
    p.ell(x0 + w - 11, by - 29, 5, 5, 'ffd84a').ell(x0 + w - 12, by - 12, 5, 3, '5a4a4a').rect(x0 + w - 16, by - 9, 1, 3, '5a4a4a').rect(x0 + w - 9, by - 9, 1, 3, '5a4a4a').set(x0 + w - 17, by - 14, '5a4a4a');
    for (let x = x0 + 2; x < x0 + w; x++) { const y = by - 44 + Math.round(Math.sin((x - x0) / 9) * 1.4) + 4; if (x % 7 === 0) p.set(x, y, 'ffe07a').set(x, y + 1, 'ffb84a'); else if (x % 7 > 1 && x % 2) p.set(x, y, '3a3a44'); } return p.out().canvas(); },
  greattree: () => { const c = treeSprite('jungle', 2), W = 184, H = 160, m = mk(W, H), g = m.getContext('2d'); g.imageSmoothingEnabled = false; for (const [dx, dy, v] of [[-26, -8, 2], [26, -8, 4], [0, -20, 0]]) { const q = treeSprite('jungle', v); for (let x = 0; x < q.width; x += 3) { const h = q.height * (.66 + hash2(x / 6 | 0, v) * .1) | 0; g.drawImage(q, x, 0, 3, h, (W >> 1) - (q.width >> 1) + dx + x, H - 34 - q.height + dy, 3, h); } }
    ringWall(g, W >> 1, H - 15, 1); g.drawImage(c, (W >> 1) - (c.width >> 1), H - c.height - 10); ringWall(g, W >> 1, H - 15, 0); return m; },
  tidepole: () => { const p = new Px(24, 62); p.box(9, 6, 6, 54, '8a5a34'); for (let y = 10; y < 58; y += 6) p.rect(9, y, y % 12 ? 3 : 6, 1, 'f4e8c8'); p.rect(9, 40, 6, 20, '5a7a6a').rect(8, 3, 8, 4, 'e8c04a').line(4, 24, 9, 26, 'd84a3a', 2).line(15, 26, 20, 23, 'd84a3a', 2); return p.out().canvas(); },
  rowboat: () => { const p = new Px(56, 26); p.poly([[3, 9], [53, 9], [46, 22], [10, 22]], 'a8622e').poly([[8, 10], [48, 10], [43, 18], [13, 18]], '6a3c1e').rect(3, 7, 51, 3, 'd89a54').rect(18, 9, 5, 9, 'c88a48').rect(33, 9, 5, 9, 'c88a48').line(8, 4, 30, 14, 'e8c890', 2).line(48, 4, 26, 14, 'e8c890', 2); return p.out().canvas(); },
  pen: () => { const p = new Px(88, 58); p.ell(43, 32, 41, 23, '2a4a5a').ell(43, 32, 37, 19, '1f7a9a').ell(43, 31, 35, 17, '2a90b0'); for (let i = 0; i < 26; i++) { const a = i / 26 * TAU, x = 43 + Math.cos(a) * 39, y = 32 + Math.sin(a) * 21; p.ell(x, y, 4, 3, i % 2 ? 'f08a3a' : 'f8f4e8'); if (i % 3 === 0) p.rect(x, y - 9, 1, 8, 'c8d0d8'); } for (let x = 8; x < 80; x += 2) p.set(x, 20 - Math.sin((x - 8) / 72 * Math.PI) * 8 + 4 | 0, 'c8d0d8'); return p.out().canvas(); },
  crabpot: () => { const p = new Px(24, 34); p.ell(11, 28, 9, 3, 'dff4fa').ell(11, 22, 7, 7, 'f0602a').rect(5, 21, 13, 3, 'fff4e0').rect(10, 4, 2, 13, '6a4a34').poly([[12, 4], [22, 7], [12, 11]], 'ffd23a'); return p.out().canvas(); },
  lostdoor: () => { const p = new Px(56, 78); p.box(8, 4, 40, 72, '5a4a7a').rect(11, 8, 34, 68, '2a1c44').box(13, 10, 30, 66, '7a4a9a'); for (let y = 14; y < 70; y += 18) p.box(17, y, 9, 13, '5f3680').box(30, y, 9, 13, '5f3680'); p.ell(38, 44, 2.4, 2.4, 'ffd84a').rect(26, 26, 5, 2, 'ffe9a0'); for (let i = 0; i < 20; i++) p.set(9 + hash2(i, 1) * 38 | 0, 5 + hash2(i, 2) * 70 | 0, i % 3 ? 'c8a8ff' : 'ffffff'); for (let i = 0; i < 14; i++) p.line(6 + i * 3.4, 76, 6 + i * 3.4 + (i % 3 - 1), 70 - hash2(i, 5) * 9, i % 2 ? '4a8a5a' : '3a6a4a'); return p.out().canvas(); },
  lostpile: o => { const p = new Px(56, 46), n = +o.k.slice(-1), R = mulberry(n + 3); for (let i = 0; i < 26; i++) { const t = i / 26, x = 28 + (R() - .5) * 44 * (1 - t * .7), y = 42 - t * 30, c = ['d8584a', '4a8ac8', 'f0c040', '6ab05a', 'c87ad8', 'f0e8d8'][i % 6]; if (n === 0) p.ell(x, y, 5, 2.6, c).rect(x - 5, y + 1, 10, 1, 'f8f4e8').ell(x + 1, y - 1, 2, 1, tone(c, -2)); else if (n === 1) p.poly([[x - 7, y], [x, y - 6], [x + 7, y]], c).line(x, y, x, y + 7, '5a4030').set(x + 1, y + 7, '5a4030'); else p.ell(x, y, 2.6, 2.6, 'e8c04a').set(x, y, '4a3a20').rect(x + 2, y, 6, 1, 'e8c04a').set(x + 6, y + 1, 'e8c04a').set(x + 8, y + 1, 'e8c04a'); } return p.out().canvas(); },
  losttable: () => { const p = new Px(72, 44); p.box(4, 18, 64, 9, '8a5ab0').rect(4, 18, 64, 2, 'b88ae0').rect(8, 27, 3, 15, '4a3060').rect(61, 27, 3, 15, '4a3060'); for (let x = 5; x < 67; x += 4) p.rect(x, 27, 3, 5 + (x >> 2) % 3, '6a4490'); p.ell(18, 13, 5, 5, 'a8f0ff').ell(18, 12, 2, 2, 'ffffff').box(30, 9, 8, 9, 'e8c04a').ell(52, 14, 6, 4, 'f06a8a').rect(48, 7, 1, 6, '5ab83a'); return p.out().canvas(); },
};
{ const plain = houseSprite; houseSprite = o => { const k = o && String(o.k).replace(/^pen\d$/, 'pen').replace(/^pot\d$/, 'crabpot').replace(/^lostpile\d$/, 'lostpile'); if (!o || !TWOART[k] || o.act === undefined) { if (o && o.k === 'oldhouse' && typeof S !== 'undefined' && S && (S.season === 2 || S.two && S.two.bakers) && !stillLife()) { const c = plain(o); return spr('oldhouselit' + o.x, () => { const m = mk(c.width, c.height), g = m.getContext('2d', { willReadFrequently: true }); g.drawImage(c, 0, 0); const im = g.getImageData(0, 0, m.width, m.height), d = im.data; for (let i = 0; i < d.length; i += 4) if (d[i + 3] > 9 && d[i + 2] > d[i] + 24 && d[i + 2] > 120) { d[i + 2] = d[i + 2] * .3 | 0; d[i] = 255; d[i + 1] = Math.min(255, d[i + 1] * .95 | 0); } g.putImageData(im, 0, 0); return m; }); } return plain(o); } return spr('two' + k + (o.k === 'greattree' ? seasonNow2() : '') + (k === 'lostpile' ? o.k : ''), () => TWOART[k](o)); }; }
const seasonNow2 = () => S ? S.season : 1;
