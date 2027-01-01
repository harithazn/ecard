// ---------- the drone: the last thing in the row from the watering can to doing nothing at all ----------
// Its station stands on the farm or in the greenhouse. On the placed object: water (plants that it can still water), fert { id, n }, fuel (days of flying left), flew (the last day that it flew)
const DRONE = { id: 'drone_station', tank: 600, per: 3, sack: 60, cell: 14, most: 28, from: 370, high: 24, pad: 34, mid: 19, speed: 78 }; ITEMS[DRONE.id].wide = 2; // mid: where the tower stands in its two tiles, the sack is on the left
const droneKinds = () => Object.values(ITEMS).filter(i => i.kind === 'fert' && inTwo(i.id));
const droneWet = id => !underRoof(id) && /rain|storm/.test(S.weather);
const droneFeeds = o => o.fert && o.fert.n > 0, dronePower = o => (o.fuel || 0) > 0 || o.flew === S.days;
const droneWants = (o, s, rain) => s && s.c && (!s.w && !rain && o.water > 0 || !s.f && droneFeeds(o) && CROPS[s.c] && s.g < CROPS[s.c].days);
const droneLacks = o => !dronePower(o) ? 'fuel' : !(o.water > 0) ? 'water' : o.fert && o.fert.n < 1 ? 'fert' : '';
const droneLevel = o => o.water > 0 ? clamp(Math.ceil(o.water / DRONE.tank * 4), 1, 4) : 0;
function droneNext(id, o, x, y, taken) { // the nearest plant that still needs something
  const So = S.maps[id].soil, rain = droneWet(id); let best = 0, near = 1e9; if (!dronePower(o)) return 0;
  for (const k in So) { if (!droneWants(o, So[k], rain) || taken && taken.has(k)) continue; const [a, b] = unK(k), d = (a - x) ** 2 + (b - y) ** 2; if (d < near) { near = d; best = k; } } return best;
}
function droneDo(id, o, k) { // what it does above one plant. It tells what it used
  const s = S.maps[id].soil[k], did = { w: 0, f: '' }; if (!droneWants(o, s, droneWet(id))) return did; if (o.flew !== S.days) { o.fuel--; o.flew = S.days; }
  if (!s.w && o.water > 0 && !droneWet(id)) { s.w = 1; o.water--; did.w = 1; S.stats.drone = (S.stats.drone || 0) + 1; } if (!s.f && droneFeeds(o) && s.g < CROPS[s.c].days) { s.f = did.f = o.fert.id; o.fert.n--; } o.st = droneLevel(o); return did;
}
const droneHomes = id => S.maps[id] ? Object.entries(S.maps[id].objs).filter(q => q[1].t === 'p' && q[1].id === DRONE.id) : [];
function droneRest(id, n = 1e9) { for (const [k, o] of droneHomes(id)) { let [x, y] = unK(k), q; for (let i = 0; i < n && (q = droneNext(id, o, x, y)); i++) { droneDo(id, o, q); [x, y] = unK(q); } } } // the work that nobody watches
// ---- the one that you see
let drones = [], droneAt = '', droneMin = 0;
const droneHome = d => [d.hx * T + DRONE.mid, d.hy * T + 14];
function droneMeet() { // one little machine for every station on this map
  const L = droneHomes(MAP.id), was = droneAt === MAP.id ? drones : []; droneAt = MAP.id; drones = L.map(([k, o]) => { const d = was.find(q => q.k === k && q.o === o); if (d) return d; const [hx, hy] = unK(k); return { k, o, hx, hy, x: hx * T + DRONE.mid, y: hy * T + 14, z: DRONE.pad, job: 0, t: 0, face: 'f', flip: 1, up: 0, low: droneLacks(o), b: Math.random() * 9 }; });
}
function droneFly(d, dt) {
  const o = d.o, [hx, hy] = droneHome(d), now = S.time >= DRONE.from && S.time < 1500; d.b += dt; if (d.pause > 0) { d.pause -= dt; return; }
  if (!d.job && now) { const taken = new Set(drones.filter(q => q !== d && q.job).map(q => q.job)), k = droneNext(MAP.id, o, d.x / T - .5, d.y / T - .6, taken); if (k) { d.job = k; if (!d.up) { d.up = 1; d.pause = .5; sfx('load', d.x, d.y); return; } } }
  const [tx, ty] = d.job ? unK(d.job).map((v, i) => v * T + (i ? 11 : 8)) : [hx, hy], dx = tx - d.x, dy = ty - d.y, far = Math.hypot(dx, dy), high = d.job || far > 3 ? DRONE.high + (d.job ? 0 : (DRONE.pad + 6 - DRONE.high) * clamp(1.4 - far / 44, 0, 1)) : DRONE.pad; if (!d.up) return;
  if (far > 2) { const v = Math.min(DRONE.speed * clamp(far / 26, .45, 1) * dt, far); if (Math.abs(d.z - high) < 7 || d.z > high) { d.x += dx / far * v; d.y += dy / far * v; } if (Math.abs(dx) > Math.abs(dy) * 1.1) { d.face = 's'; d.flip = dx < 0 ? -1 : 1; } else d.face = dy < 0 ? 'b' : 'f'; }
  d.z += clamp(high - d.z, -26 * dt, 30 * dt);
  if (far <= 2 && d.job) { const k = d.job, [a, b] = unK(k), did = droneDo(MAP.id, o, k); d.job = 0; d.face = 'f'; if (did.w) { d.drip = .55; sfx('water', d.x, d.y, { lazy: 1 }); } if (did.f) d.grain = .5; d.pause = did.w || did.f ? .34 : 0; const low = droneLacks(o); if (low && low !== d.low) toast({ fuel: 'The drone has no power. It waits at its station.', water: 'The drone has no water. It waits at its station.', fert: 'The drone has no fertilizer left. It goes on with water only.' }[low], DRONE.id); d.low = low; hudDirty = 1; }
  else if (far <= 2 && Math.abs(d.z - DRONE.pad) < 1) { if (d.up) { d.up = 0; d.face = 'f'; sfx('place_soft', d.x, d.y); } d.x = hx; d.y = hy; d.z = DRONE.pad; }
}
{ const plain = update; update = dt => {
  plain(dt); if (!playing || !S || !MAP || uiOpen || warping || MAP.dun) { return; } if (droneAt !== MAP.id) { drones = []; droneMeet(); } for (const d of drones) { if (objs()[d.k] !== d.o) { droneMeet(); break; } } for (const d of drones) { droneFly(d, dt); if (d.drip > 0) { d.drip -= dt; if (chance(.8)) fx.ps.push({ x: d.x + rnd(-5, 5), y: d.y - d.z + 6, vx: rnd(-.1, .1), vy: .5, g: .09, c: pick(['#8ad8f8', '#c8f0ff', '#5ab8e8']), t: 0, l: 15, s: pick([1, 1, 2]) }); } if (d.grain > 0) { d.grain -= dt; if (chance(.6)) fx.ps.push({ x: d.x + rnd(-5, 5), y: d.y - d.z + 9, vx: rnd(-.16, .16), vy: .4, g: .08, c: pick(['#a8d850', '#7a5438', '#e8c860']), t: 0, l: 16, s: 1 }); } }
  const m = Math.floor(S.time); if (m !== droneMin) { const n = m > droneMin ? Math.min(30, m - droneMin) : 1; droneMin = m; if (S.time >= DRONE.from) for (const id in S.maps) if (id !== MAP.id && S.maps[id].soil && Object.keys(S.maps[id].soil).length) droneRest(id, n); }
}; }
TWOTICKS.push(() => { if (!MAP.dun) droneMeet(); return false; });
{ const plain = newDay; newDay = frac => { if (S && S.two) for (const id in S.maps) if (S.maps[id].soil) droneRest(id); drones = []; droneAt = ''; droneMin = 360; return plain(frac); }; } // what it did not finish yesterday it did while you slept
{ const plain = placedCanvas; placedCanvas = (id, st) => { if (id !== DRONE.id || !twoOn) return plain(id, st); const c = two('p/dstation' + (st || 0)); if (!c) return plain(id, st); if (!c.art) c.ax -= DRONE.mid - 8; c.art = 1; c.top = 0; c.left = 0; c.wide = c.width; return c; }; }
const bobOf = d => Math.round(Math.sin(d.b * 5) * 2) / 2;
const droneFan = n => spr('fan' + n, () => { // leaves that spin are not leaves any more: a round blur with two bright streaks running around in it
  const W = 32, H = 22, hi = mk(W, H), g = hi.getContext('2d'); for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const u = (x - 15.5) / 15.6, v = (y - 10.5) / 10.6, e = u * u + v * v; if (e > 1) continue; const a = Math.atan2(v, u) - n * Math.PI / 4, k = Math.cos(a * 2); g.fillStyle = e < .022 ? '#f0c048' : e > .82 ? 'rgba(74,122,52,.72)' : k > .86 ? 'rgba(250,255,226,.86)' : k > .45 ? 'rgba(226,246,190,.72)' : 'rgba(206,236,170,.54)'; g.fillRect(x, y, 1, 1); } const c = fine(hi, 8, 5.5); c.body = 1; return c;
});
festDraw.push((put, g) => {
  for (const d of drones) { if (!inView(d.x, d.y - 20, 60)) continue; const fly = d.up && d.z > DRONE.pad + .5 || d.job || d.up, c = two('p/' + (fly ? 'drone' + d.face : dronePower(d.o) && S.time < 1260 && d.o.water > 0 ? 'dronew' : 'dronez')), fan = (a, b) => { if (fly) for (const s of [-1, 1]) { const f = droneFan((Math.floor(clock * 22) + (s > 0 ? 2 : 0) + b) & 3); g.drawImage(f, half(d.x + s * 12.6 - f.ax - camX), half(d.y - d.z - a - f.ay + bobOf(d) - camY)); } }; if (!c) continue; if (fly && isDark()) addLight(d.x, d.y - d.z, 34, 'bff0ff', .6);
    put(fly && d.job ? d.y + 22 : d.y + 3, () => { const bob = fly ? bobOf(d) : 0; if (fly && Math.hypot(d.x - d.hx * T - DRONE.mid, d.y - d.hy * T - 14) > 14) shadow(d.x, d.y, 24, .24); const X = half(d.x - camX), Y = half(d.y - d.z - c.ay + bob - camY); fan(23, 0); if (d.flip < 0 && d.face === 's') { g.save(); g.translate(X, 0); g.scale(-1, 1); g.drawImage(c, -c.ax, Y); g.restore(); } else g.drawImage(c, half(X - c.ax), Y); fan(13.4, 1); });
    const low = droneLacks(d.o); if (low && !d.up) put(d.y + 24, () => bubbleIcon(d.hx * T + DRONE.mid, d.hy * T - 44 + Math.round(Math.sin(clock * 3)), low === 'fuel' ? 'storm_cell' : low === 'water' ? (bestTool('can') || ITEMS.can_0).id : d.o.fert.id)); }
});
function droneIcon() { // the station with the little one on top of it, for the bag
  const a = hasTwo('p/dstation3') && two('p/dstation3'), b = a && two('p/dronew'); if (!b) return null; const A = a.hi, B = b.hi, N = A.height + B.height - 40, c = mk(N, N), g = c.getContext('2d'); g.imageSmoothingEnabled = false; g.drawImage(A, (N >> 1) + 7 - Math.round(A.width / 2), N - A.height); g.drawImage(B, (N >> 1) + 14 - Math.round(B.width / 2), 0); return c;
}
// ---- what you do with it
const droneSays = o => { const l = droneLacks(o), dry = !!droneNext(MAP.id, o, 0, 0); return l === 'fuel' ? 'It has no power. It wants a Storm Cell.' : l === 'water' ? 'It has no water. Pour some in with your watering can.' : dry ? S.time < DRONE.from ? 'It starts at ten past six.' : 'It is working.' : droneWet(MAP.id) ? 'It is raining. It stays in and watches.' : 'Everything is watered. It is resting.'; };
function dronePour(o) { const can = bestTool('can'); if (!can) { toast('You have no watering can with you.'); return 0; } const room = Math.floor((DRONE.tank - (o.water || 0)) / DRONE.per), n = can.tier > 9 ? room : Math.min(room, Math.floor(S.water)); if (room < 1) { toast('The tank is full.', DRONE.id); return 0; } if (n < 1) { toast('Your watering can is empty.', can.id); sfx('no'); return 0; } if (can.tier < 10) S.water -= n; o.water = (o.water || 0) + n * DRONE.per; if (DRONE.tank - o.water < DRONE.per) o.water = DRONE.tank; o.st = droneLevel(o); hudDirty = 1; sfx('splash'); return n; }
function droneFeed(o, id, n = 1e9) { const F = o.fert && o.fert.n > 0 ? o.fert : { id, n: 0 }; if (F.id !== id) { toast(`There is ${ITEMS[F.id].n} in it. It takes one kind at a time.`, F.id); return 0; } n = Math.min(n, countInv(id), DRONE.sack - F.n); if (n < 1) return 0; takeFrom(S.inv, id, n); F.n += n; o.fert = F; hudDirty = 1; sfx('load'); return n; }
function droneBack(o) { const F = o.fert; if (F && F.n > 0) { const left = addTo(S.inv, F.id, F.n, 0); if (left > 0) { F.n = left; toast('Your bag is full.'); return; } } delete o.fert; hudDirty = 1; sfx('take' in SOUND ? 'take' : 'load'); }
function droneCell(o) { if (countInv('storm_cell') < 1 || (o.fuel || 0) + DRONE.cell > DRONE.most) return 0; takeFrom(S.inv, 'storm_cell', 1); o.fuel = (o.fuel || 0) + DRONE.cell; hudDirty = 1; sfx('load'); return 1; }
function openDrone(o) {
  const h_ = heldItem(); o.st = droneLevel(o); if (h_ && h_.tool === 'can' && (S.water >= 1 || h_.tier > 9) && (o.water || 0) < DRONE.tank - DRONE.per) { swing(h_, .32); const n = dronePour(o); if (n) { pourTo(P.x, P.y - 10, (target()[0]) * T + 8, target()[1] * T - 4, 14); toast(`Water for ${fmt(Math.floor(o.water))} plants.`, DRONE.id); } return; }
  droneBox(o);
}
function droneBox(o) {
  const F = o.fert, kinds = F && F.n > 0 ? [ITEMS[F.id]] : droneKinds(), has = kinds.filter(i => countInv(i.id) > 0), cell = countInv('storm_cell'), fuel = o.fuel || 0, can = bestTool('can'), redo = fn => () => { fn(); droneBox(o); };
  const row = (ic, name, v, m, say, cls, ...b) => h('article', null, ico(ic, 40), h('div', null, h('b', null, name), bar(v, m, cls), h('p', null, say)), h('div', { class: 'buy' }, b.filter(Boolean)));
  panel({ title: ITEMS[DRONE.id].n, icon: DRONE.id, cls: 'small dronebox', body: [h('p', null, droneSays(o)), h('div', { class: 'stock' },
    row(can ? can.id : 'can_0', 'Water', o.water || 0, DRONE.tank, `Enough for ${fmt(Math.floor(o.water || 0))} plants. The tank holds water for ${DRONE.tank}.`, 'wa', btn('Pour in', redo(() => dronePour(o)), 'main', !can || (o.water || 0) > DRONE.tank - DRONE.per || can.tier < 10 && S.water < 1)),
    row(F ? F.id : 'basic_fertilizer', F && F.n > 0 ? ITEMS[F.id].n : 'Fertilizer', F ? F.n : 0, DRONE.sack, F && F.n > 0 ? `${F.n} of ${DRONE.sack}. It goes to plants that have none yet.` : has.length ? 'Choose one kind. You can also leave it empty.' : 'Empty. You have none with you, and it also works without.', 'en', ...has.slice(0, 5).map(i => btn(F && F.n > 0 ? 'Put in more' : i.n, redo(() => droneFeed(o, i.id)), '', F && F.n >= DRONE.sack)), F && F.n > 0 ? btn('Take it out', redo(() => droneBack(o))) : null),
    row('storm_cell', 'Battery', fuel, DRONE.most, fuel ? `${fuel} ${fuel === 1 ? 'day' : 'days'} of flying. A day at home costs nothing.` : 'Empty. It runs on a Storm Cell.', 'en', btn(cell ? 'Put one in' : 'You have none', redo(() => droneCell(o)), '', !cell || fuel + DRONE.cell > DRONE.most)))] });
}
// ---- taken away with a pick or an axe: what was in it comes back
function droneEmpty(o, x, y) { if (o.fert && o.fert.n > 0) dropItem(x - 6, y, o.fert.id, o.fert.n); if ((o.fuel || 0) >= DRONE.cell) dropItem(x + 6, y, 'storm_cell', Math.floor(o.fuel / DRONE.cell)); }
// ---- Old Cog writes when you are good enough at farming
TWODAWN.push(() => { if (S.two.drone || lvl('farming') < 10) return; S.two.drone = S.days; S.mail.push({ t: 'Old Cog', x: 'Your plants drink from a can, and your back tells everybody about it. I have drawn you something with leaves for wings. It carries the water, and it carries the fertilizer too. You can make the Drone Station now. Ada looked at my drawing and said that it needs a cloud inside, or it will never believe that it can fly. I have learned not to argue with her. She sends you the seeds.', i: [[CROPS.candy_cloud.seed, 3]] }); });
