// ---------- powers: what weapons, clothes, books, furniture and inventions actually do. tools/purpose-audit.js fails if one of them does nothing or copies another ----------
let hazards = [], decoy = null, scout = null, gongN = 0, bladeT = 0, shellT = 0, blasting = 0, idleT = 0, dowseT = 0, mover = null;
const powReset = () => { hazards = []; decoy = null; scout = null; P.hide = 0; idleT = 0; };
const night = () => S.time >= 1110, onStorm = () => S.weather === 'rain' || S.weather === 'storm';
// ---- tempering: any weapon can be brought up to a better tier, so you choose by power and not by number
const TEMPER = [null, ['copper_bar', 5], ['iron_bar', 5], ['gold_bar', 5], ['cobalt_bar', 5], ['orichalcum_bar', 5], ['starmetal_bar', 5], ['naga_steel_bar', 4], ['skymetal_bar', 4]];
const weaponTier = w => Math.max(w.tier, (S.temper || {})[w.id] || 0), weaponDmg = w => (w.wtype && w.id ? weaponDamage(w.wtype, weaponTier(w)) : w.dmg) * (w.pull || 1);
const temperNext = w => { const t = weaponTier(w) + 1; return t > 8 ? null : { t, cost: [0, 450, 1400, 3700, 9000, 20000, 42000, 90000, 160000][t], mats: [TEMPER[t]] }; };
function temper(id) { const q = temperNext(ITEMS[id]); if (!q || !q.mats.every(([i, n]) => countAll(i) >= n) || !pay(q.cost)) return false; q.mats.forEach(([i, n]) => takeAll(i, n)); (S.temper = S.temper || {})[id] = q.t; sfx('anvil'); return true; }
// ---- combat
function hitPower(m, w) { // multiplier before the blow lands
  let k = 1; const pw = w.pw, off = m.stun > 0 || !m.awake; if (pw === 'brittle') k *= 3; if (pw === 'moonedge' && night()) k *= 1.5; if (pw === 'backstab' && off) k *= 3; if (pw === 'dawn' && ['ghost', 'mummy'].includes(m.type)) k *= 2; if (ef('sneak') && !m.awake) k *= 2.5;
  if (ef('combo')) { P.combo = Math.min(10, (P.combo || 0) + 1); k *= 1 + P.combo * .05; } if (ef('berserk')) k *= 1 + clamp(1 - S.hp / maxHP(), 0, 1); if (m.boss) k *= 1 + ef('duel') / 100; if (P.counter) { P.counter = 0; k *= 2; } return k;
}
function afterHit(m, w, d) { // what the blow leaves behind
  const pw = w.pw, lv = m.boss ? .3 : 1; if (ef('web')) m.slow = Math.max(m.slow || 0, 2); if (ef('execute') && !m.boss && m.hp > 0 && m.hp < m.max * ef('execute') / 100) { m.hp = 0; fx.text(m.x, m.y - 28, 'Finished!', '#ffb03a'); }
  switch (pw) {
    case 'brittle': S.glassy = (S.glassy || 0) + 1; if (S.glassy >= 30) { S.glassy = 0; takeFrom(S.inv, w.id, 1); sfx('ko' in SOUND ? 'break' in SOUND ? 'break' : 'crit' : 'crit'); fx.burst(P.x + DV[P.dir][0] * 14, P.y - 10, ['#bff4ff', '#fff', '#8ad8f0'], 30, 3); toast('The Moonglass Keris rings once and falls to pieces.', w.id); hudDirty = 1; } else if (S.glassy === 24) toast('A crack runs down the glass blade.', w.id); break;
    case 'daze': if (chance(.34 * lv)) m.stun = 1.3; break;
    case 'bleed': m.dot = { d: d * .22, t: 4, c: '#d8434a' }; break;
    case 'plague': m.dot = { d: d * .3, t: 5, c: '#7ad84a', plague: 1 }; break;
    case 'sleepdart': if (m.fresh) m.stun = 5 * lv; break;
    case 'plunder': if (!m.robbed) { m.robbed = 1; const g = Math.round(2 + m.lv * .35); earn(g); fx.text(m.x, m.y - 28, '+' + g, '#ffd75a'); } break;
    case 'grab': { const a = Math.atan2(P.y - m.y, P.x - m.x); m.vx = Math.cos(a) * 3.4 * lv; m.vy = Math.sin(a) * 3.4 * lv; break; }
    case 'storm': monsters.filter(q => q !== m && dist(q.x, q.y, m.x, m.y) < 80).slice(0, 3).forEach(q => { for (let i = 0; i < 6; i++) fx.ps.push({ x: lerp(m.x, q.x, i / 6), y: lerp(m.y, q.y, i / 6) - 8, vx: 0, vy: 0, c: '#dff4ff', t: 0, l: 12, g: 0, s: 2 }); hurtFoe(q, { dmg: d * .45, wtype: 'bolt' }); }); break;
    case 'scorch': hazards.push({ x: m.x, y: m.y, t: 3.5, d: d * .3 }); break;
    case 'erupt': if (!w.splash) { fx.burst(m.x, m.y - 6, ['#fd6', '#f84', '#666'], 18, 2.4); shake = Math.max(shake, 4); for (const q of monsters.slice()) if (q !== m && dist(q.x, q.y, m.x, m.y) < 42) hurtFoe(q, { dmg: d * .5, wtype: 'bolt' }); crackRocks(m.x / T | 0, m.y / T | 0, 1); } break;
    case 'drain': heal(Math.min(12, d * .05), 0); break;
    case 'vanish': if (m.hp <= 0) { P.hide = 3; fx.burst(P.x, P.y - 8, ['#cef', '#fff'], 14, 1.4); } break;
  }
  if (m.hp <= 0 && m.dot && m.dot.plague) for (const q of monsters) if (q !== m && dist(q.x, q.y, m.x, m.y) < 60) q.dot = { ...m.dot, t: 5 };
}
const crackRocks = (cx, cy, r) => { for (let a = -r; a <= r; a++) for (let b = -r; b <= r; b++) { const o = objs()[K(cx + a, cy + b)]; if (o && o.t === 'rock') breakRock(cx + a, cy + b, o); } };
function swingPower(w, foe) { // things a swing does besides hitting. returns true when it replaces the normal blow
  const [dx, dy] = DV[P.dir], [tx, ty] = target(), side = i => [tx + (dy ? i : 0), ty + (dx ? i : 0)], shot = o => shots.push({ x: P.x, y: P.y - 8, t: 0, w, c: '#fff2c0', ...o });
  switch (w.pw) {
    case 'poke': { const o = objs()[K(tx, ty)]; if (o && o.t === 'tree' && o.k === 'palm' && !o.cc) { o.cc = 1; o.sh = 8; if (chance(.6)) dropItem(tx * T + 8, ty * T + 8, 'coconut'); } else if (o && hasBunch(o)) { o.pk = S.days; o.sh = 8; dropItem(tx * T + 8, ty * T + 8, 'banana'); } else if (o && o.t === 'ftree' && o.fr) { while (o.fr > 0) { o.fr--; dropItem(tx * T + 8, ty * T + 8, o.id); } o.sh = 8; } break; }
    case 'reap': for (let i = -1; i <= 1; i++) { const [x, y] = side(i), o = objs()[K(x, y)]; if (o && ['weed', 'twig'].includes(o.t)) hitObj(x, y, 'weapon', 9); } break;
    case 'quarry': for (let i = -1; i <= 1; i++) { const [x, y] = side(i), o = objs()[K(x, y)]; if (o && ['rock', 'pot'].includes(o.t)) { hitTier = weaponTier(w); hitObj(x, y, 'pick', 2 + weaponTier(w)); } } break;
    case 'lunge': P.kx = dx * 5; P.ky = dy * 5; P.inv = Math.max(P.inv, .35); break;
    case 'gong': if (++gongN % 3 === 0) { sfx('gong'); shake = 5; fx.burst(P.x, P.y - 8, ['#fc8', '#fff'], 26, 3); for (const m of monsters) if (dist(m.x, m.y, P.x, P.y) < 80) m.stun = m.boss ? .5 : 1.8; } break;
    case 'recall': shot({ vx: dx * 4.4, vy: dy * 4.4, back: 1, pierce: [], c: '#ff9a7a' }); return true;
    case 'wave': shot({ vx: dx * 2.6, vy: dy * 2.6, pierce: [], wide: 14, life: .9, w: { dmg: weaponDmg(w) * .55, wtype: 'bolt' }, c: '#8ae0ff' }); break;
    case 'spread': { const a0 = foe ? Math.atan2(foe.y - 6 - P.y + 8, foe.x - P.x) : Math.atan2(dy, dx); for (const s of [-.26, 0, .26]) { const f = flight(w, a0 + s); shot({ ...f, w: { ...f.w, id: 0, dmg: weaponDmg(w) * .5 } }); }; return true; }
    case 'rain': { const seen = monsters.filter(m => dist(m.x, m.y, P.x, P.y) < 120 + shotPull * 110); for (const m of seen) { fx.burst(m.x, m.y - 14, ['#fef', '#fc6'], 5); hurtFoe(m, { dmg: weaponDmg(w) * .55, wtype: 'bolt' }); } return seen.length > 0; }
    case 'shadowstep': if (foe) { const a = Math.atan2(foe.y - P.y, foe.x - P.x), x = foe.x + Math.cos(a) * 15, y = foe.y + Math.sin(a) * 15; if (canStand(x, y)) { fx.burst(P.x, P.y - 8, ['#437', '#a6f'], 10); P.x = x; P.y = y; P.dir = Math.abs(foe.x - x) > Math.abs(foe.y - y) ? (foe.x > x ? 2 : 1) : (foe.y > y ? 0 : 3); P.inv = Math.max(P.inv, .25); } } break;
    case 'parry': for (const s of shots) if (s.foe && dist(s.x, s.y, P.x, P.y - 8) < 38) { s.foe = 0; s.vx *= -2; s.vy *= -2; s.t = 0; s.w = { dmg: weaponDmg(w), wtype: 'bolt' }; s.c = '#ffe08a'; sfx('crit'); } break;
    case 'quake': shake = 9; crackRocks(P.x / T | 0, (P.y - 2) / T | 0, 2); for (const m of monsters) if (dist(m.x, m.y, P.x, P.y) < 60) m.stun = m.boss ? .3 : .9; break;
  }
  return false;
}
function steerShot(s, f) { // returns true while a special shot needs its own collision
  if (s.back && !s.turned && [G.WALL, G.VOID, G.CLIFF].includes(MAP.at((s.x + s.vx * 2) / T | 0, (s.y + s.vy * 2) / T | 0))) s.t = Math.max(s.t, .33);
  if (s.back && s.t > .32) { const a = Math.atan2(P.y - 8 - s.y, P.x - s.x); if (!s.turned) { s.turned = 1; s.pierce = []; } s.vx = Math.cos(a) * 5; s.vy = Math.sin(a) * 5; if (dist(s.x, s.y, P.x, P.y - 8) < 10) s.t = 99; }
  if (s.w && s.w.pw === 'seek') { let b = null, bd = 130; for (const m of monsters) { const d = dist(m.x, m.y - 8, s.x, s.y); if (d < bd) { bd = d; b = m; } } if (b) { const a = Math.atan2(b.y - 8 - s.y, b.x - s.x); s.vx = lerp(s.vx, Math.cos(a) * 4, .2 * f); s.vy = lerp(s.vy, Math.sin(a) * 4, .2 * f); } }
  if (s.w && s.w.pw === 'snipe') { const x = s.x / T | 0, y = (s.y + 6) / T | 0, o = objs()[K(x, y)]; if (o && ['pot', 'weed'].includes(o.t)) { hitObj(x, y, 'weapon', 9); s.t = 99; } }
  if (s.life && s.t > s.life && s.t < 90) { s.t = 99; if (s.w && s.w.wtype === 'sling') fx.burst(s.x, s.y + 6, ['#fff2c0', '#b8a888'], 3, .5); }
}
function foeStatus(m, dt) { // how fast this foe may move right now; 0 means not at all
  m.fresh = !m.awake; if (m.dot) { m.dot.t -= dt; m.dot.n = (m.dot.n || 0) + dt; if (m.dot.n > .5) { m.dot.n = 0; const d = Math.max(1, Math.round(m.dot.d * .5)); m.hp -= d; fx.text(m.x, m.y - 14, String(d), m.dot.c); if (m.hp <= 0) { afterHit(m, {}, 0); killFoe(m); return 0; } } if (m.dot.t <= 0) m.dot = null; }
  if (m.stun > 0) { m.stun -= dt; if (chance(dt * 4)) fx.text(m.x, m.y - 20, '*', '#ffe07a'); return 0; } let k = 1; if (m.slow > 0) { m.slow -= dt; k *= .5; } if (ef('gaze')) k *= .67; return k;
}
const notices = m => m.boss ? 400 : P.hide > 0 ? 0 : ef('peace') && !m.angry && m.lv < lvl('combat') * 5 - 10 ? 0 : ef('sneak') ? 52 : 105;
const foeAim = () => decoy || P;
function guardPlayer(d, foe) { // returns true when the hit never lands
  if (chance(ef('dodge') / 100)) { fx.text(P.x, P.y - 26, 'Missed', '#cfe8ff'); P.inv = .5; return true; }
  if (ef('shell') && shellT <= 0) { shellT = 30; P.inv = 1; fx.burst(P.x, P.y - 18, ['#864', '#fff'], 10); fx.text(P.x, P.y - 26, 'Cracked!', '#e8d0a0'); sfx('break'); return true; }
  P.combo = 0; if (ef('counter')) P.counter = 1; if (ef('thorns') && foe && monsters.includes(foe)) hurtFoe(foe, { dmg: d * .8, wtype: 'bolt' }); return false;
}
// ---- where you can walk
const nearLand = (x, y) => { for (let a = -2; a <= 2; a++) for (let b = -2; b <= 2; b++) { const t = MAP.at(x + a, y + b); if (t && !SOLIDG.has(t)) return true; } return false; };
function passes(x, y) { const k = K(x, y), t = MAP.at(x, y), o = objs()[k]; if (o && o.t === 'p' && o.id === 'garden_gate') return true; if (o && solidObj(o) || MAP.solidSet.has(k)) return false; return t === G.LAVA && MAP.dun && ef('lavawalk') > 0 || t === G.WATER && ef('wade') > 0 && ['beach', 'coral', 'mangrove'].includes(MAP.id) && nearLand(x, y); }
const afloat = () => [G.WATER, G.LAVA].includes(MAP.at(...tileP()));
function kickAhead() { if (!ef('kick') || P.swing > 0) return; const [px, py] = tileP(), [dx, dy] = DV[P.dir], x = px + dx, y = py + dy, o = objs()[K(x, y)]; if (o && ['weed', 'twig', 'pot'].includes(o.t)) hitObj(x, y, 'weapon', 9); else if (o && o.t === 'rock' && !o.ore) { sfx('mine', undefined, undefined, { v: .6 }); hitObj(x, y, 'pick', 1.2); P.kickCd = .3; } }
// ---- every frame
function updatePowers(dt) {
  if (shellT > 0) shellT -= dt; if (P.hide > 0) P.hide -= dt; if (P.kickCd > 0) P.kickCd -= dt;
  if (decoy && (decoy.t -= dt) <= 0) { fx.burst(decoy.x, decoy.y - 8, ['#fd9', '#a32'], 12); decoy = null; }
  hazards = hazards.filter(h => { h.t -= dt; h.n = (h.n || 0) + dt; if (chance(dt * 14)) fx.ps.push({ x: h.x + rnd(-9, 9), y: h.y - rnd(0, 6), vx: 0, vy: -.5, c: pick(['#fd6', '#f84', '#e43']), t: 0, l: 26, g: 0, s: 2 }); if (h.n > .5) { h.n = 0; for (const m of monsters.slice()) if (dist(m.x, m.y, h.x, h.y) < 18) { m.hp -= Math.round(h.d * .5); fx.text(m.x, m.y - 14, String(Math.round(h.d * .5)), '#ff9a4a'); if (m.hp <= 0) killFoe(m); } } return h.t > 0; });
  if (monsters.length && (bladeT -= dt) <= 0) { bladeT = 1.2; const k = S.inv.find(s => s && ITEMS[s.id].pw === 'loyal'), m = k && monsters.filter(q => q.awake && dist(q.x, q.y, P.x, P.y) < 90)[0]; if (m) { for (let i = 0; i < 7; i++) fx.ps.push({ x: lerp(P.x, m.x, i / 7), y: lerp(P.y - 14, m.y - 8, i / 7), vx: 0, vy: 0, c: '#ffe27a', t: 0, l: 14, g: 0, s: 2 }); hurtFoe(m, { dmg: weaponDmg(ITEMS[k.id]) * .5, wtype: 'bolt' }); } }
  idleT = P.mv || P.swing > 0 || fishing ? 0 : idleT + dt; if (ef('nap') && idleT > 2 && S.energy < maxEN() * .4) { S.energy += dt * 1.2; hudDirty = 1; } if (ef('rainwalk') && onStorm() && outdoor() && S.energy < maxEN()) { S.energy = Math.min(maxEN(), S.energy + dt * .3); hudDirty = 1; }
  if (ef('dowse') && outdoor() && (dowseT -= dt) <= 0) { dowseT = 1.6; let g = S.hunt && S.hunt.map === MAP.id ? [S.hunt.x, S.hunt.y] : null, bd = 1e9; if (!g) for (const k in objs()) if (objs()[k].t === 'dig') { const [x, y] = unK(k), d = dist(x * T, y * T, P.x, P.y); if (d < bd) { bd = d; g = [x, y]; } } if (g) { const a = Math.atan2(g[1] * T + 8 - P.y, g[0] * T + 8 - P.x); for (let i = 0; i < 5; i++) fx.ps.push({ x: P.x + Math.cos(a) * (10 + i * 5), y: P.y - 6 + Math.sin(a) * (10 + i * 5), vx: Math.cos(a) * .7, vy: Math.sin(a) * .7, c: '#ffe27a', t: 0, l: 34, g: 0, s: i > 3 ? 2 : 1 }); } }
  if (P.mv && ef('wade') && MAP.at(...tileP()) === G.WATER && chance(dt * .025)) { dropItem(P.x, P.y, pick(['cowrie_shell', 'conch_shell', 'beach_glass'])); sfx('secret'); }
  if (night() && outdoor() && bugs.length < 9 && chance(dt * .25)) { const L = Object.keys(objs()).filter(k => objs()[k].id === 'stone_lantern' && dist(unK(k)[0] * T, unK(k)[1] * T, P.x, P.y) < 220); if (L.length) { const [x, y] = unK(pick(L)); spawnBug(x * T + rnd(-20, 34), y * T + rnd(-8, 26)); } }
  if (scout) { const s = scout; s.t += dt; const q = Math.min(1, s.t / 1.1), home = s.t > 1.1; s.x = home ? lerp(s.gx, P.x, Math.min(1, s.t / 1.1 - 1)) : lerp(P.x, s.gx, q); s.y = home ? lerp(s.gy, P.y, Math.min(1, s.t / 1.1 - 1)) : lerp(P.y, s.gy, q); if (home && !s.got) { s.got = objs()[K(s.kx, s.ky)] || {}; } if (s.t > 2.2) { scout = null; if (s.got && s.got.t === 'forage' && objs()[K(s.kx, s.ky)] === s.got) pickForage(s.kx, s.ky, s.got); } }
}
// ---- books
const learned = k => !!(S.know || {})[k];
function readBook(it) { const S1 = S.know = S.know || {}; if (!S1[it.know]) { S1[it.know] = 1; dirtyEff(); sfx('level'); toast(`You learned a trick: ${it.d.split(' Reading it again')[0]}`, it.id); } else { gainXP(it.skill, it.xp); toast(`You learn something about ${SKILLS[it.skill].toLowerCase()}.`, it.id); } }
// ---- finishes: the look of a thing is painted on with a material, never bought as another item
const finishFor = (it, mat) => it.fin ? FINISHES[it.fin].findIndex(f => f[3] === mat) : -1, curFinish = o => o.st === undefined ? (ITEMS[o.id].fin === 'home' ? 2 : 0) : o.st;
function refinish(o) { const h = held(), i = finishFor(ITEMS[o.id], h.id); o.st = i; (S.finish = S.finish || {})[o.id] = i; useHeld(); sfx('place_soft'); toast(`${ITEMS[o.id].n}: ${FINISHES[ITEMS[o.id].fin][i][0].toLowerCase()} finish.`, o.id); }
const homeObjs = () => S.maps.house ? Object.values(S.maps.house.objs).filter(o => o.t === 'p') : [], hasPiece = id => homeObjs().find(o => o.id === id && !o.off);
// ---- furniture
const FURNACT = { chair: 'Sit', table: 'Lay a meal', floor_lamp: 'Switch', daybed: 'Nap', bookshelf: 'Read', folding_screen: 'Change', planter: 'Plant', drum_stool: 'Play', aquarium: 'Look', wall_shrine: 'Offer' };
const passTime = min => { S.time = Math.min(1500, S.time + min); hudDirty = 1; };
function useFurniture(o) {
  const h = held(), it = heldItem(), once = (k, msg) => { if (o[k] === S.days) { toast(msg, o.id); return false; } o[k] = S.days; return true; };
  switch (o.id) {
    case 'chair': if (S.time > 1440) { toast('Too late to sit up. Go to bed.', o.id); return; } passTime(60); heal(4, 10); sfx('place_soft'); toast('An hour goes by, pleasantly.', o.id); return;
    case 'table': if (o.dish) { give(o.dish.id, 1, o.dish.q); delete o.dish; return; } if (!it || !it.buff) { toast('Hold a cooked meal that gives you something, and lay it here before bed.', o.id); return; } o.dish = { id: h.id, q: h.q || 0 }; useHeld(); sfx('place'); toast(`${it.n} is ready for the morning.`, it.id); return;
    case 'floor_lamp': o.off = o.off ? 0 : 1; refreshLights(); sfx('type'); return;
    case 'daybed': if (!once('day', 'You are not sleepy again yet.')) return; passTime(120); heal(20, 45); sfx('sleep'); toast('Two hours, gone like a cloud.', o.id); return;
    case 'bookshelf': { if (!once('day', 'One chapter a day. It needs to sink in.')) return; const sk = Object.keys(SKILLS).sort((a, b) => S.skills[a] - S.skills[b])[0]; gainXP(sk, 30 + lvl(sk) * 25); sfx('page'); toast(`You read about ${SKILLS[sk].toLowerCase()}.`, o.id); return; }
    case 'folding_screen': openBarber('home'); return;
    case 'drum_stool': { const L = Object.keys(SONGS).filter(s => !['title', 'ending', 'boss'].includes(s)); S.homeSong = L[(L.indexOf(S.homeSong) + 1) % L.length]; setTune(S.homeSong); toast(SONGS[S.homeSong].n, o.id); return; }
    case 'planter': { if (o.job) { if (abs() < o.job.end) { toast(`${ITEMS[o.job.out].n}: ${Math.ceil((o.job.end - abs()) / 1440)} days to go.`, o.job.out); return; } give(o.job.out, 1, cropQuality()); gainXP('farming', 8); delete o.job; sfx('harvest'); return; } if (!it || !it.grows) { toast('Hold a packet of seeds.', o.id); return; } const c = CROPS[it.grows]; if (c.req) { toast(`${c.n} is too proud for a pot.`, it.id); return; } o.job = { out: c.id, n: 1, end: abs() + c.days * 1440 * 1.25 }; useHeld(); sfx('plant'); return; }
    case 'aquarium': { if (o.fish && o.job && abs() >= o.job.end) { give(o.fish, 1); o.job = { out: o.fish, n: 1, end: abs() + (3 + FISH[o.fish].diff) * 1440 }; sfx('splash'); return; } if (o.fish && !(it && it.cat === 'fish')) { toast(`Your ${ITEMS[o.fish].n} blows a bubble at you.`, o.fish); return; } if (!it || it.cat !== 'fish') { toast('Hold a fish to give it a home.', o.id); return; } if (FISH[it.id].legend || it.id === 'sea_turtle_friend') { toast('That one belongs to the sea.', it.id); return; } if (o.fish) give(o.fish); o.fish = it.id; o.job = { out: it.id, n: 1, end: abs() + (3 + FISH[it.id].diff) * 1440 }; useHeld(); sfx('splash'); return; }
    case 'wall_shrine': if (!it || it.cat !== 'flower') { toast('Hold a flower to offer it.', o.id); return; } if (S.offerDay === S.days) { toast('One a day is plenty.', o.id); return; } S.offerDay = S.days; useHeld(); S.dayLuck = Math.min(3, (S.dayLuck || 0) + 1); sfx('secret'); toast('The day leans a little your way.', o.id); return;
  }
}
function tidyInto(o) { let n = 0; S.inv.forEach((s, i) => { if (s && o.inv.some(q => q && q.id === s.id)) { const left = addTo(o.inv, s.id, s.n, s.q || 0); n += s.n - left; if (left) s.n = left; else S.inv[i] = null; } }); hudDirty = 1; if (n) { sfx('place_soft'); toast(`${n} things put where they belong.`, o.id); } return n; }
// ---- inventions you place
const DEVACT = { tool_table: 'Work', storm_mast: 'Check', tempo_coil: 'Charge', cloud_jar: 'Open', season_dome: 'Warm', twin_gate: 'Step through', crab_porter: 'Pay', monkey_foreman: 'Pay', golem_farmhand: 'Wind up' };
const gatesAt = () => { const L = []; for (const m in S.maps) for (const k in S.maps[m].objs) if (S.maps[m].objs[k].id === 'twin_gate') L.push([m, ...unK(k)]); return L; };
const feedDevice = (o, id, days, what) => { if (countInv(id) < 1) { toast(`${ITEMS[o.id].n} has ${o.fuel || 0} days left. It wants ${what}.`, o.id); return; } takeFrom(S.inv, id, 1); o.fuel = Math.min(60, (o.fuel || 0) + days); sfx('load'); hudDirty = 1; toast(`${ITEMS[o.id].n}: ${o.fuel} days.`, o.id); };
function useDevice(o, x, y) {
  switch (o.id) {
    case 'tool_table': openToolTable(o); return;
    case 'storm_mast': if (o.job) { give('storm_cell', o.job.n); delete o.job; sfx('ready'); } else toast('Quiet. It is waiting for bad weather.', o.id); return;
    case 'tempo_coil': { const busy = near4(objs(), x, y, 4).map(([, q]) => q).filter(q => q.job && q.id !== 'planter' && abs() < q.job.end); if (!busy.length) { toast('No machine is working within four tiles.', o.id); return; } if (countInv('storm_cell') < 1) { toast('It needs a Storm Cell.', 'storm_cell'); return; } takeFrom(S.inv, 'storm_cell', 1); for (const q of busy) q.job.end = abs(); shake = 6; sfx('thunder'); fx.burst(x * T + 8, y * T, ['#9ff', '#fff'], 40, 3); hudDirty = 1; return; }
    case 'cloud_jar': if (!o.full) { toast('Empty. Leave it out in the rain.', o.id); return; } o.full--; for (const s of Object.values(soil())) s.w = 1; sfx('water'); fx.burst(x * T + 8, y * T - 8, ['#cfe8ff', '#8ac0ff', '#fff'], 50, 3.4); toast(`The whole field is watered. ${o.full} left in the jar.`, o.id); return;
    case 'season_dome': feedDevice(o, 'storm_cell', 10, 'a Storm Cell'); return;
    case 'golem_farmhand': feedDevice(o, 'storm_cell', 14, 'a Storm Cell'); return;
    case 'crab_porter': { const t = S.inv.find(s => s && ITEMS[s.id].cat === 'trash'); feedDevice(o, t ? t.id : 'nothing', 3, 'a piece of rubbish'); return; }
    case 'monkey_foreman': feedDevice(o, '@fruit', 2, 'a fruit'); return;
    case 'twin_gate': { const L = gatesAt(), to = L.find(([m, a, b]) => !(m === MAP.id && a === x && b === y)); if (!to) { toast('It hums, looking for its twin.', o.id); return; } sfx('secret'); fade(() => { enterMap(to[0], to[1], to[2] + 1, 0); const p = openNear(to[1], to[2] + 1); if (p) { P.x = p[0] * T + 8; P.y = p[1] * T + 12; } }); return; }
  }
}
const near4 = (O, x, y, r) => { const L = []; for (let a = -r; a <= r; a++) for (let b = -r; b <= r; b++) { const o = O[K(x + a, y + b)]; if (o && o.t === 'p') L.push([K(x + a, y + b), o, Math.hypot(a, b)]); } return L.sort((p, q) => p[2] - q[2]); };
const domed = (M, x, y) => near4(M.objs, x, y, 2).some(([, o]) => o.id === 'season_dome' && o.fuel > 0);
const nearChest = (O, x, y) => (near4(O, x, y, 8).find(([, o]) => o.inv) || [])[1];
function reload(o, O, x, y) { // the foreman repeats the last job from the nearest chests
  const L = o.last; if (!L || o.job) return false; const boxes = near4(O, x, y, 10).filter(([, q]) => q.inv).map(([, q]) => q.inv), has = id => boxes.reduce((a, c) => a + countInv(id, c), 0), take = (id, n) => { for (const c of boxes) if (n) n = takeFrom(c, id, n); };
  if (L.out) { const c = CHAINS.find(c => c.m === o.id && c.out === L.out); if (!c || !c.need.every(([w, q]) => has(w) >= q)) return false; c.need.forEach(([w, q]) => take(w, q)); o.job = { out: c.out, n: c.n, q: 0, end: abs() + c.mins * machineSpeed() }; return true; }
  const r = process(o.id, L.in); if (!r || has(L.in) < r.use || r.extra && has(r.extra) < 1) return false; take(L.in, r.use); if (r.extra) take(r.extra, 1); o.job = { out: r.out, n: r.n, q: 0, end: abs() + r.mins * machineSpeed() }; return true;
}
function dawnWork(was) { // runs once each morning, after the crops have grown
  const wet = was === 'storm' || was === 'rain' && chance(.3); let struck = 0;
  for (const id of Object.keys(S.maps)) { const M = S.maps[id], O = M.objs, inside = underRoof(id), all = Object.keys(O).filter(k => O[k].t === 'p');
    for (const k of all) { const o = O[k], [x, y] = unK(k);
      if (o.id === 'storm_mast' && wet && !struck && !inside && !o.job) { struck = 1; o.job = { out: 'storm_cell', n: 1, end: 0 }; }
      if (o.id === 'cloud_jar' && !inside && (was === 'rain' || was === 'storm')) o.full = 3;
      if (o.id === 'season_dome' && o.fuel > 0) o.fuel--;
      if (o.id === 'golem_farmhand' && o.fuel > 0) { o.fuel--; const box = nearChest(O, x, y); if (box) for (let a = -4; a <= 4; a++) for (let b = -4; b <= 4; b++) { const s = M.soil[K(x + a, y + b)]; if (!isRipe(s)) continue; const c = CROPS[s.c]; if (addTo(box.inv, c.id, 1, cropQuality(s.f)) > 0) continue; S.stats.harvest = (S.stats.harvest || 0) + 1; note(c.id); if (c.re) s.g = c.days - c.re; else { delete s.c; delete s.j; s.g = 0; if (countInv(c.seed, box.inv) && inSeason(c, id)) { takeFrom(box.inv, c.seed, 1); s.c = c.id; } } } } }
    for (const k of all) { const o = O[k], [x, y] = unK(k); if (o.id !== 'crab_porter' || !(o.fuel > 0)) continue; o.fuel--; const box = nearChest(O, x, y); if (box) for (const [, q] of near4(O, x, y, 6)) if (q.job && ITEMS[q.id].kind === 'machine' && ITEMS[q.job.out] && abs() >= q.job.end && addTo(box.inv, q.job.out, q.job.n, q.job.q || 0) === 0) { note(q.job.out); delete q.job; startAuto(q); } }
    for (const k of all) { const o = O[k], [x, y] = unK(k); if (o.id !== 'monkey_foreman' || !(o.fuel > 0)) continue; o.fuel--; for (const [, q] of near4(O, x, y, 6)) if (ITEMS[q.id].kind === 'machine') reload(q, O, x, y); }
    if (ef('seep') && !inside) { const m = getMap(id); for (const k in M.soil) { const [x, y] = unK(k); if (DV.some(([a, b]) => m.at(x + a, y + b) === G.WATER)) M.soil[k].w = 1; } } }
  if (ef('dawnripe')) { const F = S.maps.farm.soil, L = Object.keys(F).filter(k => F[k].c && CROPS[F[k].c] && F[k].g < CROPS[F[k].c].days); for (let i = 0; i < 5 && L.length; i++) { const k = L.splice(Math.random() * L.length | 0, 1)[0]; F[k].g += 3; } }
  const tb = homeObjs().find(o => o.id === 'table' && o.dish); if (tb) { const it = ITEMS[tb.dish.id]; delete tb.dish; addBuff(it, 420); }
}
function addBuff(it, t) { const k = it.buff.slice(0, 3), v = +it.buff.slice(3), val = { spd: v * 4, atk: v * 5, def: v * 3, nrg: v }[k] || v; S.buffs = S.buffs.filter(b => b.k !== k); S.buffs.push({ k, v: val, t, id: it.id }); dirtyEff(); }
// ---- inventions you hold
function useGadget(it) {
  const wet = DV.some(([a, b]) => MAP.at(tileP()[0] + a, tileP()[1] + b) === G.WATER); if (it.id === 'outboard_motor') { useMotor(wet); return; } if (it.id === 'diving_hood') { useHood(wet); return; } if (it.id === 'export_seal') { useSeal(); return; }
  const [tx, ty] = target(), k = K(tx, ty), s = soil()[k], o = objs()[k], [dx, dy] = DV[P.dir];
  switch (it.id) {
    case 'grafting_knife': {
      if (!s || !s.c) { toast('Face a plant.', it.id); return; } const c = CROPS[s.c];
      if (!S.cut) { if (!isRipe(s)) { toast('Take the cutting from a ripe plant.', it.id); return; } if (c.req || c.kind === 'X') { toast(`${c.n} will not be cut.`, c.id); return; } S.cut = c.id; if (c.re) s.g = c.days - c.re; else { delete s.c; s.g = 0; } sfx('cut'); toast(`You have a cutting of ${c.n}. Join it to another plant.`, c.id); return; }
      if (s.j) { toast('That one already carries a graft.', it.id); return; } if (s.c === S.cut) { toast('It needs a different kind of plant.', it.id); return; } if (isRipe(s) && !c.re) { toast('Too late in its life. Pick a younger plant.', it.id); return; } s.j = S.cut; s.jg = 0; s.jn = 3; S.cut = null; sfx('plant'); fx.burst(tx * T + 8, ty * T + 4, ['#8d6', '#fff'], 12); toast(`${c.n} now carries ${CROPS[s.j].n} too.`, s.j); return; }
    case 'potting_trowel': {
      if (S.potted) { if (S.potted.tree) { if (o || s || !canTill(tx, ty) || !['farm', 'coral', 'city'].includes(MAP.id)) { toast('Set the tree on open ground on your own land.', it.id); return; } objs()[k] = S.potted.tree; } else { if (!s || s.c) { toast('Set it into empty tilled soil.', it.id); return; } const c = CROPS[S.potted.soil.c]; if (!inSeason(c) && !domed({ objs: objs() }, tx, ty)) { toast(`${c.n} will not live here in this season.`, c.id); return; } soil()[k] = { ...S.potted.soil, w: s.w }; } S.potted = null; sfx('plant'); return; }
      if (s && s.c) { S.potted = { soil: s }; soil()[k] = { g: 0, w: s.w }; } else if (o && o.t === 'ftree' && o.g < 13) { S.potted = { tree: o }; delete objs()[k]; } else { toast('Face a growing plant or a young fruit tree.', it.id); return; } useEnergy(3); sfx('dig'); toast('Up it comes, roots and all.', it.id); return; }
    case 'vine_grapple': {
      const [px, py] = tileP(); let i = 1; while (i <= 9 && [G.WATER, G.LAVA].includes(MAP.at(px + dx * i, py + dy * i))) i++; const gx = px + dx * i, gy = py + dy * i; if (i < 2 || i > 9 || solid(gx, gy)) { toast(i < 2 ? 'Face open water.' : 'Nothing over there to hold on to.', it.id); return; } if (!MAP.dun && MAP.exits.length && !reachable(MAP, gx, gy)) { toast('There would be no way back.', it.id); return; }
      if (!useEnergy(4)) return; sfx('cast'); for (let q = 0; q < i * 4; q++) fx.ps.push({ x: P.x + dx * q * 4, y: P.y - 10 + dy * q * 4, vx: 0, vy: .05, c: '#5a9a3a', t: 0, l: 26, g: 0, s: 1 }); P.x = gx * T + 8; P.y = gy * T + 12; P.inv = Math.max(P.inv, .6); return; }
    case 'hornbill_whistle': { if (!outdoor()) { toast('She will not fly indoors.', it.id); return; } if (S.birdDay !== S.days) { S.birdDay = S.days; S.birdN = 0; } if (S.birdN >= 3) { toast('She is resting. Try again tomorrow.', it.id); return; } if (scout) return; let g = null, bd = 1e9; for (const q in objs()) if (objs()[q].t === 'forage') { const [x, y] = unK(q), d = dist(x * T, y * T, P.x, P.y); if (d < bd) { bd = d; g = [x, y]; } } if (!g) { toast('She circles twice and comes back with nothing.', it.id); return; } S.birdN++; sfx('wild_hornbill'); scout = { t: 0, x: P.x, y: P.y, gx: g[0] * T + 8, gy: g[1] * T + 4, kx: g[0], ky: g[1] }; return; }
    case 'yesterday_glass': if (S.glassDay && S.days - S.glassDay < 7) { toast(`The sand is still settling. ${7 - S.days + S.glassDay} days.`, it.id); return; } if (S.time < 610) { toast('It is too early in the day for that.', it.id); return; } if (countInv('storm_cell') < 1) { toast('It needs a Storm Cell.', 'storm_cell'); return; } takeFrom(S.inv, 'storm_cell', 1); S.glassDay = S.days; S.time -= 240; hudDirty = 1; sfx('secret'); fx.burst(P.x, P.y - 10, ['#ffe6a0', '#b9f', '#fff'], 40, 2.6); toast('The sun steps back.', it.id); return;
  }
}
function throwDecoy() { const [dx, dy] = DV[P.dir]; useHeld(); decoy = { x: P.x + dx * 22, y: P.y + dy * 22, t: 12 }; if (!canStand(decoy.x, decoy.y)) { decoy.x = P.x; decoy.y = P.y; } sfx('place_soft'); }
function graftDay(s) { if (s.j && s.w && s.jg < CROPS[s.j].days) s.jg++; }
function graftPick(s, x, y) { if (!s.j || s.jg < CROPS[s.j].days) return false; give(s.j, 1, cropQuality(s.f)); s.jg = 0; if (--s.jn <= 0) { delete s.j; delete s.jg; delete s.jn; } gainXP('farming', 10); sfx('harvest'); fx.burst(x * T + 8, y * T + 6, ['#f7a', '#fe8'], 8); return true; }
const graftRipe = s => s && s.j && s.jg >= CROPS[s.j].days;
// ---- drawing
function drawPowers(put, g) {
  for (const h of hazards) addLight(h.x, h.y, 30, 'ff8a40', .8); if (decoy) put(decoy.y, () => { shadow(decoy.x, decoy.y, 10); g.drawImage(icon('wayang_decoy'), Math.round(decoy.x - 8 - camX), Math.round(decoy.y - 17 + Math.sin(clock * 9) - camY)); });
  if (scout) put(1e6, () => { const f = Math.sin(clock * 22) > 0, x = Math.round(scout.x - camX), y = Math.round(scout.y - 34 - camY); g.fillStyle = '#201c24'; g.fillRect(x - 5, y, 10, 4); g.fillRect(x - 9, y + (f ? -3 : 3), 18, 2); g.fillStyle = '#fff'; g.fillRect(x - 5, y + 3, 4, 1); g.fillStyle = '#f0a830'; g.fillRect(x + (scout.t > 1.1 ? -9 : 5), y, 4, 2); });
  if (MAP.dun && ef('ladder') && MAP.ladderRock && objs()[MAP.ladderRock]) { const [x, y] = unK(MAP.ladderRock); addLight(x * T + 8, y * T + 8, 30, 'ffe27a', .7 + Math.sin(clock * 3) * .3); put(y * T + 15, () => { if (clock % 1 < .5) sparkle(x * T + 8, y * T + 3, 3); }); }
  const w = heldItem(); if (w && w.pw === 'dawn') addLight(P.x, P.y - 8, 110, 'fff0c0', .8);
}
const leftText = o => { const m = o.job.end - abs(); return m > 1440 ? Math.ceil(m / 1440) + 'd' : m > 60 ? Math.ceil(m / 60) + 'h' : Math.max(1, Math.ceil(m)) + 'm'; };
