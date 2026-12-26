// ---------- lifting, moving and scattering ----------
// Anything somebody put on the farm can be lifted with an axe or a pickaxe and set down again. Small things become an item. Whole buildings are moved overnight by Miles, from her workshop.
// What grew or fell there by itself is an obstacle: it breaks, and it wants the right tool.
const fixSprite = () => ({
  fx_lamp: lampSprite, fx_cart: () => propSpr('cart', 0), fx_hay: () => propSpr('hay', 0), fx_mail: mailSprite, fx_crate: crateSprite, fx_bed: () => houseSprite({ k: 'bed' }), fx_kitchen: () => houseSprite({ k: 'kitchen' }), fx_calendar: () => houseSprite({ k: 'calendar' }), fx_album: () => houseSprite({ k: 'album' }),
}), fixCv = id => fixSprite()[id]();
for (const [id, n, wide, x, d] of [
  ['fx_lamp', 'Lamp Post', 1, { light: 1 }, 'Lights up the ground around it after dark.'], ['fx_cart', 'Harvest Cart', 2, {}, 'Grandfather painted the wheels once a year.'], ['fx_hay', 'Hay Bale', 2, {}, 'Smells of the last dry season.'],
  ['fx_mail', 'Letter Box', 1, { home: 1 }, 'Letters wait inside, wherever on the farm it stands.'], ['fx_crate', 'Shipping Crate', 2, { home: 1 }, 'What goes in is sold overnight. It works anywhere on the farm.'],
  ['fx_bed', 'My Bed', 2, { kit: 'bed', deep: 3 }, 'Set it down at home to sleep in it.'], ['fx_kitchen', 'My Kitchen', 4, { kit: 'kitchen', deep: 1 }, 'Set it down at home to cook on it.'], ['fx_calendar', 'Tide Calendar', 1, { kit: 'calendar', wall: 1 }, 'Hang it on the back wall at home.'], ['fx_album', 'Decorating Book', 1, { kit: 'album', wall: 1 }, 'Hang it on the back wall at home. It holds your furniture and wallpaper.'],
]) item(n, 'fixture', 1, ['rock', '888', 'aaa'], d, { id, place: 1, fix: 1, noSell: 1, wide, src: 'Lift it with an axe or a pickaxe', ...x });

// ---- the house kit: where the bed, the kitchen and the two things on the wall stand. 0 means it is in the bag
const KIT = { bed: { w: 2, d: 3 }, kitchen: { w: 4, d: 1 }, calendar: { w: 1, d: 1 }, album: { w: 1, d: 1 } }, kitAt = (k, x, y) => S && S.kit && S.kit[k] !== undefined ? S.kit[k] : [x, y];
const inRect = (b, x, y) => x >= b.x && x < b.x + b.w && y <= b.y && y > b.y - b.d;
function kitNo(k, x, y) {
  const q = KIT[k], wall = ITEMS['fx_' + k].wall, O = objs(), [px, py] = tileP(), D = MAP.door; if (MAP.id !== 'house') return 'That belongs inside your house.';
  if (wall) return y === 3 && MAP.at(x, 3) === G.HWALL && !O[K(x, 3)] && !MAP.blds.some(b => inRect(b, x, 3)) ? null : 'That hangs on the back wall. Face an empty bit of it.';
  for (let b = 0; b < q.d; b++) for (let a = 0; a < q.w; a++) { const X = x + a, Y = y - b; if (MAP.at(X, Y) !== G.FLOOR || O[K(X, Y)] || MAP.blds.some(b => inRect(b, X, Y)) || X === px && Y === py || X === D[0] && Y >= D[1]) return 'No room there.'; } return null;
}
const refreshHouse = () => { const m = getHouse(); if (S.map === 'house') MAP = m; refreshLights(); hudDirty = 1; };

// ---- the two farm buildings that came with the land
const SITE = { home: [9, 11], glass: [24, 11] }, siteOf = k => (S && S.site || {})[k] || SITE[k], homeStep = (dx = 0, dy = 0) => { const [x, y] = siteOf('home'); return [x + 3 + dx, y + 1 + dy]; };
function resite(m) { // the land is laid out first and the buildings moved after, so the greenery never changes
  if (m.id !== 'farm' || !S) return m;
  for (const b of m.blds) { const s = siteOf(b.k), d = SITE[b.k]; if (!d || s[0] === b.x && s[1] === b.y) continue; for (let j = 0; j < b.d; j++) for (let i = 0; i < b.w; i++) m.solidSet.delete(K(b.x + i, b.y - j)); m.set(b.x + b.door, b.y + 1, G.GRASS); [b.x, b.y] = s; for (let j = 0; j < b.d; j++) for (let i = 0; i < b.w; i++) m.solidSet.add(K(b.x + i, b.y - j)); m.set(b.x + b.door, b.y + 1, G.DIRT); }
  const gone = S.gone || {}; m.props = m.props.filter(p => { if (!gone[K(p.tx, p.ty)] && !m.blds.some(b => inRect(b, p.tx, p.ty))) return true; for (let i = 0; i < propW(p); i++) if (!m.blds.some(b => inRect(b, p.tx + i, p.ty))) m.solidSet.delete(K(p.tx + i, p.ty)); return false; }); return m;
}
const propW = p => p.k === 'log' || p.k === 'cart' ? 2 : 1;
// the lamp, the cart, the hay, the fence, the letter box and the crate become things of their own, once per farm
function firstFixtures() {
  if (S.flags.fixtures || MAP.id !== 'farm') return; S.flags.fixtures = 1; const O = objs(), free = (x, y, w) => { for (let i = 0; i < w; i++) { const o = O[K(x + i, y)]; if (SOLIDG.has(MAP.at(x + i, y)) || MAP.solidSet.has(K(x + i, y)) || farmBld(x + i, y) || soil()[K(x + i, y)] || o && ['p', 'px', 'ftree', 'big', 'bigp'].includes(o.t)) return false; } return true; };
  const put = (id, x, y) => { const w = ITEMS[id].wide || 1; for (let r = 0; r < 9; r++) for (let b = -r; b <= r; b++) for (let a = -r; a <= r; a++) if (Math.max(Math.abs(a), Math.abs(b)) === r && free(x + a, y + b, w)) { setSpan(O, x + a, y + b, { t: 'p', id }); return; } };
  put('fx_crate', 17, 11); put('fx_mail', 8, 12); put('fx_lamp', 19, 11); put('fx_cart', 21, 12); put('fx_hay', 32, 11); for (let x = 8; x < 34; x++) if (x !== 20 && x !== 21 && MAP.at(x, 6) === G.GRASS && free(x, 6, 1)) O[K(x, 6)] = { t: 'p', id: 'fence' }; refreshLights();
}

// ---- what is standing on a tile, and may it be lifted
const NATURAL = { bush: 'axe', bigbush: 'axe', fern: 'axe', hedge: 'axe', log: 'axe', boulder: 'pick' }, natAt = (x, y) => MAP.id === 'farm' ? (MAP.props || []).find(p => NATURAL[p.k] && p.ty === y && x >= p.tx && x < p.tx + propW(p)) : null;
function movableAt(x, y) {
  if (MAP.room || MAP.dun) return null; const q = anchorAt(objs(), x, y); if (q) { const [o, X, Y] = q; return o.t === 'p' && ITEMS[o.id] ? { t: 'p', o, x: X, y: Y } : o.t === 'd' ? { t: 'd', o, x: X, y: Y } : null; }
  if (MAP.id === 'house') { const b = MAP.blds.find(b => KIT[b.k] && inRect(b, x, y)); return b ? { t: 'kit', b } : null; }
  if (MAP.id === 'farm') { const f = farmBld(x, y); if (f) return { t: 'big', f, n: BUILDS[f.k].n, w: BUILDS[f.k].w, d: BUILDS[f.k].d }; const b = MAP.blds.find(b => SITE[b.k] && inRect(b, x, y)); if (b) return { t: 'big', b, n: b.k === 'home' ? 'your house' : 'the greenhouse', w: b.w, d: b.d }; } return null;
}
let toldAt = -99;
{ const plain = hitObj; hitObj = function (x, y, tool, pow) {
  if (tool !== 'axe' && tool !== 'pick' || MAP.room || MAP.dun) return plain(x, y, tool, pow); const cx = x * T + 8, cy = y * T + 8, m = movableAt(x, y);
  if (m && m.t === 'kit') { const k = m.b.k; (S.kit = S.kit || {})[k] = 0; sfx('chop'); fx.burst(cx, cy, ['#d8a060', '#a86a34'], 8); refreshHouse(); dropItem(cx, Math.max(cy, 4 * T + 10), 'fx_' + k); return true; }
  if (m && m.t === 'd') { const { o } = m; sfx('chop'); fx.burst(cx, cy, ['#d8a060', '#a86a34'], 6); startDeco(null); if (o.top) { const t = o.top; delete o.top; backIn(...t); } else { clearSpan(objs(), m.x, m.y); backIn(o.id, o.r); } return true; }
  if (m && m.t === 'big') { sfx('chop'); fx.burst(cx, cy, ['#d8a060', '#a86a34'], 4); if (!(clock - toldAt < 6)) { toldAt = clock; toast(`Miles the carpenter can move ${m.f ? 'the ' + m.n : m.n}. Ask at the workshop.`, 'wood'); } return true; }
  const p = !m && natAt(x, y); if (p) { if (NATURAL[p.k] !== tool) return false; p.hits = (p.hits || 0) + pow; sfx(tool === 'pick' ? 'mine' : 'chop'); fx.burst(cx, cy, tool === 'pick' ? ['#bbb', '#888'] : ['#6b4', '#a86'], 6); if (p.hits >= (p.k === 'log' || p.k === 'boulder' ? 5 : 2)) { (S.gone = S.gone || {})[K(p.tx, p.ty)] = 1; MAP.props = MAP.props.filter(q => q !== p); for (let i = 0; i < propW(p); i++) MAP.solidSet.delete(K(p.tx + i, p.ty)); if (p.k === 'boulder') dropItem(cx, cy, 'stone', ri(4, 7)); else if (p.k === 'log') dropItem(cx, cy, 'wood', ri(6, 9)); else dropItem(cx, cy, 'plant_fiber', ri(2, 4)); sfx('break'); } return true; }
  return plain(x, y, tool, pow);
}; }

// ---- a tap uses a thing, holding the button with an axe or a pickaxe in hand lifts it
let tapOn = null; const whackTool = () => { const t = heldItem(); return t && (t.tool === 'axe' || t.tool === 'pick') ? t : null; };
{ const plain = primary; primary = function (first) {
  if (deco || uiOpen || warping || fishing || !whackTool() || MAP.room || MAP.dun) { tapOn = null; return plain(first); }
  if (tapOn) { if (clock - tapOn.at < .4 || P.swing > 0 || actCd > 0) return; tapOn.done = 1; if (!first) useTool(whackTool(), ...target(), 1); return; }
  if (first && !(P.swing > 0) && actCd <= 0) { const m = movableAt(...target()), i = m && interactInfo(); if (i && i.p && i.label !== 'Talk' && i.label !== 'Pet') { tapOn = { at: clock, i }; if (!S.flags.liftTip) { S.flags.liftTip = 1; toast('Tap to use it. Hold the button to lift it.', 'wood'); } return; } }
  return plain(first);
}; }
function moveTick() { if (!tapOn || input.a) return; const t = tapOn; tapOn = null; if (!t.done && !uiOpen && !warping) { t.i.fn(); actCd = .22; } }

// ---- moving a building. Miles's crew does it overnight: the player looks over the farm, picks the spot, and the job waits in S.move until morning
let lift = null; // while choosing: { f or b, n, w, d, back, to }. P is only the eye over the farm and is not drawn
const moveList = () => [...getMap('farm').blds.filter(b => SITE[b.k]).map(b => ({ key: b.k, b, n: b.k === 'home' ? 'your house' : 'the greenhouse', w: b.w, d: b.d })), ...S.blds.map((f, i) => ({ key: i, f, n: 'the ' + BUILDS[f.k].n, w: BUILDS[f.k].w, d: BUILDS[f.k].d }))], moveJob = () => S.move ? moveList().find(m => m.key === S.move.key) : null;
function liftBar() { let e = $('#deco'); if (!lift) { if (e) e.remove(); return; } if (!e) { e = h('div', { id: 'deco' }); $('#hud').append(e); } e.replaceChildren(h('span', { role: 'status' }, `Where should ${lift.n} go?`), btn('Never mind', () => stopLift())); }
function startLift(m) { const hm = MAP.dun && DUN[MAP.dun].home, back = hm ? [hm[0], hm[1] * T + 8, hm[2] * T + 8, 0] : [S.map, P.x, P.y, P.dir]; closeUI(1); fade(() => { P.ride = 0; const at = m.f || m.b; enterMap('farm', at.x + (m.w >> 1), at.y + 2, 0); lift = Object.assign({}, m, { back }); $('#toasts').replaceChildren(); input.a = input.aNew = 0; actCd = .4; liftBar(); hudDirty = 1; }); }
function stopLift(quiet) { if (!lift) return; const [id, x, y, d] = lift.back; lift = null; liftBar(); hudDirty = 1; if (quiet) return; fade(() => { enterMap(id, x / T | 0, y / T | 0, d); P.x = x; P.y = y; }); }
const liftSpot = () => [Math.floor(P.x / T) - (lift.w >> 1), Math.floor(P.y / T) + (lift.d >> 1)];
function liftNo(x, y, m = lift) {
  const { w, d, f, b } = m, M = getMap('farm'), O = objsOf('farm'), So = S.maps.farm.soil, mine = (X, Y) => f ? farmBld(X, Y) === f : inRect(b, X, Y); if (x === (f || b).x && y === (f || b).y) return 'It stands there already.';
  for (let j = 1 - d; j <= 1; j++) for (let i = 0; i < w; i++) { const X = x + i, Y = y + j, k = K(X, Y), o = O[k], g = M.at(X, Y); if (SOLIDG.has(g) || g === G.PLANK) return 'It needs dry, open ground.'; if (o && ['p', 'px', 'ftree', 'big', 'bigp'].includes(o.t) || So[k] && So[k].c) return 'Something is in the way.'; if (!mine(X, Y) && (M.solidSet.has(k) || farmBld(X, Y) || lotAt(X, Y)) || mystTile(X, Y)) return 'Something is in the way.'; if (M.exits.some(e => X >= e.x - 1 && X <= e.x + e.w && Y >= e.y - 1 && Y <= e.y + e.h)) return 'That would block the road.'; }
  for (let i = 0; i < w; i++) { const X = x + i, Y = y - d; if (!mine(X, Y) && (farmBld(X, Y) || M.blds.some(q => SITE[q.k] && inRect(q, X, Y)))) return 'That would block a door.'; } return null;
}
function setLift() { const [x, y] = liftSpot(), no = liftNo(x, y); actCd = .3; if (no) { toast(no); sfx('no'); return; } S.move = { key: lift.key, x, y }; sfx('place'); toast(`Miles will move ${lift.n} tonight.`, 'wood'); stopLift(); }
function liftTick(dt, f) { // arrows and the stick slide the outline, a tap or click sends it there, a tap on it says yes
  if (MAP.id !== 'farm') { stopLift(1); return; } if (actCd > 0) actCd -= dt; let mx = input.mx, my = input.my; const l = Math.hypot(mx, my); if (l > 1) { mx /= l; my /= l; }
  if (mx || my) lift.to = null; else if (lift.to) { mx = (lift.to[0] - P.x) / 24; my = (lift.to[1] - P.y) / 24; const q = Math.hypot(mx, my); if (q < .06) { [P.x, P.y] = lift.to; lift.to = null; mx = my = 0; } else if (q > 1.6) { mx *= 1.6 / q; my *= 1.6 / q; } }
  P.x = clamp(P.x + mx * 3 * f, T, (MAP.w - 1) * T); P.y = clamp(P.y + my * 3 * f, T, (MAP.h - 1) * T); P.mv = 0; if (input.aNew && actCd <= 0) setLift(); input.aNew = 0;
}
function liftTap(wx, wy) { const [x, y] = liftSpot(), X = wx / T | 0, Y = wy / T | 0; if (!lift.to && X >= x && X < x + lift.w && Y <= y && Y > y - lift.d - 1) { if (actCd <= 0) setLift(); } else lift.to = [X * T + 8, Y * T + 8]; }
function drawLift(g) { if (uiOpen) return; const [x, y] = liftSpot(), { w, d, f, b } = lift, c = f ? buildSprite(f.k, f.lv || 1) : houseSprite(b); g.fillStyle = liftNo(x, y) ? 'rgba(232,70,50,.45)' : 'rgba(120,230,130,.4)'; g.fillRect(x * T - camX, (y + 1 - d) * T - camY, w * T, d * T); g.globalAlpha = .7; g.drawImage(c, x * T - 4 - camX, (y + 1) * T - c.height + 2 - camY); g.globalAlpha = 1; }
// pegs and string mark the chosen spot until morning
function drawPegs(put, g) {
  const m = !lift && moveJob(); if (!m) return; const { x, y } = S.move, X = x * T, Y = (y + 1 - m.d) * T, W = m.w * T, H = m.d * T; put(Y, () => { g.fillStyle = 'rgba(255,240,200,.75)'; g.fillRect(X + 2 - camX, Y - 3 - camY, W - 4, 1); g.fillRect(X + 2 - camX, Y - camY, 1, H - 4); g.fillRect(X + W - 3 - camX, Y - camY, 1, H - 4); });
  put(Y + H, () => { g.fillStyle = 'rgba(255,240,200,.75)'; g.fillRect(X + 2 - camX, Y + H - 7 - camY, W - 4, 1); }); for (const [a, b] of [[X + 1, Y], [X + W - 4, Y], [X + 1, Y + H - 4], [X + W - 4, Y + H - 4]]) put(b + 4, () => { g.fillStyle = '#6a4426'; g.fillRect(a - camX, b - 6 - camY, 3, 10); g.fillStyle = '#d8433a'; g.fillRect(a - camX, b - 6 - camY, 3, 3); });
}
function dawnMove() {
  if (!S.move) return []; const { x, y } = S.move, m = moveJob(); if (!m) { S.move = null; return []; } if (liftNo(x, y, m)) return [`Miles could not move ${m.n}. Something is standing between the pegs. Clear it and it will be done tomorrow, or choose another spot at the workshop.`];
  const O = objsOf('farm'), So = S.maps.farm.soil; for (let j = 1 - m.d; j <= 1; j++) for (let i = 0; i < m.w; i++) { delete O[K(x + i, y + j)]; delete So[K(x + i, y + j)]; }
  if (m.f) { m.f.x = x; m.f.y = y; } else (S.site = S.site || {})[m.b.k] = [x, y]; S.move = null; for (const id of ['farm', 'house', 'greenhouse']) delete MAPS[id]; for (const k in gcache) if (k.startsWith('farm')) delete gcache[k]; if (MAP.id === 'farm') MAP = getMap('farm'); return [`Miles's crew came in the night. ${cap(m.n)} ${m.b && m.b.k === 'home' ? 'has moved, with you asleep in it' : 'stands in its new place'}.`];
}
function openMoves() {
  const j = moveJob(); panel({ title: 'Move a building', icon: 'wood', cls: 'small', body: [h('p', null, j ? `The crew is booked tonight for ${j.n}. They move one building a night.` : 'Choose a building, then show the crew where it should go. It will be there in the morning. Moving is free.'),
    h('div', { class: 'choices' }, moveList().map(m => h('button', { type: 'button', onclick: () => startLift(m) }, h('b', null, cap(m.n)), j && j.key === m.key ? h('span', null, 'Moving tonight. Tap to choose another spot.') : null)))], foot: [j ? btn('Call it off', () => { S.move = null; openMoves(); }) : null, btn('Back', () => openCarpenter(1))] });
}

// ---- setting a fixture down, and drawing it
{ const plain = placeItem; placeItem = function (x, y) {
  const it = heldItem(); if (!it.fix) return plain(x, y); if (it.kit) { if (it.wall && y === 4) y = 3; const no = kitNo(it.kit, x, y); if (no) { toast(no, it.id); sfx('no'); return; } (S.kit = S.kit || {})[it.kit] = [x, y]; useHeld(); sfx('place'); refreshHouse(); return; }
  if (it.home && MAP.id !== 'farm') { toast('That belongs on your farm.', it.id); return; } return plain(x, y);
}; }
{ const plain = interactInfo; interactInfo = function () {
  if (!uiOpen && MAP && MAP.id === 'farm' && !lift) { const [tx, ty] = target(), [px, py] = tileP(); for (const [x, y] of [[tx, ty], [px, py], [px, py - 1]]) { const q = anchorAt(objs(), x, y), id = q && q[0].t === 'p' && q[0].id; if (id === 'fx_crate') return { label: 'Ship', p: 1, fn: () => openShipping() }; if (id === 'fx_mail') return { label: 'Mail', p: 1, fn: openMail }; } }
  return lift ? { label: 'Put it here', p: 1, fn: setLift } : plain();
}; }
const fixPic = (g, id, x, y) => { const it = ITEMS[id], c = fixCv(id); g.drawImage(c, it.kit ? x * T - 4 - camX : Math.round(x * T + it.wide * 8 - c.width / 2) - camX, it.wall ? (y + 1) * T - c.height + 1 - camY : (y + 1) * T - c.height - camY); };
function drawFix(put, g, o, it, x, y) {
  if (it.light) addLight(x * T + 8, y * T - 6, 70, 'ffb860'); put(y * T + 14, () => { shadow((x + it.wide / 2) * T, y * T + 14, it.wide * 16); fixPic(g, o.id, x, y); if (o.id === 'fx_mail' && S.mail.length) bubbleText(x * T + 8, y * T - 12 + Math.round(Math.sin(clock * 4) * 1.5), '!'); });
}
function drawFixGhost(g, it, x, y) { if (it.wall && y === 4) y = 3; if (it.kit) { const q = KIT[it.kit]; g.fillStyle = kitNo(it.kit, x, y) ? 'rgba(232,70,50,.45)' : 'rgba(120,230,130,.4)'; g.fillRect(x * T - camX, (y + 1 - q.d) * T - camY, q.w * T, q.d * T); } g.globalAlpha = .6; fixPic(g, it.id, x, y); g.globalAlpha = 1; }

// ---- things lying on the ground. A pile breaks into single pieces that fly apart, and nothing jumps into the bag until it has lain there a moment
const dropSolid = (x, y) => { const a = x / T | 0, b = y / T | 0; return SOLIDG.has(MAP.at(a, b)) || MAP.solidSet.has(K(a, b)); };
function dropItem(x, y, id, n = 1, q = 0) {
  const m = Math.min(n, 40), reach = n > 1 ? 9 + Math.sqrt(n) * 9 : 6, hold = n >= 8 ? 2.4 : n > 1 ? 1.8 : 1.1; let left = n;
  for (let i = 0; i < m; i++) { const k = Math.ceil(left / (m - i)), a = Math.random() * TAU, r = reach * Math.sqrt(Math.random()); left -= k; drops.push({ x, y: y + rnd(-1, 2), id, n: k, q, z: 8, vz: rnd(1.5, 2.2), vx: Math.cos(a) * r / 27, vy: Math.sin(a) * r * .7 / 27, t: 0, hold, day: S && S.days }); }
}
function flyDrop(d, f) { if (!(d.z > 0 || d.vz > 0)) return; d.vz -= .16 * f; d.z = Math.max(0, d.z + d.vz * f); if (!d.z) d.vz = 0; if (d.vx || d.vy) { const x = d.x + d.vx * f, y = d.y + d.vy * f; if (dropSolid(x, y) && !dropSolid(d.x, d.y)) d.vx = d.vy = 0; else { d.x = x; d.y = y; } } }
// what was left lying about is still there when you come back, until the next morning. Furniture and fixtures wait for ever
let dropsOf = null; const keeps = id => !!(ITEMS[id] && (ITEMS[id].place || ITEMS[id].noSell || ITEMS[id].cat === 'tool')), packDrops = () => drops.sort((a, b) => keeps(b.id) - keeps(a.id)).slice(0, 300).map(d => [Math.round(d.x), Math.round(d.y), d.id, d.n, d.q || 0, d.day === undefined ? S.days : d.day]);
function stashDrops() { if (!S || dropsOf !== S || !MAP || MAP.dun || !S.map || S.map === 'dun') return; const L = packDrops(); S.left = S.left || {}; if (L.length) S.left[S.map] = L; else delete S.left[S.map]; }
function layDrops(id) { dropsOf = S; for (const [x, y, i, n, q, day] of (S.left || {})[id] || []) if (ITEMS[i] && (keeps(i) || day === S.days)) { const [X, Y] = dropSolid(x, y) ? openNear(x / T | 0, y / T | 0).map(v => v * T + 8) : [x, y]; drops.push({ x: X, y: Y, id: i, n, q, day, z: 0, vz: 0, t: 1, hold: .8 }); } }
{ const plain = enterMap; enterMap = function (id, x, y, d) { stashDrops(); stopLift(1); tapOn = null; plain(id, x, y, d); layDrops(id); firstFixtures(); if (S.over && S.over.length && typeof openSpill === 'function') later(openSpill); }; }
{ const plain = enterFloor; enterFloor = function (id, f) { stashDrops(); plain(id, f); dropsOf = S; }; }
