// ---------- live world ----------
const P = { x: 0, y: 0, dir: 0, fr: 0, ft: 0, mv: 0, swing: 0, swDur: 0, swTool: null, inv: 0, kx: 0, ky: 0, charge: -1, bump: 0, ride: 0 };
let npcs = [], bugs = [], drops = [], shots = [], animals = [], monsters = [], petObj = null, hudDirty = 1, paused = 0, uiOpen = 0, actCd = 0, fishing = null, scramble = null, bubble = null, shake = 0, playing = false;
const fx = { ps: [], ts: [], text(x, y, s, c = '#fff') { this.ts.push({ x, y, s, c, t: 0 }); }, burst(x, y, c, n = 6, v = 1.4) { for (let i = 0; i < n; i++) this.ps.push({ x: x + rnd(-4, 4), y: y + rnd(-4, 4), vx: rnd(-v, v), vy: rnd(-v * 1.4, .2), c: Array.isArray(c) ? pick(c) : c, t: 0, l: rnd(18, 34), g: .09, s: ri(1, 2) }); }, water(x, y) { for (let i = 0; i < 6; i++) this.ps.push({ x: x + rnd(-6, 6), y: y + rnd(-10, -2), vx: rnd(-.3, .3), vy: rnd(.2, .8), c: '#9fe4ff', t: 0, l: 16, g: .06, s: 1 }); } };
const tileP = () => [P.x / T | 0, (P.y - 2) / T | 0], DV = [[0, 1], [-1, 0], [1, 0], [0, -1]];
const outdoor = () => !MAP.indoor && !MAP.dun;
function seasonForage(map) { const c = SCODE[S.season]; return Object.values(FORAGE).filter(f => f.maps.includes(map) && f.seas.includes(c)); }
const free = (m, o, x, y) => { const t = m.at(x, y); return !SOLIDG.has(t) && t !== G.PLANK && t !== G.STONE && !m.solidSet.has(K(x, y)) && !o[K(x, y)] && !m.exits.some(e => x >= e.x - 1 && x <= e.x + e.w && y >= e.y - 1 && y <= e.y + e.h) && !(m.id === 'farm' && farmBld(x, y)); };
const farmBld = (x, y) => S.blds.find(b => x >= b.x && x < b.x + BUILDS[b.k].w && y <= b.y && y > b.y - BUILDS[b.k].d);
function scatter(id, n, fn, types) { const m = getMap(id), o = objsOf(id); let k = 0; for (let i = 0; i < n * 12 && k < n; i++) { const x = ri(2, m.w - 3), y = ri(3, m.h - 3); if (!free(m, o, x, y) || S.maps[id].soil[K(x, y)] || (types && !types.includes(m.at(x, y)))) continue; const v = fn(x, y, m); if (v) { o[K(x, y)] = v; k++; } } return k; }
const TREEK = { farm: ['palm', 'fruit', 'jungle'], village: ['palm', 'bloom', 'fruit'], beach: ['palm'], jungle: ['jungle', 'jungle', 'banana', 'jungle', 'palm'], mountain: ['pine', 'pine', 'jungle'], mangrove: ['mangrove'], coral: ['palm'], ember: ['ember'], mist: ['mist'] };
const treeObj = m => { const k = pick(TREEK[m]); return { t: 'tree', k, v: ri(0, 5), hp: k === 'jungle' && m === 'jungle' ? 14 : 8, hard: m === 'jungle' && k === 'jungle' && chance(.5) ? 1 : 0 }; };
const nearDoor = (m, x, y) => m.blds.some(b => x >= b.x - 1 && x <= b.x + b.w && y > b.y - b.d && y <= b.y + 2);
function firstPopulate() {
  for (const id of Object.keys(TREEK)) {
    const m = getMap(id), o = objsOf(id), dens = { farm: .09, village: .025, beach: .02, jungle: .15, mountain: .1, mangrove: .1, coral: .05, ember: .05, mist: .07 }[id];
    for (let y = 3; y < m.h - 2; y++) for (let x = 2; x < m.w - 2; x++) {
      const t = m.at(x, y); if (!free(m, o, x, y) || t === G.DIRT || nearDoor(m, x, y)) continue; if (id === 'beach' && t === G.SAND && chance(.99)) continue;
      if (id === 'farm' && ((x > 7 && x < 34 && y > 11 && y < 19) || dist(x, y, 12, 13) < 6)) { if (chance(.05)) o[K(x, y)] = { t: 'weed', v: ri(0, 5) }; continue; }
      const c = vnoise(x * .22, y * .22, 77) * 1.5 * dens, r = Math.random(); let nb = 0; for (let a = -1; a < 2; a++) for (let b = -1; b < 2; b++) if ((o[K(x + a, y + b)] || {}).t === 'tree') nb++;
      if (r < c && !nb) o[K(x, y)] = treeObj(id); else if (r < c + (id === 'farm' ? .06 : .012) && id !== 'mist') o[K(x, y)] = chance(.5) || id !== 'farm' ? { t: 'weed', v: ri(0, 5) } : { t: 'rock', c: '9a9a94', v: ri(0, 5), hp: 2 }; else if (r < c + .075 && r > c + .068 && id !== 'farm' && id !== 'ember') o[K(x, y)] = { t: 'bush', v: ri(0, 11) };
    }
    dailySpawn(id, 2);
  }
  objsOf('house'); objsOf('greenhouse');
}
function dailySpawn(id, mul = 1) {
  const o = objsOf(id), n = t => Object.values(o).filter(q => q.t === t).length, F = seasonForage(id), dru = prof('druid') ? 1.5 : 1, lim = id === 'farm' ? 5 : 16;
  if (F.length) { const add = Math.round((id === 'farm' ? 1 : 5) * mul * dru); if (n('forage') < lim) scatter(id, add, () => ({ t: 'forage', id: pick(F).id })); }
  if (n('dig') < 4) scatter(id, chance(.7) ? ri(1, 2) : 0, () => ({ t: 'dig' }), [G.GRASS, G.SAND, G.JUNGLE, G.MUD, G.DIRT, G.ASH, G.MIST]);
  if (id === 'beach' && chance(.35)) scatter(id, 1, (x, y, m) => y > 13 ? { t: 'forage', id: 'message_in_a_bottle' } : null, [G.SAND]);
  if (chance(id === 'mist' ? .25 : .05 + luck() * .004) && !n('spark')) scatter(id, 1, () => ({ t: 'spark' }));
  if (['mountain', 'ember', 'farm', 'coral'].includes(id) && n('rock') < (id === 'farm' ? 40 : 16)) scatter(id, id === 'farm' ? 1 : 4, () => ({ t: 'rock', c: id === 'ember' ? '6a5a58' : '9a9a94', v: ri(0, 5), hp: 2, ore: id === 'ember' && chance(.12) ? 'orichalcum_ore' : id === 'mountain' && chance(.2) ? 'copper_ore' : undefined }), [G.GRASS, G.ASH, G.SAND]);
  const want = { farm: 0, village: 34, beach: 14, jungle: 220, mountain: 90, mangrove: 60, coral: 30, ember: 40, mist: 50 }[id]; if (n('tree') + n('sap') < want) scatter(id, 6, (x, y, m) => nearDoor(m, x, y) || m.at(x, y) === G.DIRT ? null : { t: 'sap', k: pick(TREEK[id]), g: 0 }, id === 'beach' ? [G.GRASS] : undefined);
  if (n('weed') < 24) scatter(id, 4, () => ({ t: 'weed', v: ri(0, 5) }), [G.GRASS, G.JUNGLE]);
}
// ---------- entering maps ----------
function enterMap(id, tx, ty, dir) {
  MAP = getMap(id); S.map = id; if (!S.maps[id]) S.maps[id] = { objs: {}, soil: {} };
  if (tx !== undefined) { P.x = tx * T + 8; P.y = ty * T + 12; } if (dir !== undefined) P.dir = dir;
  if (!S.seen[id]) { S.seen[id] = 1; if (outdoor()) toast('Discovered ' + MAPNAMES[id], 'mapscroll'); }
  bugs = []; drops = []; shots = []; monsters = []; fishing = null; bubble = null; P.charge = -1; if (MAP.indoor) P.ride = 0; spawnNPCs(); spawnAnimals(); if (outdoor()) for (let i = 0; i < 5; i++) spawnBug(); if (outdoor() && MAP.fish && chance(.5)) spawnBubble(); banner(MAP.indoor ? '' : cap(MAPNAMES[id].replace('your ', S.farm + ' ').replace(/^the /, ''))); music(); hudDirty = 1; camSnap = 1;
}
function enterFloor(id, f) {
  MAP = dungeonFloor(id, f); S.map = 'dun'; P.x = MAP.start[0] * T + 8; P.y = MAP.start[1] * T + 14; bugs = []; drops = []; shots = []; npcs = []; animals = []; petObj = null; bubble = null; fishing = null; P.ride = 0; monsters = MAP.monsters; P.charge = -1;
  if (MAP.boss) { const D = DUN[id], b = D.boss[f]; if (!S.bosses[id + f] || S.bossDay !== S.days + id + f) { monsters.push(makeMonster([0, b[1], b[2], b[3], b[4], b[0]], D.lv(f) + 3, MAP.w >> 1, (MAP.h >> 1) - 2, 1)); toast(b[0] + ' blocks the way!', b[4]); sfx('boss'); } else MAP.objs[K(MAP.w >> 1, MAP.h >> 1)] = { t: 'ladder' }; }
  const was = S.deep[id]; if (f > was) { S.deep[id] = f; if (f % 10 === 0) { gainXP('combat', f * 3); } } banner(MAP.name); music(); hudDirty = 1; camSnap = 1;
}
const leaveDungeon = () => { const h = DUN[MAP.dun].home; enterMap(h[0], h[1], h[2], 0); };
let warping = 0; function fade(fn) { if (warping) return; warping = 1; fadeTo(1, () => { fn(); fadeTo(0, () => { warping = 0; }); }); }
// ---------- collision ----------
const solidObj = o => o.t === 'tree' || o.t === 'stump' || o.t === 'rock' || o.t === 'dchest' || o.t === 'pot' || o.t === 'bush' || o.t === 'dead' || o.t === 'scrap' || o.t === 'ftree' && o.g > 5 || (o.t === 'p' && ITEMS[o.id] && ITEMS[o.id].kind !== 'path' && ITEMS[o.id].art[0] !== 'f_rug') || o.t === 'sap' && o.g > 1;
function solid(x, y) { if (SOLIDG.has(MAP.at(x, y))) return true; const k = K(x, y); if (MAP.solidSet.has(k)) return true; const o = objs()[k]; if (o && solidObj(o)) return true; return MAP.id === 'farm' && !!farmBld(x, y); }
function canStand(px, py, r = 4.5, fly) { for (const [a, b] of [[-r, -5], [r, -5], [-r, 0], [r, 0]]) { const x = Math.floor((px + a) / T), y = Math.floor((py + b) / T); if (fly ? [G.WALL, G.VOID].includes(MAP.at(x, y)) : solid(x, y)) return false; } return true; }
function moveBody(b, dx, dy, r, fly) { let m = 0; if (dx && canStand(b.x + dx, b.y, r, fly)) { b.x += dx; m = 1; } if (dy && canStand(b.x, b.y + dy, r, fly)) { b.y += dy; m = 1; } return m; }
// ---------- items on the ground ----------
function dropItem(x, y, id, n = 1, q = 0) { drops.push({ x: x + rnd(-6, 6), y: y + rnd(-3, 5), id, n, q, z: 8, vz: 1.6, t: 0 }); }
// ---------- farming ----------
function areaTiles(lv, dir, tx, ty) { const [dx, dy] = DV[dir], out = [], L = [[0, 1], [0, 3], [0, 5], [1, 3], [1, 5], [2, 5], [3, 7], [3, 9], [4, 11], [5, 14], [7, 18]][lv]; for (let f = 0; f < L[1]; f++) for (let s = -L[0]; s <= L[0]; s++) out.push([tx + dx * f + (dy ? s : 0), ty + dy * f + (dx ? s : 0)]); return out; }
const canTill = (x, y) => TILLABLE.has(MAP.at(x, y)) && !objs()[K(x, y)] && !MAP.solidSet.has(K(x, y)) && !(MAP.id === 'farm' && farmBld(x, y));
function cropStage(s) { const c = CROPS[s.c]; if (!c) return [0, 4]; const max = 4; return [s.g >= c.days ? max : Math.min(max - 1, Math.floor(s.g / c.days * max)), max]; }
const isRipe = s => s && s.c && CROPS[s.c] && s.g >= CROPS[s.c].days;
function cropQuality(f) { const k = skb('farming') * .035 + ({ basic_fertilizer: .15, rich_fertilizer: .35, star_fertilizer: .7 }[f] || 0) + luck() * .01, r = Math.random(); return r < k * .3 ? 3 : r < k * .75 ? 2 : r < k * 1.3 ? 1 : 0; }
function harvest(x, y) {
  const so = soil(), k = K(x, y), s = so[k]; if (!isRipe(s)) return false; const c = CROPS[s.c]; let n = 1; if (['berry', 'bean', 'grain'].includes(c.shape) && chance(.4)) n++; if (chance((S.perks.twin || 0) * .04)) n *= 2; for (let i = 0; i < n; i++) give(s.c, 1, i ? 0 : cropQuality(s.f));
  if (prof('seedsave') && chance(.15)) give(c.seed); S.stats.harvest = (S.stats.harvest || 0) + n; gainXP('farming', Math.round(5 + c.sell * .11)); fx.burst(x * T + 8, y * T + 6, ['#6cc04a', '#b8e07a'], 8); sfx('harvest'); if (c.re) s.g = c.days - c.re; else { delete s.c; s.g = 0; } return true;
}
function plant(x, y) {
  const h = held(), it = heldItem(); if (!it) return false; const s = soil()[K(x, y)];
  if (it.sapling) { if (!['farm', 'coral', 'city'].includes(MAP.id)) { toast('Fruit trees only take root on your farm, in New Senja or on Coral Isle.', it.id); return false; } if (s || !canTill(x, y)) { toast('Plant saplings on open ground.', it.id); return false; } for (let a = -1; a < 2; a++) for (let b = -1; b < 2; b++) if (solid(x + a, y + b)) { toast('It needs one clear tile all around.', it.id); return false; } objs()[K(x, y)] = { t: 'ftree', id: it.sapling, g: 0, fr: 0, v: ri(0, 5) }; useHeld(); sfx('plant'); gainXP('farming', 15); return true; }
  if (!it.grows) return false; if (!s) { toast('Till the soil with a hoe first.', 'hoe_0'); return false; } if (s.c) return false; const c = CROPS[it.grows]; if (!inSeason(c)) { toast(`${c.n} only grows in ${seasonNames(c.seas)}.`, it.id); return false; } s.c = c.id; s.g = 0; useHeld(); sfx('plant'); S.stats.planted = (S.stats.planted || 0) + 1; return true;
}
const inSeason = (c, m = MAP.id, s = S.season) => m === 'greenhouse' || m === 'coral' || c.seas.includes(SCODE[s]);
// ---------- using tools ----------
const toolCost = (t, tier, sk) => Math.max(.6, (t === 'rod' ? 3.5 : 2) - tier * .16 - lvl(sk) * .07);
function swing(it, dur) { P.swing = dur; P.swDur = dur; P.swTool = it.id; }
function hitObj(x, y, tool, pow) {
  const O = objs(), k = K(x, y), o = O[k]; if (!o) return false; const cx = x * T + 8, cy = y * T + 8;
  if (o.t === 'weed' && tool !== 'hoe') { delete O[k]; fx.burst(cx, cy, ['#6b4', '#8d6'], 7); sfx('cut'); if (chance(.6)) dropItem(cx, cy, 'plant_fiber', ri(1, 2)); if (chance(.04)) dropItem(cx, cy, pick(Object.values(CROPS).filter(c => c.src === 's' && inSeason(c, 'farm'))).seed); if (chance(.05)) spawnBug(cx, cy); gainXP('foraging', 1); return true; }
  if (o.t === 'dead' && (tool === 'axe' || tool === 'weapon')) { o.hp -= pow; o.sh = 8; sfx('chop'); fx.burst(cx, cy - 6, ['#9a8a80', '#6a5a58'], 5); if (o.hp <= 0) { delete O[k]; dropItem(cx, cy, 'wood', ri(3, 6)); if (chance(.2)) dropItem(cx, cy, 'coal', ri(1, 3)); gainXP('foraging', 9); sfx('fall'); S.stats.cleared = (S.stats.cleared || 0) + 1; } return true; }
  if (o.t === 'scrap' && (tool === 'pick' || tool === 'axe')) { o.hp -= pow; o.sh = 6; sfx('mine'); fx.burst(cx, cy, ['#c86a3a', '#8a8a94'], 6); if (o.hp <= 0) { delete O[k]; dropItem(cx, cy, pick(['iron_ore', 'copper_ore', 'copper_ore', 'stone', 'coal']), ri(2, 4)); if (chance(.05)) dropItem(cx, cy, 'scrap_map'); gainXP('mining', 9); sfx('break'); S.stats.cleared = (S.stats.cleared || 0) + 1; } return true; }
  if (tool === 'axe' && (o.t === 'tree' || o.t === 'stump' || o.t === 'sap')) {
    o.hp = (o.hp === undefined ? 1 : o.hp) - pow; o.sh = 8; sfx('chop'); fx.burst(cx, cy - 8, ['#a86', '#864', '#5b4'], 5); if (o.t === 'tree' && o.k === 'palm' && chance(.12) && !o.cc) { o.cc = 1; dropItem(cx, cy, chance(.004) ? 'golden_coconut' : 'coconut'); }
    if (o.hp <= 0) { const lum = prof('lumber') ? 1.3 : 1; if (o.t === 'tree') { dropItem(cx, cy, 'wood', Math.round(ri(6, 10) * lum)); if (o.hard) dropItem(cx, cy, 'hardwood', Math.round(ri(1, 3) * lum)); if (chance(.25)) dropItem(cx, cy, o.k === 'pine' ? 'pine_resin' : 'damar_resin'); if (chance(.06)) dropItem(cx, cy, 'wild_honeycomb'); O[k] = { t: 'stump', hp: 5, hard: o.hard, k: o.k }; gainXP('foraging', o.hard ? 26 : 14); sfx('fall'); shake = 6; for (let i = 0; i < 24; i++) fx.ps.push({ x: cx + rnd(-18, 18), y: cy - rnd(20, 50), vx: rnd(-.6, .6), vy: rnd(.1, .8), c: pick(['#4a4', '#6c5', '#3a3']), t: 0, l: rnd(30, 60), g: .02, s: 2 }); } else { if (o.t === 'stump') dropItem(cx, cy, o.hard ? 'hardwood' : 'wood', ri(2, 4)); delete O[k]; gainXP('foraging', 4); if (outdoor() && MAP.id !== 'farm' && o.t === 'stump') O[k] = { t: 'sap', k: o.k || pick(TREEK[MAP.id]), g: 0 }; } }
    return true;
  }
  if (tool === 'axe' && o.t === 'ftree') { o.chop = (o.chop || 0) + 1; o.sh = 8; sfx('chop'); if (o.chop > 6) { delete O[k]; dropItem(cx, cy, 'wood', 8); } return true; }
  if (tool === 'pick' && o.t === 'rock') { o.hp -= pow; o.sh = 6; sfx('mine'); fx.burst(cx, cy, ['#bbb', '#888', '#' + (o.c.length === 6 ? o.c : '999')], 5); if (o.hp <= 0) breakRock(x, y, o); return true; }
  if ((tool === 'pick' || tool === 'axe' || tool === 'weapon') && o.t === 'pot') { delete O[k]; sfx('break'); fx.burst(cx, cy, ['#b64', '#d86'], 9); const lv = MAP.dun ? DUN[MAP.dun].lv(MAP.floor) : 1; if (chance(.5)) { const g = Math.round(rnd(8, 20) + lv * 3); earn(g); fx.text(cx, cy - 10, '+' + g, '#ffd75a'); } else dropItem(cx, cy, pick(['coal', 'worm_bait', 'jungle_antidote', 'palm_bomb', 'cave_moss'])); return true; }
  if ((tool === 'pick' || tool === 'axe') && o.t === 'p') { if (o.inv && o.inv.some(Boolean)) { toast('Empty it first.', o.id); return true; } if (o.job) { toast('It is still working.', o.id); return true; } delete O[k]; dropItem(cx, cy, o.id); sfx('chop'); refreshLights(); return true; }
  if (tool === 'hoe' && o.t === 'dig') { delete O[k]; sfx('dig'); fx.burst(cx, cy, ['#a86', '#864'], 10); digLoot(cx, cy); return true; }
  return false;
}
function breakRock(x, y, o) {
  const O = objs(), k = K(x, y), cx = x * T + 8, cy = y * T + 8, lv = MAP.dun ? DUN[MAP.dun].lv(MAP.floor) : 2; delete O[k]; sfx('break'); fx.burst(cx, cy, ['#bbb', '#888'], 10); S.stats.rocks = (S.stats.rocks || 0) + 1;
  if (o.gem) { dropItem(cx, cy, o.ore, prof('gem2') && chance(.5) ? 2 : 1); gainXP('mining', 16 + lv * .7); } else if (o.ore) { dropItem(cx, cy, o.ore, (o.ore === 'coal' ? 1 : ri(1, 3)) + (prof('ore1') ? 1 : 0) + (chance(skb('mining') * .03) ? 1 : 0)); gainXP('mining', 7 + lv * .45); } else { dropItem(cx, cy, 'stone', ri(1, 3)); gainXP('mining', 2 + lv * .1); if (chance(.05)) dropItem(cx, cy, 'coal'); if (chance(.02 + skb('mining') * .001)) dropItem(cx, cy, 'mossy_geode'); if (chance(.012)) dropItem(cx, cy, pick(['river_quartz', 'beach_glass'])); }
  if (MAP.dun) { if (chance(.006)) dropItem(cx, cy, digArtifact(MAP.dun)); if (!MAP.found && (k === MAP.ladderRock || chance((prof('ladder') ? .07 : .035) + luck() * .002))) { MAP.found = 1; O[k] = { t: 'ladder' }; toast('A ladder down!', 'miners_lamp'); sfx('secret'); } }
}
const digArtifact = z => { const a = Object.values(ARTIFACTS).filter(a => a.zone === z); if (!a.length) return 'clay'; a.sort((p, q) => (S.found[p.id] || 0) - (S.found[q.id] || 0)); return chance(.6) ? a[Math.floor(Math.random() * Math.ceil(a.length / 2))].id : pick(a).id; };
function digLoot(cx, cy) { const r = Math.random(), z = MAP.dun || MAP.id; gainXP('foraging', 8); if (r < .5) dropItem(cx, cy, digArtifact(z)); else if (r < .62) dropItem(cx, cy, 'scrap_map'); else if (r < .66) dropItem(cx, cy, 'sailors_map'); else if (r < .7) dropItem(cx, cy, pick(Object.keys(BOOKS).filter(b => BOOKS[b].tier === 1))); else if (r < .85) dropItem(cx, cy, 'clay', ri(3, 7)); else dropItem(cx, cy, pick(['worm_bait', 'river_quartz', 'beach_glass', 'cowrie_shell']), ri(1, 5)); }
function doHoe(it, tiles) {
  let any = 0; for (const [x, y] of tiles) { if (hitObj(x, y, 'hoe', 1)) { any = 1; continue; } if (S.hunt && S.hunt.map === MAP.id && dist(x, y, S.hunt.x, S.hunt.y) < 1.5) { foundTreasure(x, y); any = 1; continue; } if (!canTill(x, y)) continue; const k = K(x, y); if (MAP.farm || MAP.id === 'coral') { if (!soil()[k]) { soil()[k] = { g: 0, w: S.weather === 'rain' || S.weather === 'storm' ? (outdoor() ? 1 : 0) : 0 }; any = 1; } } else any = 1; fx.burst(x * T + 8, y * T + 10, ['#a86', '#864'], 3); if (chance(.025)) dropItem(x * T + 8, y * T + 8, 'clay'); if (S.hunt && S.hunt.map === MAP.id) { const d = dist(x, y, S.hunt.x, S.hunt.y); if (d < 14) fx.text(x * T + 8, y * T - 4, d < 3 ? 'Burning hot!' : d < 6 ? 'Hot' : d < 10 ? 'Warm' : 'Cool', d < 6 ? '#ff9a6a' : '#a8dcff'); } }
  sfx('dig'); if (any) useEnergy(toolCost('hoe', it.tier, 'farming') * (1 + tiles.length * .06)); return any;
}
function doCan(it, tiles) {
  const [fx0, fy0] = tiles[0]; if (MAP.at(fx0, fy0) === G.WATER || (MAP.blds.some(b => b.k === 'statue' && dist(fx0, fy0, b.x + 1, b.y) < 3))) { S.water = canMax(it.tier); sfx('splash'); toast('Watering can filled.', it.id); hudDirty = 1; return 1; }
  if (S.water <= 0 && !S.cheat.energy) { toast('The can is empty. Fill it at any water.', it.id); sfx('no'); return 0; }
  let n = 0; for (const [x, y] of tiles) { fx.water(x * T + 8, y * T + 8); const s = soil()[K(x, y)]; if (s && !s.w && S.water > 0) { s.w = 1; S.water--; n++; } } sfx('water'); useEnergy(toolCost('can', it.tier, 'farming') * (1 + tiles.length * .05)); hudDirty = 1; return 1;
}
const canMax = t => [40, 55, 75, 95, 120, 160, 240, 400, 900, 2500, 99999][t];
const needTool = (x, y) => { const o = objs()[K(x, y)]; if (o) { if (o.t === 'tree' || o.t === 'stump' || o.t === 'dead') return 'axe'; if (o.t === 'scrap') return 'pick'; if (o.t === 'sap') return 'axe'; if (o.t === 'rock' || o.t === 'pot') return 'pick'; if (o.t === 'weed') return 'sickle'; if (o.t === 'dig') return 'hoe'; } const s = soil()[K(x, y)]; if (s && s.c && !s.w && !isRipe(s)) return 'can'; return null; };
function target() { // tile being aimed at
  if (mouse.on && mouse.aim) { const mx = Math.floor(mouse.wx / T), my = Math.floor(mouse.wy / T), [px, py] = tileP(); if (Math.max(Math.abs(mx - px), Math.abs(my - py)) <= 1) return [mx, my]; }
  const [px, py] = tileP(), [dx, dy] = DV[P.dir]; return [px + dx, py + dy];
}
function primary(first) { // main action button
  if (uiOpen || warping || P.swing > 0 || actCd > 0) return; if (fishing) { if (first) fishPress(); return; }
  if (mouse.on && mouse.aim) { const dx = mouse.wx - P.x, dy = mouse.wy - (P.y - 8); if (Math.hypot(dx, dy) > 10) P.dir = Math.abs(dx) > Math.abs(dy) ? (dx > 0 ? 2 : 1) : (dy > 0 ? 0 : 3); }
  const it = heldItem(), foe = nearestFoe(it && it.cat === 'weapon' && it.wtype === 'sling' ? 110 : 40);
  if (foe && (OPT.smart || it && it.cat === 'weapon')) { const w = bestWeapon(); if (w) return attack(w, foe); }
  if (it && it.cat === 'weapon' && (MAP.dun || !OPT.smart)) { const [tx, ty] = target(), nt = needTool(tx, ty); if (!(OPT.smart && nt)) return attack(it, null); }
  const inf = interactInfo(); if (first && inf && inf.p) { inf.fn(); actCd = .22; return; } if (!first && inf && inf.rep) { inf.fn(); actCd = .16; return; }
  const [tx, ty] = target(); let tool = it && it.tool ? it : null;
  if (it && it.kind === 'fert') { if (applyFert(tx, ty)) actCd = .15; return; }
  if (it && (it.grows || it.sapling)) { const s = soil()[K(tx, ty)]; if ((it.sapling && first) || (s && !s.c)) { if (plant(tx, ty)) actCd = .12; else actCd = .5; return; } const [px, py] = tileP(), s2 = soil()[K(px, py)]; if (s2 && !s2.c && it.grows) { if (!objs()[K(px, py)] && plant(px, py)) actCd = .12; return; } }
  if (it && it.place) { if (first || it.kind === 'path' || it.art[0] === 'fence') { placeItem(tx, ty); actCd = .15; } return; }
  if (it && it.kind === 'bomb' && first) { useHeld(); shots.push({ bomb: 1, x: tx * T + 8, y: ty * T + 8, t: 0, r: { palm_bomb: 2, durian_bomb: 3.2, volcano_bomb: 5 }[it.id] * (prof('bomb') ? 1.6 : 1) }); actCd = .4; return; }
  if (OPT.smart) { const nt = needTool(tx, ty); if (nt && !(tool && tool.tool === nt)) { const b = bestTool(nt); if (b && !(tool && ['hoe', 'can'].includes(tool.tool) && nt === 'can')) tool = b; if (nt === 'sickle' && !b) tool = null; } else if (!nt && tool && tool.tool !== 'rod' && tool.tool !== 'net' && !['hoe', 'can'].includes(tool.tool) && MAP.at(tx, ty) === G.WATER) { /* keep the chosen tool */ } }
  if (!tool) { if (first && it) useFromBag(S.sel); return; }
  useTool(tool, tx, ty, first);
}
function useTool(tool, tx, ty, first) {
  const t = tool.tool;
  if (t === 'rod') { if (first) castRod(tool); return; }
  if (t === 'net') { swing(tool, .34); swingNet(tool); return; }
  if (S.energy <= -20 && !S.cheat.energy) return;
  if ((t === 'hoe' || t === 'can') && tool.tier > 0 && first && !needHit(t, tx, ty)) { P.charge = 0; P.chTool = tool; return; }
  if (t === 'hoe') { swing(tool, .32); doHoe(tool, [[tx, ty]]); return; } if (t === 'can') { swing(tool, .32); doCan(tool, [[tx, ty]]); return; }
  swing(tool, Math.max(.2, .34 - tool.tier * .018)); const sk = t === 'pick' ? 'mining' : 'foraging';
  if (t === 'sickle') { let c = 0; const r = tool.tier >= 7 ? tool.tier - 4 : tool.tier >= 3 ? 2 : 1; for (let a = -r; a <= r; a++) for (let b = -r; b <= r; b++) { const x = tx + a, y = ty + b; if ((objs()[K(x, y)] || {}).t === 'weed') { hitObj(x, y, 'sickle', 1); c++; } if (isRipe(soil()[K(x, y)])) { harvest(x, y); c++; } } if (!c) sfx('swish'); return; }
  const pow = 1 + tool.tier * .95 + skb(sk) * .06;
  if (tool.tier > 6) { const r = tool.tier - 6, m = r > 3 ? 6 : r, [ax, ay] = DV[P.dir]; let n = 0; for (let a = -m; a <= m; a++) for (let b = -m; b <= m; b++) { const x = tx + a + ax * (m - 1), y = ty + b + ay * (m - 1), o = objs()[K(x, y)]; if (o && (t === 'axe' ? ['tree', 'stump', 'sap', 'weed', 'dead'] : ['rock', 'pot', 'scrap']).includes(o.t) && hitObj(x, y, t, pow * (r + 1))) n++; } if (n) { useEnergy(toolCost(t, tool.tier, sk) * .7); shake = Math.max(shake, 3); return; } }
  if (hitObj(tx, ty, t, S.cheat.onehit ? 999 : pow)) useEnergy(toolCost(t, tool.tier, sk)); else { sfx('swish'); if (t === 'pick' && soil()[K(tx, ty)] && !soil()[K(tx, ty)].c) delete soil()[K(tx, ty)]; }
}
const needHit = (t, x, y) => t === 'can' ? MAP.at(x, y) === G.WATER : (objs()[K(x, y)] || {}).t === 'dig';
function releasePrimary() { if (P.charge < 0) return; const tool = P.chTool, lv = Math.min(tool.tier, Math.floor(P.charge / .28)); P.charge = -1; const [tx, ty] = target(), tl = areaTiles(lv, P.dir, tx, ty); swing(tool, .34); tool.tool === 'hoe' ? doHoe(tool, tl) : doCan(tool, tl); }
function applyFert(x, y) { const s = soil()[K(x, y)]; if (!s) { toast('Use fertilizer on tilled soil.', held().id); return false; } if (s.f) return false; s.f = held().id; useHeld(); sfx('plant'); return true; }
function placeItem(x, y) {
  const it = heldItem(), k = K(x, y); if (MAP.dun && !/torch|campfire/.test(it.id)) { toast('Not in here. The cave shifts overnight.', it.id); return; } const [px, py] = tileP(), path = it.kind === 'path';
  if (objs()[k] || (solid(x, y) || (x === px && y === py && !path)) || soil()[k] || (!MAP.indoor && MAP.exits.some(e => x >= e.x && x < e.x + e.w && y >= e.y && y < e.y + e.h))) { toast('No room there.', it.id); sfx('no'); return; } if (it.cat === 'furniture' && !MAP.indoor && MAP.id !== 'farm') { toast('Keep furniture at home.', it.id); return; }
  if (it.id === 'fish_trap' && ![[1, 0], [-1, 0], [0, 1], [0, -1]].some(([a, b]) => MAP.at(x + a, y + b) === G.WATER)) { toast('Set the trap right beside water.', it.id); return; }
  const o = { t: 'p', id: it.id }; if (it.kind === 'chest') o.inv = Array(36).fill(null); objs()[k] = o; startAuto(o); useHeld(); sfx('place'); refreshLights();
}
const machineSpeed = () => 1 - Math.min(.45, (S.perks.craft || 0) * .06 + (S.blds.some(b => b.k === 'shed') ? .15 : 0));
function startAuto(o) { if (o.id === 'beehive_box') o.job = { out: 'honey', n: 1, end: abs() + 3 * 1440 * machineSpeed() }; if (o.id === 'mushroom_log') o.job = { out: pick(['straw_mushroom', 'oyster_mushroom', 'wood_ear', 'termite_mushroom', 'red_cap']), n: ri(1, 3), end: abs() + 2 * 1440 * machineSpeed() }; }
function useMachine(o, x, y) {
  if (o.job) { if (abs() < o.job.end) { const m = o.job.end - abs(); toast(`${ITEMS[o.id].n}: ${m > 1440 ? Math.ceil(m / 1440) + ' days' : m > 60 ? Math.ceil(m / 60) + ' hours' : Math.ceil(m) + ' minutes'} left.`, o.id); return; }
    let { out, n, q } = o.job; if (out === '?trap') { const f = Object.values(FISH).filter(f => f.trap && f.loc === (MAP.fish || 'o')); out = f.length && !chance(.15) ? pick(f).id : pick(TRASH); n = prof('trap2') ? 2 : 1; gainXP('fishing', 12); } if (out === '?charm') { const r = Math.random(); const tier = r < .4 ? 1 : r < .7 ? 2 : r < .88 ? 3 : r < .97 ? 4 : 5; out = pick(Object.values(CHARMS).filter(c => c.tier === tier)).id; }
    if (out === 'honey') for (let a = -4; a <= 4; a++) for (let b = -4; b <= 4; b++) { const s = soil()[K(x + a, y + b)]; if (isRipe(s) && CROPS[s.c].kind === 'L') out = 'jungle_honey'; } give(out, n, q || 0); gainXP('farming', 5); delete o.job; startAuto(o); sfx('harvest'); return; }
  const h = held(); if (!h) { openMachine(o); return; } const r = process(o.id, h.id), c = chainWith(o.id, h.id); if (r && !c.length) loadMachine(o, S.sel, r); else if (!r && c.length === 1 && canChain(c[0])) loadChain(o, c[0]); else openMachine(o);
}
function loadChain(o, c) { if (!canChain(c)) { const [w, q] = c.need.find(([w, q]) => countAll(w) < q); toast(`Needs ${q} ${ingName(w)}.`, w[0] === '@' ? o.id : w); return false; } for (const [w, q] of c.need) takeAll(w, q); o.job = { out: c.out, n: c.n, q: 0, end: abs() + c.mins * machineSpeed() }; S.made = S.made || {}; S.made[c.out] = (S.made[c.out] || 0) + 1; gainXP({ rice_mill: 'farming', cheese_churn: 'farming', loom: 'farming', clay_oven: 'cooking', packing_table: 'cooking' }[o.id] || (CRAFTS[o.id].unlock.split(':')[0]), 6 + Math.min(40, ITEMS[c.out].p * .02)); sfx('place'); hudDirty = 1; return true; }
function loadMachine(o, slot, r) { const h = S.inv[slot]; if (h.n < r.use) { toast(`Needs ${r.use} ${ITEMS[h.id].n}.`, h.id); return false; } if (r.extra && countInv(r.extra) < 1) { toast(`Also needs 1 ${ITEMS[r.extra].n}.`, r.extra); return false; } const q = ITEMS[h.id].cat === 'gem' ? 0 : h.q || 0; if (r.extra) takeFrom(S.inv, r.extra, 1); h.n -= r.use; if (h.n <= 0) S.inv[slot] = null; o.job = { out: r.out, n: r.n, q: ITEMS[r.out] && ITEMS[r.out].cat === 'artisan' ? q : 0, end: abs() + r.mins * machineSpeed() }; sfx('place'); hudDirty = 1; return true; }
// ---------- interaction ----------
const NAMEACT = { house: 'Enter', greenhouse: 'Enter', store: 'Shop', clinic: 'Clinic', museum: 'Museum', cafe: 'Warung', smith: 'Forge', carpenter: 'Carpenter', dewi: 'Hats', hall: 'Hall', home1: 'Knock', home2: 'Knock', home3: 'Knock', home4: 'Knock', statue: 'Wish', board: 'Read', trishaw: 'Ride', fishshop: 'Shop', lighthouse: 'Look', boat: 'Sail', temple: 'Enter', hut: 'Visit', caves: 'Enter', lodge: 'Lodge', cshop: 'Trade', eshop: 'Trade', volcano: 'Enter', altar: 'Touch', bed: 'Sleep', kitchen: 'Cook', calendar: 'Tides' };
function interactInfo() {
  if (uiOpen || !MAP) return null; const [tx, ty] = target(), [px, py] = tileP(), O = objs();
  const n = nearNPC(); if (n) return { label: 'Talk', p: 1, fn: () => talkTo(n.id) };
  for (const a of animals) if (dist(a.x, a.y, P.x + DV[P.dir][0] * 10, P.y + DV[P.dir][1] * 10) < 15 && (!a.d.pet || a.d.prod)) return { label: a.d.prod ? 'Collect' : 'Pet', p: 1, fn: () => petAnimal(a) };
  if (petObj && S.petDay !== S.days && dist(petObj.x, petObj.y, P.x, P.y) < 20) return { label: 'Pet', p: 1, fn: () => { S.petDay = S.days; S.petLove = Math.min(1000, S.petLove + 12); sfx('pet'); fx.text(petObj.x, petObj.y - 16, '♥', '#ff7a9a'); if (S.petLove > 200 && chance(.12)) give(pick(['worm_bait', 'cowrie_shell', 'scrap_map', 'beach_glass', 'egg'])); } };
  for (const [x, y] of [[tx, ty], [px, py], [px + DV[P.dir][0] * 0, py - 1]]) {
    const b = MAP.blds.find(b => x >= b.x && x < b.x + b.w && y <= b.y && y > b.y - b.d); if (b && (b.door === undefined || Math.abs(x - b.x - b.door) <= (b.big ? 1 : 0))) return { label: NAMEACT[b.act] || 'Look', p: 1, fn: () => buildingAct(b.act) };
    if (MAP.id === 'farm') { const fb = farmBld(x, y); if (fb) return { label: 'Open', p: 1, fn: () => openBuilding(fb) }; if (x >= 17 && x <= 18 && y === 11) return { label: 'Ship', p: 1, fn: () => openShipping() }; if (x === 8 && y === 12) return { label: 'Mail', p: 1, fn: openMail }; }
    const o = O[K(x, y)], s = soil()[K(x, y)];
    if (isRipe(s)) return { label: 'Harvest', p: 1, rep: 1, fn: () => harvest(x, y) }; if (!o) continue;
    if (o.t === 'forage') return { label: 'Pick up', p: 1, rep: 1, fn: () => pickForage(x, y, o) }; if (o.t === 'spark') return { label: 'Reach in', p: 1, fn: () => { delete O[K(x, y)]; give('sea_pearl_shard'); sfx('secret'); fx.burst(x * T + 8, y * T + 8, ['#9ef', '#fff'], 16, 2); } };
    if (o.t === 'ladder') return { label: 'Descend', p: 1, fn: () => { const d = MAP.dun, f = MAP.floor; if (f >= DUN[d].floors) { toast('This is the very bottom. You did it.', 'crown_of_the_island'); return; } fade(() => enterFloor(d, f + 1)); } }; if (o.t === 'ladderup') return { label: 'Leave', p: 1, fn: () => confirmBox('Climb back to the surface?', 'Climb out', () => fade(leaveDungeon)) };
    if (o.t === 'dchest') return { label: 'Open', p: 1, fn: () => { delete O[K(x, y)]; openLoot(o.tier, x * T + 8, y * T + 8); } }; if (o.t === 'bush' && o.sk !== S.days) return { label: 'Shake', p: 1, fn: () => { o.sk = S.days; o.sh = 10; sfx('cut'); fx.burst(x * T + 8, y * T + 4, ['#4a4', '#6c5'], 8); gainXP('foraging', 2); if (chance(.45 + luck() * .02)) dropItem(x * T + 8, y * T + 10, pick({ jungle: ['wild_raspberry', 'jungle_vine'], mountain: ['wild_raspberry', 'highland_blueberry'], mangrove: ['mangrove_apple'], coral: ['sea_grapes'], mist: ['cloudberry'] }[MAP.id] || ['wild_pegaga', 'cherry_tomato', 'mangrove_apple'])); else spawnBug(x * T + 8, y * T); } };
    if (o.t === 'ftree' && o.fr > 0) return { label: 'Pick fruit', p: 1, fn: () => { const q = Math.min(3, Math.floor(o.g / 60)); for (let i = 0; i < o.fr; i++) give(o.id, 1, q); o.fr = 0; o.sh = 8; sfx('harvest'); gainXP('foraging', 14); } };
    if (o.t === 'p') { const it = ITEMS[o.id]; if (it.kind === 'chest') return { label: 'Open', p: 1, fn: () => openChest(o) }; if (it.kind === 'machine') return { label: o.job ? (abs() >= o.job.end ? 'Collect' : 'Check') : 'Load', p: 1, rep: o.job && abs() >= o.job.end, fn: () => useMachine(o, x, y) }; if (it.kind === 'kitchen') return { label: 'Cook', p: 1, fn: openCooking }; if (it.kind === 'ship') return { label: 'Ship', p: 1, fn: openShipping }; }
  }
  return null;
}
function pickForage(x, y, o) { delete objs()[K(x, y)]; sfx('pop'); if (o.id === 'message_in_a_bottle') { give(o.id); return; } const lv = skb('foraging'), q = prof('natur') ? 2 : chance(lv * .02) ? 2 : chance(lv * .04) ? 1 : 0; give(o.id, prof('gather') && chance(.25) ? 2 : 1, q); gainXP('foraging', 9 + ITEMS[o.id].p * .05); S.stats.forage = (S.stats.forage || 0) + 1; }
function buildingAct(a) {
  const hr = S.time / 60, shop = ['store', 'smith', 'carpenter', 'dewi', 'cafe', 'fishshop', 'lodge', 'clinic', 'museum'].includes(a); if (shop && (hr < 8 || hr >= (a === 'cafe' ? 23 : 20))) { toast(`Closed. Open 8 am to ${a === 'cafe' ? '11 pm' : '8 pm'}.`, 'lucky_coin'); sfx('no'); return; }
  switch (a) {
    case 'house': fade(() => { getHouse(); enterMap('house', ...getMap('house').door, 3); }); sfx('door'); break;
    case 'greenhouse': S.flags.greenhouse ? fade(() => enterMap('greenhouse', 10, 15, 3)) : toast('Broken panes and brave weeds. The lighthouse kitchen wing holds the repair plans.', 'greenhouse'); break;
    case 'bed': confirmBox(S.time < 1080 ? 'It is still early. Sleep until tomorrow?' : 'Go to sleep?', 'Sleep', () => sleep()); break;
    case 'kitchen': openCooking(); break; case 'calendar': openTide(); break; case 'board': openBoard(); break; case 'museum': openMuseum(); break; case 'lighthouse': S.flags.sawLight = 1; openRestore(); break; case 'hut': openPearls(); break; case 'hall': openHall(); break;
    case 'trishaw': openTrishaw(); break; case 'boat': openBoat(); break; case 'caves': case 'temple': case 'volcano': openElevator(a); break;
    case 'altar': if (!S.flags.altar) { S.flags.altar = 1; give('sea_pearl_shard', 8); toast('The altar hums. Something old is pleased.', 'spirit_lotus'); sfx('secret'); } else toast('The stone is warm, as if someone just left.'); break;
    case 'statue': if (S.wish !== S.days) { S.wish = S.days; const n = pick([0, 1, 2]); S.dayLuck = (S.dayLuck || 0) + (n === 2 ? 1 : 0); toast(['The naga keeps her secrets.', 'A coin glints below the water. Not yours.', 'You feel a little luckier today.'][n], 'golden_lotus'); } else toast('One wish a day is polite.'); break;
    case 'home1': case 'home2': case 'home3': case 'home4': toast(pick(['Nobody answers, but something smells delicious.', 'You hear a radio and some confident singing.', 'A cat watches you from the window. It is not impressed.', 'A note says: at the beach, come find us.'])); break;
    default: openShop(a);
  }
}
const getHouse = () => { delete MAPS.house; Object.keys(gcache).filter(k => k.startsWith('house')).forEach(k => delete gcache[k]); for (const k of Object.keys(sprCache)) if (/^bld(bed|home)/.test(k)) delete sprCache[k]; return getMap('house'); };
// ---------- loot ----------
function chestLoot(tier) {
  const L = [], add = (id, n = 1) => ITEMS[id] && L.push([id, n]), g = tier + (S.perks.treasure || 0) * .3 + luck() * .05, r = Math.random; L.gold = Math.round((80 + rnd(120)) * Math.pow(2.1, tier));
  const rolls = 2 + (chance(.4 + g * .05) ? 1 : 0); for (let i = 0; i < rolls; i++) {
    const k = Math.random(); if (k < .16) { const w = Object.values(WEAPONS).filter(w => w.s !== 'b' && w.tier <= tier + 2 && w.tier >= tier); if (w.length) add(pick(w).id); } else if (k < .3) { const c = Object.values(CHARMS).filter(c => c.tier <= Math.min(5, tier + (chance(.2) ? 1 : 0)) && c.tier >= tier - 1); if (c.length) add(pick(c).id); } else if (k < .38) add(pick(Object.values(BOOTS).filter(b => b.tier <= tier && b.tier >= tier - 1)).id); else if (k < .5) { const gs = Object.values(GEMS).filter(q => q.pw <= tier * 18 + 14 && q.pw >= tier * 14 - 6); if (gs.length) add(pick(gs).id, ri(1, 2)); } else if (k < .58) add(pick(Object.values(BOOKS).filter(b => b.tier <= 1 + tier / 2)).id); else if (k < .68) add(['scrap_map', 'sailors_map', 'smugglers_map', 'royal_map', 'naga_map'][Math.min(4, Math.floor(tier * .8 + r() * .9))]); else if (k < .75) add(pick(Object.values(CROPS).filter(c => tier >= 3 ? c.src === 'x' : c.src === (tier >= 1 ? 'c' : 's'))).seed, tier >= 3 ? 1 : ri(2, 5)); else if (k < .82) add('sealed_chest'); else if (k < .87) add('sea_pearl_shard'); else if (k < .94) add(pick(Object.keys(ARTIFACTS))); else add(['jungle_antidote', 'jamu_tonic', 'jamu_tonic', 'royal_jamu', 'royal_jamu', 'royal_jamu'][tier] || 'jamu_tonic', ri(1, 3));
  } return L;
}
function openLoot(tier, x, y) { sfx('chest'); const L = chestLoot(tier); earn(L.gold); fx.text(x, y - 14, `+${fmt(L.gold)}`, '#ffd75a'); fx.burst(x, y, ['#fd6', '#fff', '#fa4'], 20, 2.4); for (const [id, n] of L) give(id, n); showLoot('Treasure!', L); }
function startHunt(tier) {
  const pool = [['farm', 'village', 'beach'], ['beach', 'jungle', 'mountain'], ['jungle', 'mountain', 'mangrove'], S.seen.coral ? ['coral', 'mangrove', 'jungle'] : ['mangrove', 'jungle', 'mountain'], ['ember', 'mist', 'coral'].filter(m => S.seen[m]).concat(['jungle', 'mangrove'])][tier], id = pick(pool), m = getMap(id), o = objsOf(id);
  for (let i = 0; i < 900; i++) { const x = ri(4, m.w - 5), y = ri(5, m.h - 5); if (free(m, o, x, y) && TILLABLE.has(m.at(x, y)) && reachable(m, x, y)) { S.hunt = { map: id, x, y, tier }; return true; } } return false;
}
function reachable(m, x, y) { const e = m.exits[0], g = e ? [e.x + (e.w > 1 ? 1 : 0), e.y + (e.h > 1 ? 1 : 0)] : [30, 40]; const q = [[x, y]], s = new Set([K(x, y)]); for (let i = 0; i < q.length && i < 6000; i++) { const [a, b] = q[i]; if (Math.abs(a - g[0]) + Math.abs(b - g[1]) < 3) return true; for (const [c, d] of DV) { const X = a + c, Y = b + d, k = K(X, Y); if (!s.has(k) && !SOLIDG.has(m.at(X, Y)) && !m.solidSet.has(k)) { s.add(k); q.push([X, Y]); } } } return false; }
function foundTreasure(x, y) { const t = S.hunt.tier; S.hunt = null; S.stats.treasure = (S.stats.treasure || 0) + 1; shake = 8; gainXP('foraging', 60 * (t + 1)); openLoot(Math.min(5, t + 1), x * T + 8, y * T + 8); if (chance(.5)) give('sea_pearl_shard'); }
// ---------- bag actions ----------
function useFromBag(i) {
  const s = S.inv[i]; if (!s) return; const it = ITEMS[s.id];
  if (it.cat === 'hat') return equip(i, 'hat'); if (it.cat === 'boots') return equip(i, 'boots'); if (it.cat === 'charm') return equip(i, !S.equip.charm1 ? 'charm1' : !S.equip.charm2 ? 'charm2' : 'charm1');
  if (it.cat === 'book') { take1(i); gainXP(it.skill, it.xp); toast(`You learn something about ${SKILLS[it.skill].toLowerCase()}.`, it.id); return; }
  if (it.map !== undefined && it.cat === 'treasure') { if (S.hunt) { openHunt(); return; } if (startHunt(it.map)) { take1(i); openHunt(); } return; }
  if (it.bottle) { take1(i); const m = pick(BOTTLES); infoBox('Message in a bottle', m); if (chance(.55)) give('scrap_map'); else if (chance(.5)) give(pick(Object.values(BOOKS).filter(b => b.tier === 1)).id); else give('white_pearl'); return; }
  if (it.kind === 'totem') { if (MAP.dun === undefined || MAP.dun) { /* totems work anywhere */ } if (it.id === 'rain_totem') { S.tomorrow = 'rain'; toast('Clouds gather for tomorrow.', it.id); } else { const d = { home_totem: ['farm', 12, 13], sea_totem: ['beach', 41, 11], hill_totem: ['mountain', 29, 24] }[it.id]; fade(() => enterMap(...d, 0)); } take1(i); sfx('secret'); return; }
  if (it.ride) { if (!outdoor()) { toast('She will not fit indoors.', it.id); return; } P.ride = P.ride ? 0 : 1; sfx('bell'); return; }
  if (it.id === 'shell_pendant') { toast('Hand it to someone with 10 hearts.', it.id); return; } if (it.geode !== undefined) { toast('Mei Lin can open this at the forge.', it.id); return; }
  if (it.e || it.heal) { confirmBox(`Eat ${it.n}?`, 'Eat', () => eat(i)); return; }
}
function take1(i) { S.inv[i].n--; if (!S.inv[i].n) S.inv[i] = null; hudDirty = 1; }
function equip(i, slot) { const s = S.inv[i], old = S.equip[slot]; S.equip[slot] = s.id; S.inv[i] = old ? { id: old, n: 1, q: 0 } : null; dirtyEff(); sfx('place'); hudDirty = 1; lookKey(); }
function unequip(slot) { const id = S.equip[slot]; if (!id) return; if (addTo(S.inv, id, 1) === 0) { S.equip[slot] = null; dirtyEff(); lookKey(); hudDirty = 1; } else toast('Your bag is full.'); }
// ---------- fishing ----------
function castRod(tool) {
  const [dx, dy] = DV[P.dir], [px, py] = tileP(); let spot = null; for (let i = 1; i <= 5; i++) { const t = MAP.at(px + dx * i, py + dy * i); if (t === G.WATER || (t === G.LAVA && MAP.dun)) { spot = [px + dx * i, py + dy * i]; if (i >= 2 + Math.min(2, tool.tier >> 1)) break; } }
  if (!spot) { toast('Face some water to cast.', tool.id); return; } if (!useEnergy(toolCost('rod', tool.tier, 'fishing'))) return;
  const bait = S.inv.find(s => s && ITEMS[s.id].kind === 'bait'), tackle = S.inv.find(s => s && ITEMS[s.id].kind === 'tackle'); let bt = 1; if (bait) { bt = { worm_bait: 2, shrimp_bait: 3, glow_bait: 2.5 }[bait.id] || 1; fishing_bait = bait.id; bait.n--; if (!bait.n) S.inv[S.inv.indexOf(bait)] = null; } else fishing_bait = null;
  const bub = bubble && dist(spot[0] * T + 8, spot[1] * T + 8, bubble.x, bubble.y) < 28; swing(tool, .4); sfx('cast'); fishing = { st: 'wait', x: spot[0] * T + 8, y: spot[1] * T + 8, t: rnd(2.5, 9) / bt / (1 + Math.max(0, tool.tier - 6) * .5) * (prof('bite') ? .7 : 1) * (bub ? .4 : 1) * (1 - Math.min(.4, skb('fishing') * .015)), tool, tackle: tackle && tackle.id, bub }; hudDirty = 1;
}
let fishing_bait = null;
function pickFish(bub) {
  const loc = MAP.id === 'farm' ? 'r' : MAP.fish, night = S.time >= 1110, sc = SCODE[S.season], sk = skb('fishing'), pool = Object.values(FISH).filter(f => f.loc === loc && f.seas.includes(sc) && (f.time === 'a' || (f.time === 'n') === night) && f.diff <= 4 + sk * .9 + (f.legend ? 4 : 1));
  if (chance(.1 - sk * .005) && !bub) return pick(TRASH); if (!pool.length) return pick(TRASH); const rare = 1 + sk * .05 + luck() * .05 + (fishing_bait === 'glow_bait' ? .8 : 0) + (prof('rarefish') ? .5 : 0);
  const w = pool.map(f => f.legend ? (S.found[f.id] ? .004 : .025 * rare) : Math.pow(1 / (f.diff + .5), 1.15 / rare)); let r = Math.random() * w.reduce((a, b) => a + b, 0); for (let i = 0; i < pool.length; i++) if ((r -= w[i]) <= 0) return pool[i].id; return pool[0].id;
}
function fishPress() { if (fishing.st === 'bite') { const id = pickFish(fishing.bub); if (ITEMS[id].cat === 'trash') { give(id); gainXP('fishing', 3); fishing = null; sfx('splash'); return; } if (S.cheat.fish) { caughtFish(id, true); return; } const f = fishing; startReel(id, f); } else if (fishing.st === 'wait') { fishing = null; sfx('swish'); } }
function caughtFish(id, perfect, treasure) { const f = FISH[id], sk = skb('fishing'); fishing = null; const q = perfect && chance(.4 + sk * .03) ? 3 : chance(sk * .05) ? 2 : chance(.2 + sk * .05) ? 1 : 0; give(id, 1, q); S.stats.fish = (S.stats.fish || 0) + 1; gainXP('fishing', Math.round((8 + f.diff * 7) * (perfect ? 1.6 : 1))); sfx('catch'); if (id === 'sea_turtle_friend') toast('It winks and swims off. You keep a photo.', id); if (f.legend) { toast('LEGENDARY! ' + ITEMS[id].n, id); S.pearls += 2; shake = 10; } if (treasure) openLoot(clamp(Math.floor(sk / 5 + (S.map === 'mist' ? 2 : 0) + rnd(1)), 0, 4), P.x, P.y - 10); hudDirty = 1; }
function spawnBubble() { for (let i = 0; i < 200; i++) { const x = ri(2, MAP.w - 3), y = ri(2, MAP.h - 3); if (MAP.at(x, y) === G.WATER && [[2, 0], [-2, 0], [0, 2], [0, -2], [3, 0], [0, -3]].some(([a, b]) => { const t = MAP.at(x + a, y + b); return t && !SOLIDG.has(t); })) { bubble = { x: x * T + 8, y: y * T + 8, t: rnd(40, 90) }; return; } } }
// ---------- bugs ----------
function spawnBug(x, y) { const night = S.time >= 1110, sc = SCODE[S.season], pool = Object.values(BUGS).filter(b => b.map === MAP.id && b.seas.includes(sc) && (b.time === 'a' || (b.time === 'n') === night)); if (!pool.length || bugs.length > 9 || S.weather === 'storm') return; const w = pool.map(b => 1 / Math.sqrt(ITEMS[b.id].p) * (1 + luck() * .02)); let r = Math.random() * w.reduce((a, b) => a + b, 0), b = pool[0]; for (let i = 0; i < pool.length; i++) if ((r -= w[i]) <= 0) { b = pool[i]; break; } if (x === undefined) for (let i = 0; i < 30; i++) { x = rnd(3, MAP.w - 3) * T; y = rnd(4, MAP.h - 3) * T; if (!solid(x / T | 0, y / T | 0) && dist(x, y, P.x, P.y) > 90) break; } bugs.push({ b, x, y, vx: 0, vy: 0, t: rnd(100), z: /butterfly|moth|dragonfly|bee|firefly/.test(b.type) ? 10 : 0, life: rnd(60, 160) }); }
function swingNet(tool) { const [dx, dy] = DV[P.dir], cx = P.x + dx * 16, cy = P.y - 6 + dy * 16; let n = 0; bugs = bugs.filter(b => { if (dist(b.x, b.y - b.z, cx, cy) < 17 + tool.tier * 2.5 + Math.max(0, tool.tier - 6) * 22) { n++; give(b.b.id); gainXP('foraging', 10 + ITEMS[b.b.id].p * .08); S.stats.bugs = (S.stats.bugs || 0) + 1; return false; } return true; }); sfx(n ? 'catch' : 'swish'); useEnergy(n ? 1 : .5); }
// ---------- combat ----------
function nearestFoe(r) { let b = null, bd = r; for (const m of monsters) { if (m.type === 'mimic' && !m.awake) continue; const d = dist(m.x, m.y, P.x, P.y) - (m.boss ? 14 : 0); if (d < bd) { bd = d; b = m; } } return b; }
function attack(w, foe) {
  const it = w, ty = it.wtype; if (foe) { const dx = foe.x - P.x, dy = foe.y - P.y; P.dir = Math.abs(dx) > Math.abs(dy) ? (dx > 0 ? 2 : 1) : (dy > 0 ? 0 : 3); }
  const dur = { sword: .36, dagger: .2, spear: .38, sling: .42, hammer: .68 }[ty] / (1 + ef('spd') * .004); swing(it, dur); sfx(ty === 'sling' ? 'shot' : 'swing'); const [dx, dy] = DV[P.dir];
  if (ty === 'sling') { const a = foe ? Math.atan2(foe.y - 6 - P.y + 8, foe.x - P.x) : Math.atan2(dy, dx); shots.push({ x: P.x, y: P.y - 8, vx: Math.cos(a) * 4, vy: Math.sin(a) * 4, t: 0, w: it, c: '#fff2c0' }); return; }
  const reach = { sword: 24, dagger: 18, spear: 34, hammer: 26 }[ty], wid = { sword: 20, dagger: 13, spear: 11, hammer: 22 }[ty]; const [tx, tyy] = target(); if ((objs()[K(tx, tyy)] || {}).t === 'pot' || (objs()[K(tx, tyy)] || {}).t === 'weed') hitObj(tx, tyy, 'weapon', 9);
  for (const m of monsters.slice()) { const rx = m.x - P.x, ry = m.y - P.y, f = rx * dx + ry * dy, s = Math.abs(rx * dy - ry * dx), b = m.boss ? 16 : 5; if (f > -8 && f < reach + b && s < wid + b) hurtFoe(m, it); }
}
function hurtFoe(m, w, mult = 1) {
  m.awake = 1; let d = w.dmg * mult * (1 + ef('atk') / 100 + lvl('combat') * .03) * rnd(.85, 1.15), crit = chance((w.wtype === 'dagger' ? .16 : .05) + ef('crit') / 100 + luck() * .004); if (crit) d *= 2.2; if (S.cheat.onehit) d = 1e9; d = Math.round(d); m.hp -= d; m.hurt = 10; const a = Math.atan2(m.y - P.y, m.x - P.x), kb = (w.wtype === 'hammer' ? 4.4 : 2.4) * (m.boss ? .15 : m.type === 'golem' ? .4 : 1); m.vx = Math.cos(a) * kb; m.vy = Math.sin(a) * kb; fx.text(m.x, m.y - 18, d > 1e6 ? 'POW' : String(d), crit ? '#ffb03a' : '#fff'); fx.burst(m.x, m.y - 8, '#' + (m.c1.length === 3 ? [...m.c1].map(c => c + c).join('') : m.c1), 5); sfx(crit ? 'crit' : 'hit'); if (m.hp <= 0) killFoe(m);
}
function killFoe(m) {
  if (m.dead) return; m.dead = 1; monsters = monsters.filter(q => q !== m); sfx('kill'); fx.burst(m.x, m.y - 6, ['#fff', '#ddd', '#' + (m.c1.length === 3 ? [...m.c1].map(c => c + c).join('') : m.c1)], 16, 2); S.stats.kills = (S.stats.kills || 0) + 1; gainXP('combat', m.xp); if (prof('vamp')) heal(3 + m.lv * .1, 0); const x2 = prof('drops2') ? 2 : 1;
  if (scramble) return; if (m.boss) { const key = MAP.dun + MAP.floor, first = !S.bosses[key]; S.bosses[key] = 1; S.bossDay = S.days + key; dropItem(m.x, m.y, m.drop); openLoot(clamp(2 + Math.floor(m.lv / 28), 2, 5), m.x, m.y); if (first) { S.pearls += 3; toast('The sea rewards you with 3 Sea Pearls.', 'white_pearl'); if (MAP.floor === DUN[MAP.dun].floors) give(pick(Object.values(WEAPONS).filter(w => w.s === 'b' && !S.found[w.id]).concat(Object.values(WEAPONS).filter(w => w.s === 'b'))).id); } else if (MAP.floor === DUN[MAP.dun].floors && chance(.4)) give(pick(Object.values(WEAPONS).filter(w => w.s === 'b')).id); if (MAP.floor < DUN[MAP.dun].floors) MAP.objs[K(MAP.w >> 1, MAP.h >> 1)] = { t: 'ladder' }; shake = 16; return; }
  if (chance(.42 * x2)) dropItem(m.x, m.y, m.drop, chance(.3) ? 2 : 1); if (chance(.5)) { const g = Math.round(3 + m.lv * rnd(.8, 1.6)); earn(g); fx.text(m.x, m.y - 26, '+' + g, '#ffd75a'); } if (chance(.05 * x2)) dropItem(m.x, m.y, pick(['jungle_antidote', 'palm_bomb', 'coal', 'worm_bait'])); if (chance(.012 * x2 + luck() * .001)) dropItem(m.x, m.y, 'sealed_chest'); if (chance(.008 * x2)) dropItem(m.x, m.y, digArtifact(MAP.dun)); if (chance(.006 * x2)) dropItem(m.x, m.y, 'sea_pearl_shard');
  if (MAP.dun && !monsters.length && !MAP.found) { MAP.found = 1; const s = MAP.open.find(p => !MAP.objs[K(...p)] && dist(p[0], p[1], P.x / T, P.y / T) < 6) || MAP.open.find(p => !MAP.objs[K(...p)]); if (s) { MAP.objs[K(...s)] = { t: 'ladder' }; toast('The floor is quiet. A ladder appears.', 'miners_lamp'); } }
}
function hurtPlayer(d, sx, sy) {
  if (P.inv > 0 || S.cheat.god || uiOpen || warping) return; d = Math.max(1, Math.round(d - ef('def') * .9)); S.hp -= d; P.inv = 1; const a = Math.atan2(P.y - sy, P.x - sx); P.kx = Math.cos(a) * 3; P.ky = Math.sin(a) * 3; fx.text(P.x, P.y - 26, '-' + d, '#ff7a6a'); sfx('hurt'); shake = 5; hudDirty = 1;
  if (S.hp <= 0) { if (S.perks.second && S.second !== S.days) { S.second = S.days; S.hp = maxHP() * .5; P.inv = 2; toast('Second Wind!', 'phoenix_plume'); fx.burst(P.x, P.y - 8, ['#fd6', '#f84'], 24, 3); return; } knockOut('You were knocked out. Someone kind carried you home.'); }
}
function knockOut(msg) { if (S.ko) return; S.ko = 1; const lost = Math.min(KO.max, Math.floor(Math.max(0, S.gold - KO.safe) * KO.share)); S.gold -= lost; fishing = null; sfx('ko'); sleep(`${msg}${lost ? ` You lost ${fmt(lost)} coins on the way.` : ''}`, .6); }
function boom(s) { shake = 14; sfx('boom'); fx.burst(s.x, s.y, ['#fd6', '#f84', '#fff', '#666'], 40, 3.4); const tx = s.x / T | 0, ty = s.y / T | 0, r = Math.ceil(s.r); for (let a = -r; a <= r; a++) for (let b = -r; b <= r; b++) if (Math.hypot(a, b) <= s.r) { const o = objs()[K(tx + a, ty + b)]; if (o && (o.t === 'rock')) breakRock(tx + a, ty + b, o); else if (o && ['weed', 'pot'].includes(o.t)) hitObj(tx + a, ty + b, 'pick', 9); else if (o && ['tree', 'stump'].includes(o.t)) hitObj(tx + a, ty + b, 'axe', 99); } for (const m of monsters.slice()) if (dist(m.x, m.y, s.x, s.y) < s.r * T + 6) hurtFoe(m, { dmg: 25 + (MAP.dun ? DUN[MAP.dun].lv(MAP.floor) * 2.4 : 0), wtype: 'bomb' }); if (dist(P.x, P.y, s.x, s.y) < s.r * T * .7) hurtPlayer(14 + ef('def'), s.x, s.y); }
// ---------- villagers ----------
function npcPlan(id) { // where should this villager be now
  const n = NPCS[id], h = S.time / 60, wd = S.days % 7; const f = festToday(); if (f && h >= 9 && h < 23) { const i = Object.keys(NPCS).indexOf(id), a = i / 19 * TAU; return ['village', Math.round(37 + Math.cos(a) * 7.6), Math.round(25 + Math.sin(a) * 4)]; }
  if (id === 'teo') return TEO_DAYS.includes(wd) && h >= 8 && h < 21 ? ['village', 45, 24] : null; if (S.spouse === id) return h >= 7 && h < 13 ? ['farm', 13, 15] : h < 19 && h >= 13 ? n.s[Math.max(0, n.s.findIndex(s => s[2]))].slice(1) : h >= 19 || h < 7 ? ['house', 5, 7] : null;
  let cur = null; for (const s of n.s) if (h >= s[0]) cur = s; if (!cur || cur[1] === 'home') return null; if (cur[1] === 'cafe') return h < 21 ? ['village', 48, 18] : null; return cur.slice(1);
}
function spawnNPCs() { npcs = []; if (MAP.dun) return; for (const id in NPCS) { const p = npcPlan(id); if (p && p[0] === MAP.id) { const s = openNear(p[1], p[2]); npcs.push({ id, x: s[0] * T + 8, y: s[1] * T + 12, dir: 0, fr: 0, ft: 0, tx: s[0], ty: s[1], path: null, w: 0 }); } } }
function openNear(x, y) { for (let r = 0; r < 6; r++) for (let a = -r; a <= r; a++) for (let b = -r; b <= r; b++) if (Math.max(Math.abs(a), Math.abs(b)) === r && !solid(x + a, y + b)) return [x + a, y + b]; return [x, y]; }
function findPath(sx, sy, gx, gy) { const q = [[sx, sy]], from = new Map([[K(sx, sy), null]]); for (let i = 0; i < q.length && i < 5000; i++) { const [a, b] = q[i]; if (a === gx && b === gy) { const p = []; let k = K(a, b); while (k) { p.push(unK(k)); k = from.get(k); } return p.reverse(); } for (const [c, d] of DV) { const X = a + c, Y = b + d, k = K(X, Y); if (!from.has(k) && !solid(X, Y)) { from.set(k, K(a, b)); q.push([X, Y]); } } } return null; }
function updateNPCs(dt) {
  npcTick -= dt; if (npcTick <= 0) { npcTick = 1.5; for (const id in NPCS) { const p = npcPlan(id), n = npcs.find(q => q.id === id); if (p && p[0] === MAP.id) { if (!n) { const door = NPCS[id].home, from = door && (door[2] || 'village') === MAP.id ? door : [p[1], p[2]], s = openNear(from[0], from[1]); npcs.push({ id, x: s[0] * T + 8, y: s[1] * T + 12, dir: 0, fr: 0, ft: 0, tx: p[1], ty: p[2], path: null, w: 0 }); } else if (n.gx !== p[1] || n.gy !== p[2]) { n.gx = p[1]; n.gy = p[2]; const g = openNear(p[1], p[2]); n.path = findPath(n.x / T | 0, (n.y - 2) / T | 0, g[0], g[1]); n.leave = 0; } } else if (n && !n.leave) { const d = NPCS[id].home, g = (d[2] || 'village') === MAP.id ? openNear(d[0], d[1]) : MAP.exits.length ? openNear(MAP.exits[0].x + (MAP.exits[0].w > 1 ? 1 : 0), MAP.exits[0].y + (MAP.exits[0].h > 1 ? 1 : 0)) : null; n.leave = 1; n.gx = -1; n.path = g ? findPath(n.x / T | 0, (n.y - 2) / T | 0, g[0], g[1]) : null; } } npcs = npcs.filter(n => !(n.leave && (!n.path || !n.path.length))); }
  for (const n of npcs) { if (n.stop > 0) { n.stop -= dt; n.fr = 0; continue; } if (n.path && n.path.length) { const [gx, gy] = n.path[0], dx = gx * T + 8 - n.x, dy = gy * T + 12 - n.y, d = Math.hypot(dx, dy), sp = .62 * dt * 60; if (d < sp + .5) { n.x = gx * T + 8; n.y = gy * T + 12; n.path.shift(); } else { n.x += dx / d * sp; n.y += dy / d * sp; n.dir = Math.abs(dx) > Math.abs(dy) ? (dx > 0 ? 2 : 1) : (dy > 0 ? 0 : 3); } n.ft += dt; if (n.ft > .16) { n.ft = 0; n.fr = (n.fr + 1) % 4; } } else { n.fr = 0; n.w -= dt; if (n.w < 0) { n.w = rnd(2, 6); n.dir = chance(.6) ? 0 : ri(1, 2); } } }
}
let npcTick = 0;
const nearNPC = () => { let b = null, bd = 22; const fx0 = P.x + DV[P.dir][0] * 8, fy0 = P.y + DV[P.dir][1] * 8; for (const n of npcs) { const d = dist(n.x, n.y, fx0, fy0); if (d < bd) { bd = d; b = n; } } return b; };
// ---------- animals ----------
function spawnAnimals() { animals = []; petObj = null; if (MAP.id === 'house' || MAP.id === 'farm') { const s = MAP.id === 'house' ? [8, 7] : [15, 14]; petObj = { x: s[0] * T, y: s[1] * T, dir: 1, t: 0, gx: null }; } if (MAP.id !== 'farm') return; for (const b of S.blds) for (const d of b.an || []) { const x = b.x + ri(0, BUILDS[b.k].w - 1), s = openNear(x, b.y + 2 + ri(0, 1)); animals.push({ d, b, x: s[0] * T + 8, y: s[1] * T + 12, dir: chance(.5) ? 1 : -1, t: rnd(4), vx: 0, vy: 0, fr: 0 }); } }
function petAnimal(a) { const d = a.d, A = ANIMALS[d.k]; if (d.prod) { const big = d.love > 600; give(A.alt && chance(.5) ? A.alt : A.give, big && chance(.35) ? 2 : 1, d.love > 800 ? 3 : d.love > 500 ? 2 : d.love > 250 ? 1 : 0); d.prod = 0; gainXP('farming', 10); sfx('harvest'); } if (!d.pet) { d.pet = 1; d.love = Math.min(1000, d.love + 18); sfx('pet'); fx.text(a.x, a.y - 20, '♥', '#ff7a9a'); gainXP('farming', 4); } }
function updateAnimals(dt) { const f = dt * 60; if (S.time > 1200 && MAP.id === 'farm' && animals.length) { animals = []; } for (const a of animals) { a.t -= dt; if (a.t < 0) { a.t = rnd(1.5, 5); if (chance(.55)) { const an = rnd(TAU); a.vx = Math.cos(an) * .28; a.vy = Math.sin(an) * .2; a.dir = a.vx > 0 ? 1 : -1; } else a.vx = a.vy = 0; } if (a.vx || a.vy) { const hx0 = (a.b.x + 2) * T, hy0 = (a.b.y + 4) * T; if (dist(a.x, a.y, hx0, hy0) > 110) { const an = Math.atan2(hy0 - a.y, hx0 - a.x); a.vx = Math.cos(an) * .3; a.vy = Math.sin(an) * .3; a.dir = a.vx > 0 ? 1 : -1; } if (!moveBody(a, a.vx * f, a.vy * f, 5)) a.t = 0; a.ft = (a.ft || 0) + dt; if (a.ft > .2) { a.ft = 0; a.fr ^= 1; } } }
  if (petObj) { const p = petObj, d = dist(p.x, p.y, P.x, P.y); p.t -= dt; if (d > 60 && d < 400) { const an = Math.atan2(P.y - p.y, P.x - p.x); p.vx = Math.cos(an) * .9; p.vy = Math.sin(an) * .9; } else if (p.t < 0) { p.t = rnd(1, 4); if (chance(.4)) { p.vx = rnd(-.5, .5); p.vy = rnd(-.3, .3); } else p.vx = p.vy = 0; } if (d < 24 && p.t < .5) p.vx = p.vy = 0; if (p.vx || p.vy) { moveBody(p, p.vx * f, p.vy * f, 4); p.dir = p.vx > 0 ? 1 : -1; p.ft = (p.ft || 0) + dt; if (p.ft > .14) { p.ft = 0; p.fr = (p.fr || 0) ^ 1; } } } }
// ---------- monsters ----------
function updateMonsters(dt) {
  const f = dt * 60; for (const m of monsters.slice()) {
    m.t += dt; if (m.hurt > 0) m.hurt -= f; const dx = P.x - m.x, dy = P.y - m.y, d = Math.hypot(dx, dy) || 1, fly = ['bat', 'ghost', 'fire', 'jelly'].includes(m.type); if (Math.abs(m.vx) + Math.abs(m.vy) > .1) { moveBody(m, m.vx * f, m.vy * f, 5, fly); m.vx *= Math.pow(.82, f); m.vy *= Math.pow(.82, f); }
    if (m.type === 'mimic' && !m.awake) { if (d < 26) { m.awake = 1; m.spd = .8; sfx('boss'); } continue; }
    const see = m.awake || d < (m.boss ? 400 : 105); if (d < 105) m.awake = 1; if (!see) { if (m.t % 3 < 1) moveBody(m, Math.cos(m.lv + Math.floor(m.t)) * .2 * f, Math.sin(m.lv * 3 + Math.floor(m.t)) * .2 * f, 5, fly); continue; }
    let sx = dx / d, sy = dy / d, sp = m.spd * (m.boss ? 1.15 : 1);
    switch (m.type) { case 'slime': case 'frog': sp *= Math.max(0, Math.sin(m.t * 4)) * 2; break; case 'bat': { const w = Math.sin(m.t * 5) * .9; [sx, sy] = [sx - sy * w, sy + sx * w]; break; } case 'ghost': sp *= m.t % 4 < 2.6 ? 1 : .1; break; case 'imp': if (d < 40 && m.t % 3 < 1) sp *= -1; break; case 'snake': case 'lion': case 'naga': case 'crab': m.cd -= f; if (m.cd < 0 && m.cd > -34) { if (!m.lock) m.lock = [sx, sy]; [sx, sy] = m.lock; sp *= m.boss ? 3.4 : 3; } else if (m.cd <= -34) { m.cd = m.boss ? 85 : 120; m.lock = null; } else if (m.cd < 24) sp *= .05; break; case 'fire': case 'jelly': if (d < 62) sp *= -.6; break; case 'golem': break; }
    moveBody(m, sx * sp * f, sy * sp * f, 5, fly); m.dir = dx > 0 ? 1 : -1;
    if (m.type === 'fire' || m.type === 'jelly' || (m.boss && m.type !== 'crab') || (m.type === 'mummy' && m.lv > 40) || (m.type === 'golem' && m.lv > 60)) { m.sh = (m.sh || rnd(1, 2.6)) - dt; if (m.sh < 0 && d < 190) { m.sh = m.boss ? 1.9 : 2.8; const n = m.boss ? (m.hp < m.max / 2 ? 12 : 8) : 1, a0 = Math.atan2(dy, dx); for (let i = 0; i < n; i++) { const a = a0 + (n > 1 ? i / n * TAU : 0); shots.push({ foe: 1, x: m.x, y: m.y - 8, vx: Math.cos(a) * 1.5, vy: Math.sin(a) * 1.5, t: 0, dmg: m.dmg * .8, c: m.type === 'fire' || m.type === 'lion' ? '#ff9a3a' : '#d8a8ff' }); } sfx('shot'); } }
    if (m.boss && m.hp < m.max / 2 && !m.rage) { m.rage = 1; m.spd *= 1.25; toast(m.name + ' is furious!', m.drop); shake = 10; if (monsters.length < 6) for (let i = 0; i < 2; i++) { const q = pick(DUN[MAP.dun].mons.filter(q => q[0] <= MAP.floor).slice(-4)); monsters.push(makeMonster(q, m.lv - 4, (m.x / T | 0) + (i ? 2 : -2), m.y / T | 0)); } }
    if (d < (m.boss ? 20 : 12)) { if (m.name === 'Toyol' && P.inv <= 0 && !S.cheat.god) { const g = Math.min(S.gold, ri(5, 40)); S.gold -= g; if (g) fx.text(P.x, P.y - 36, `Stole ${g}`, '#ffd75a'); } hurtPlayer(m.dmg, m.x, m.y); }
  }
  shots = shots.filter(s => { s.t += dt; if (s.bomb) { if (s.t > 1.4) { boom(s); return false; } return true; } s.x += s.vx * f; s.y += s.vy * f; if (s.t > 2.4 || [G.WALL, G.VOID, G.CLIFF].includes(MAP.at(s.x / T | 0, s.y / T | 0))) return false; if (s.foe) { if (dist(s.x, s.y, P.x, P.y - 8) < 9) { hurtPlayer(s.dmg, s.x, s.y); return false; } } else for (const m of monsters) if (dist(s.x, s.y, m.x, m.y - 8) < (m.boss ? 20 : 12)) { hurtFoe(m, s.w); return false; } return true; });
}
// ---------- the frame ----------
function update(dt) {
  if (!playing) return; S.playSec += dt; const f = dt * 60; for (const p of fx.ps) { p.t += f; p.x += p.vx * f; p.y += p.vy * f; p.vy += p.g * f; } fx.ps = fx.ps.filter(p => p.t < p.l); for (const t of fx.ts) { t.t += dt; t.y -= 14 * dt; } fx.ts = fx.ts.filter(t => t.t < 1.1); if (shake > 0) shake -= f; if (uiOpen || warping) { P.mv = 0; return; }
  if (!S.cheat.freeze) S.time += dt * 1.4 / OPT.dayLen / (TWEAK.dayLength || 1); if (Math.floor(S.time / 10) !== lastT) { lastT = Math.floor(S.time / 10); hudDirty = 1; if (S.time >= 1440 && S.time < 1450) toast('It is midnight. Get to bed before 2 am.', 'tide_moon'); music(); }
  if (S.time >= 1560) { knockOut('You fell asleep on your feet at 2 am.'); return; }
  if (S.buffs.length) { for (const b of S.buffs) b.t -= dt; const n = S.buffs.length; S.buffs = S.buffs.filter(b => b.t > 0); if (S.buffs.length !== n) { dirtyEff(); hudDirty = 1; } } if (ef('reg') && S.hp < maxHP()) { S.hp = Math.min(maxHP(), S.hp + ef('reg') * .5 * dt); hudDirty = 1; }
  if (actCd > 0) actCd -= dt; if (P.inv > 0) P.inv -= dt; if (P.swing > 0) P.swing -= dt; if (P.charge >= 0) { P.charge += dt; if (!input.a) releasePrimary(); }
  // movement
  let mx = input.mx, my = input.my; const l = Math.hypot(mx, my); if (l > 1) { mx /= l; my /= l; } if (fishing || P.swing > 0 && P.swTool && !ITEMS[P.swTool].wtype) { mx = my = 0; } if (P.charge >= 0) { mx *= .3; my *= .3; }
  if (Math.abs(P.kx) + Math.abs(P.ky) > .1) { moveBody(P, P.kx * f, P.ky * f, 4.5); P.kx *= Math.pow(.8, f); P.ky *= Math.pow(.8, f); }
  if (mx || my) {
    const [ux, uy] = tileP(), on = objs()[K(ux, uy)], pth = MAP.at(ux, uy) === G.DIRT || MAP.at(ux, uy) === G.STONE || on && on.t === 'p' && ITEMS[on.id].kind === 'path'; const sp = 1.32 * (1 + ef('spd') / 100 + (pth ? .08 : 0) + (prof('pathf') && outdoor() ? .06 : 0) + (P.ride ? .55 : 0) + (S.cheat.speed ? .9 : 0)) * (P.swing > 0 ? .45 : 1) * (TWEAK.moveSpeed || 1) * (S.energy < 0 ? .7 : 1);
    if (Math.abs(mx) > Math.abs(my) * 1.05) P.dir = mx > 0 ? 2 : 1; else P.dir = my > 0 ? 0 : 3; const ox = P.x, oy = P.y; moveBody(P, mx * sp * f, my * sp * f, 4.5);
    if (P.x === ox && P.y === oy) { for (const s of [-1, 1]) if (mx && !my || Math.abs(mx) > .9) { if (canStand(P.x + Math.sign(mx) * 3, P.y + s * 7)) { moveBody(P, 0, s * sp * f * .8); break; } } else if (my && !mx || Math.abs(my) > .9) { if (canStand(P.x + s * 7, P.y + Math.sign(my) * 3)) { moveBody(P, s * sp * f * .8, 0); break; } } }
    if (Math.abs(P.y - oy) < .05 && my < -.5 && P.dir === 3) { P.bump += dt; if (P.bump > .16) { P.bump = -1.2; const b = MAP.blds.find(b => b.door !== undefined && Math.abs((P.x / T | 0) - b.x - b.door) <= (b.big ? 1 : 0) && ((P.y - 2) / T | 0) - 1 === b.y); if (b && !b.act.startsWith('home')) { buildingAct(b.act); } } } else if (P.bump > 0) P.bump = 0; if (P.bump < 0) P.bump += dt; P.mv = 1; P.ft += dt * (P.ride ? 1.4 : 1); if (P.ft > .11) { P.ft = 0; P.fr = (P.fr + 1) % 4; if (P.fr % 2 && !P.ride) sfx('step'); }
    const e = MAP.exits.find(e => ux >= e.x && ux < e.x + e.w && uy >= e.y && uy < e.y + e.h); if (e) { fade(() => enterMap(e.to, e.to === 'farm' && MAP.id === 'house' ? 12 : e.tx, e.to === 'farm' && MAP.id === 'house' ? 13 : e.ty)); return; }
  } else { P.mv = 0; P.fr = 0; if (P.bump < 0) P.bump += dt; }
  S.x = P.x; S.y = P.y; S.dir = P.dir; if (input.a) primary(input.aNew); input.aNew = 0;
  // pick up drops
  const mag = 26 + ef('mag') * 12; drops = drops.filter(d => { d.t += dt; if (d.z > 0 || d.vz > 0) { d.vz -= .16 * f; d.z = Math.max(0, d.z + d.vz * f); if (!d.z) d.vz = 0; } const q = dist(d.x, d.y, P.x, P.y - 4); if (d.t > .45 && q < mag) { d.x += (P.x - d.x) * .16 * f; d.y += (P.y - 4 - d.y) * .16 * f; if (q < 9) { if (S.inv.some(s => !s) || S.inv.some(s => s && s.id === d.id && (s.q || 0) === d.q) || d.id === 'sea_pearl_shard') { give(d.id, d.n, d.q); sfx('pop'); return false; } else if (d.t > 2) { d.t = .46; } } } return d.t < 400; });
  if (fishing && fishing.st !== 'reel') { fishing.t -= dt; if (fishing.st === 'wait' && fishing.t <= 0) { fishing.st = 'bite'; fishing.t = 1.6 + skb('fishing') * .03; sfx('bite'); buzz(40); } else if (fishing.st === 'bite' && fishing.t <= 0) { fishing.st = 'wait'; fishing.t = rnd(2, 6); } }
  if (bubble) { bubble.t -= dt; if (bubble.t < 0) bubble = null; } else if (outdoor() && MAP.fish && chance(dt * .012)) spawnBubble();
  if (outdoor() && chance(dt * .12)) spawnBug(); bugs = bugs.filter(b => { b.t += dt; b.life -= dt; const d = dist(b.x, b.y, P.x, P.y); if (d < 34 && P.mv && chance(dt * 1.1)) { const a = Math.atan2(b.y - P.y, b.x - P.x) + rnd(-.6, .6); b.vx = Math.cos(a) * 1.7; b.vy = Math.sin(a) * 1.7; } else if (chance(dt * 1.6)) { b.vx = rnd(-.5, .5) * (b.z ? 1.1 : .5); b.vy = rnd(-.4, .4) * (b.z ? 1.1 : .5); } b.x += b.vx * f; b.y += b.vy * f; if (!b.z && solid(b.x / T | 0, b.y / T | 0)) { b.x -= b.vx * f; b.y -= b.vy * f; } b.vx *= Math.pow(.985, f); b.vy *= Math.pow(.985, f); return b.life > 0 && b.x > 0 && b.y > 0 && b.x < MAP.w * T && b.y < MAP.h * T; });
  updateNPCs(dt); updateAnimals(dt); updateMonsters(dt); if (scramble) updateScramble(dt); questTick -= dt; if (questTick < 0) { questTick = 1; checkGoals(); }
}
let lastT = 0, questTick = 1, camSnap = 0;
function checkGoals() {
  const q = STORY[S.story]; if (q && q[3]()) { S.story++; const r = q[4]; earn(r.g || 0); if (r.p) S.pearls += r.p; (r.i || []).forEach(([i, n]) => give(i, n, 0, 1)); sfx('quest'); questDone(q, STORY[S.story]); if (S.story === STORY.length - 1) { ending(); } return; }
  for (const a of ACH) if (!S.ach[a.id] && a.fn() >= a.need) { S.ach[a.id] = 1; S.pearls += a.p; toast(`Achievement: ${a.n}. +${a.p} Sea Pearl${a.p > 1 ? 's' : ''}`, 'golden_pearl'); sfx('level'); break; }
  if (S.pendProf && S.pendProf.length && !MAP.dun) { openProf(S.pendProf[0]); }
}
// ---------- scramble mini game ----------
function startScramble(f) { fade(() => { enterMap('village', 37, 30, 3); npcs = []; scramble = { f, t: 60, n: 0, items: [], go: 3 }; for (let i = 0; i < 40; i++) { let x, y; do { x = ri(4, 69); y = ri(4, 47); } while (solid(x, y)); scramble.items.push({ x: x * T + 8, y: y * T + 10, vx: 0, vy: 0 }); } toast(f.moving ? 'Bump into toyols to catch them!' : 'Run over the husks!', f.icon); }); }
function updateScramble(dt) { const s = scramble; if (s.go > 0) { s.go -= dt; return; } s.t -= dt; npcs = []; hudDirty = 1; s.items = s.items.filter(i => { if (s.f.moving) { const d = dist(i.x, i.y, P.x, P.y); if (d < 60) { const a = Math.atan2(i.y - P.y, i.x - P.x); i.vx = Math.cos(a) * .85; i.vy = Math.sin(a) * .85; } else if (chance(dt)) { i.vx = rnd(-.6, .6); i.vy = rnd(-.6, .6); } if (!moveBody(i, i.vx * dt * 60, i.vy * dt * 60, 4)) { i.vx = -i.vx + rnd(-.5, .5); i.vy = -i.vy; } } if (dist(i.x, i.y, P.x, P.y) < 14) { s.n++; sfx('pop'); fx.burst(i.x, i.y, ['#fd6', '#fff'], 8); return false; } return true; }); if (s.t <= 0 || !s.items.length) { const win = s.n >= s.f.need; scramble = null; S.time = Math.max(S.time, 1080); spawnNPCs(); festResult(s.f, win ? 1 : 0, `You caught ${s.n}. You needed ${s.f.need} to win.`); } }
// ---------- sleeping and the new day ----------
function refreshLights() { lightCache = null; } let lightCache = null;
function sleep(msg, frac) {
  closeUI(); const sold = S.ship.slice(); warping = 1; sfx('sleep'); fadeTo(1, () => { const rep = newDay(frac || 1); getHouse(); warping = 0; enterMap('house', 5, 6, 0); S.ko = 0; saveGame(1); fadeTo(0, () => { }); morning(msg, rep, sold); });
}
function rollWeather(s) { const r = Math.random(), st = [.18, .07, .5, .2][s]; return r < st * .3 ? 'storm' : r < st ? 'rain' : r < st + .15 ? 'wind' : 'sun'; }
const reqOK = (M, k, s, c, was) => { if (!c.req || S.cheat.grow) return true; const [x, y] = unK(k), near = r => { for (let a = -r; a <= r; a++) for (let b = -r; b <= r; b++) if ((a || b) && (M.soil[K(x + a, y + b)] || {}).c) return true; return false; }; return { thirst: true, rich: s.f === 'rich_fertilizer' || s.f === 'star_fertilizer', friend: near(1), lone: !near(2), storm: was === 'rain' || was === 'storm' || s.f === 'star_fertilizer' }[c.req]; };
function newDay(frac) {
  let total = 0; const lines = []; S.mkt = S.mkt || {}; for (const s of S.ship) { const v = shipValue(s.id, s.q, s.n); S.mkt[s.id] = (S.mkt[s.id] || 0) + sellPrice(s.id, s.q) * s.n; total += v; lines.push([s.id, s.q, s.n, v]); S.shipped[s.id] = (S.shipped[s.id] || 0) + s.n; S.stats.shipped = (S.stats.shipped || 0) + s.n; if (ITEMS[s.id].cat === 'artisan') S.stats.ship_artisan = (S.stats.ship_artisan || 0) + s.n; } S.ship = []; if (total) earn(total); for (const k in S.mkt) { S.mkt[k] *= 1 - MARKET.recover; if (S.mkt[k] < 50) delete S.mkt[k]; }
  const wasSeason = S.season, was = S.weather, late = S.time > 1500 ? .15 : 0; S.day++; S.days++; if (S.day > DAYS) { S.day = 1; S.season++; if (S.season > 3) { S.season = 0; S.year++; } } S.time = 360; S.weather = festToday() ? 'sun' : S.tomorrow; S.tomorrow = rollWeather(S.day === DAYS ? (S.season + 1) % 4 : S.season); S.dayLuck = ri(-1, 2); S.buffs = []; dirtyEff(); S.second = 0;
  const cf = Math.min(80, comfort()); S.hp = Math.round(maxHP() * Math.max(frac, .5)); S.energy = Math.round((maxEN() + cf * .5) * (frac - late)); S.tired = 0; const rain = S.weather === 'rain' || S.weather === 'storm', dead = {};
  for (const id of Object.keys(S.maps)) {
    const M = S.maps[id], out = id !== 'greenhouse' && id !== 'house';
    for (const k in M.soil) { const s = M.soil[k]; if (s.c) { const c = CROPS[s.c]; if (!c) { delete s.c; continue; } if (!inSeason(c, id)) { delete M.soil[k]; dead[c.id] = (dead[c.id] || 0) + 1; continue; } if (c.req === 'thirst' && !s.w && s.g > 0 && !S.cheat.grow) { delete s.c; s.g = 0; dead[c.id] = (dead[c.id] || 0) + 1; continue; } if (reqOK(M, k, s, c, was) && (s.w || S.cheat.grow)) { const b = (s.f === 'growth_tonic' ? .2 : s.f === 'swift_tonic' ? .35 : 0) + (prof('grow') ? .1 : 0) + (chance((S.perks.early || 0) * .05) ? 1 : 0); s.g += (1 + b) * (TWEAK.growSpeed || 1); if (S.cheat.grow) s.g = c.days; } } s.w = out && rain ? 1 : s.f === 'moisture_moss' && s.w && chance(.65) ? 1 : 0; if (!s.c && out && !s.f && chance(.06)) delete M.soil[k]; }
    for (const k in M.objs) { const o = M.objs[k], [x, y] = unK(k); if (o.t === 'p' && ITEMS[o.id] && ITEMS[o.id].kind === 'sprinkler') { const r = ITEMS[o.id].rad; for (let a = -Math.max(1, r); a <= Math.max(1, r); a++) for (let b = -Math.max(1, r); b <= Math.max(1, r); b++) { if (r === 0 && Math.abs(a) + Math.abs(b) !== 1) continue; const s = M.soil[K(x + a, y + b)]; if (s) s.w = 1; } } else if (o.t === 'sap') { if (chance(.3)) o.g++; if (o.g > 4) M.objs[k] = { t: 'tree', k: o.k, v: ri(0, 5), hp: o.k === 'jungle' && id === 'jungle' ? 14 : 8, hard: id === 'jungle' && chance(.5) ? 1 : 0 }; } else if (o.t === 'ftree') { const t = TREES[o.id]; o.g++; if (o.g >= 20 && (id === 'coral' || t.seas.includes(SCODE[S.season]))) o.fr = Math.min(3, o.fr + 1); if (S.cheat.grow) { o.g = Math.max(o.g, 20); o.fr = 3; } } else if (o.cc) delete o.cc; else if (o.t === 'forage' && chance(.12) && out) delete M.objs[k]; else if (o.t === 'forage' && FORAGE[o.id] && !FORAGE[o.id].seas.includes(SCODE[S.season])) delete M.objs[k]; }
    if (TREEK[id]) dailySpawn(id);
  }
  // birds nibble unguarded crops
  const F = S.maps.farm, crops = Object.keys(F.soil).filter(k => F.soil[k].c), sc = Object.keys(F.objs).filter(k => F.objs[k].id === 'scarecrow').map(unK); let nib = 0; if (crops.length > 14 && chance(.4)) for (let i = 0; i < Math.min(4, crops.length / 16); i++) { const k = pick(crops), [x, y] = unK(k); if (!sc.some(s => dist(x, y, ...s) < 9) && F.soil[k]) { delete F.soil[k].c; F.soil[k].g = 0; nib++; } }
  // animals
  const silo = S.blds.some(b => b.k === 'silo'); let hungry = 0; for (const b of S.blds) for (const a of b.an || []) { const fed = silo || a.fed || S.cheat.grow; if (!fed && S.feed > 0) S.feed--; else if (!fed) { hungry++; a.love = Math.max(0, a.love - 12); a.pet = 0; continue; } a.fed = 0; a.age++; a.love = Math.max(0, a.love + (a.pet ? 0 : -4)); a.pet = 0; if (a.age >= 3 && !a.prod && a.age % ANIMALS[a.k].every === 0) a.prod = 1; }
  if (S.blds.some(b => b.k === 'statuegold') && S.days % 7 === 0) give('sea_pearl_shard', 1, 0, 1);
  for (const id in S.npc) { const n = S.npc[id]; if (!n.talk && n.p > 0 && hearts(id) < 8 && S.spouse !== id) n.p = Math.max(0, n.p - 1); n.talk = 0; n.gift = 0; if (S.days % 7 === 0) n.wk = 0; const b = NPCS[id].b; if (b[0] === S.season && b[1] === S.day) S.bdayToday = id; } if (S.bdayToday && (NPCS[S.bdayToday].b[0] !== S.season || NPCS[S.bdayToday].b[1] !== S.day)) S.bdayToday = null;
  if (S.spouse && chance(.5)) { const sc2 = S.maps.farm.soil; let w = 0; for (const k in sc2) if (sc2[k].c && !sc2[k].w && w < 20) { sc2[k].w = 1; w++; } }
  makeBoard(); S.shopSeed = ri(1, 1e6); if (S.up && S.up.day <= S.days) { S.upReady = S.up; S.up = null; }
  const f = festToday(); return { total, lines, dead, nib, hungry, season: wasSeason !== S.season, fest: f, bday: S.bdayToday };
}
function makeBoard() {
  S.board = S.board.filter(b => b.exp > S.days && !b.done); const c = SCODE[S.season]; let fresh = S.board.length ? BOARDPAY[2] : 2; while (S.board.length < 3 && fresh-- > 0) { const pool = [].concat(Object.values(CROPS).filter(q => q.src === 's' && q.seas.includes(c) && q.cost < 60 + lvl('farming') * 40).map(q => q.id), Object.values(FORAGE).filter(q => q.seas.includes(c) && !q.maps.every(m => ['coral', 'ember', 'mist'].includes(m) && !S.seen[m])).map(q => q.id), Object.values(FISH).filter(q => 'rlom'.includes(q.loc) && q.seas.includes(c) && q.diff <= 3 + lvl('fishing') * .5).map(q => q.id), Object.keys(BUGS).filter(b => BUGS[b].seas.includes(c) && !['coral', 'ember', 'mist'].includes(BUGS[b].map) && ITEMS[b].p < 90 + lvl('foraging') * 30), ['copper_bar', 'coal', 'wood', 'stone', 'plant_fiber'], S.deep.caves > 4 ? ['slime_jelly', 'bat_wing', 'spore_dust'] : [], S.cooked.length ? S.cooked.slice(-8) : []); const id = pick(pool), it = ITEMS[id], n = it.p < 10 ? ri(15, 30) : it.p < 60 ? ri(2, 6) : 1; S.board.push({ who: pick(Object.keys(NPCS)), id, n, g: Math.round((it.p * n * BOARDPAY[0] + BOARDPAY[1]) / 10) * 10, exp: S.days + ri(2, 5) }); }
}
