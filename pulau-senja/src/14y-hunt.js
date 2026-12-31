// ---------- the two hunts of the year: golden coconuts in spring, small ghosts in autumn ----------
// The whole village stays. Some of them play against you, the others stand in the square and cheer. The one with the most wins.
const HUNTSEC = 60, KINGAT = 17, KINGWORTH = 3, FINN = 'aiman', RUNNERS = 9;
const HUNTHOW = f => f.moving ? 'Run into them to catch them.' : 'Shake a tree that has one, and any bush that trembles. Near the end the King Coconut rolls across the square, and it counts as three.';
const huntRun = n => scramble && scramble.men && scramble.men.find(m => m.b === n || m.id === n);
// ---- the ground as the runners see it: where a foot can go, and the way there
function huntGround() {
  const w = MAP.w, hh = MAP.h, open = new Uint8Array(w * hh); for (let y = 0; y < hh; y++) for (let x = 0; x < w; x++) open[y * w + x] = solid(x, y) ? 0 : 1; const [sx, sy] = feet(), near = new Uint8Array(w * hh), q = [sy * w + sx]; near[q[0]] = 1;
  for (let i = 0; i < q.length; i++) { const x = q[i] % w, y = q[i] / w | 0; for (const [a, b] of DV) { const X = x + a, Y = y + b, k = Y * w + X; if (X < 1 || Y < 1 || X >= w - 1 || Y >= hh - 1 || near[k] || !open[k]) continue; near[k] = 1; q.push(k); } } return { w, h: hh, near, can: (x, y) => x > 0 && y > 0 && x < w && y < hh && !!near[y * w + x] };
}
function huntPath(G_, sx, sy, gx, gy) {
  const w = G_.w, from = new Int32Array(w * G_.h).fill(-2), q = [sy * w + sx], goal = gy * w + gx; from[q[0]] = -1;
  for (let i = 0; i < q.length && from[goal] === -2; i++) { const k = q[i], x = k % w, y = k / w | 0; for (const [a, b] of [[0, 1], [0, -1], [1, 0], [-1, 0], [1, 1], [1, -1], [-1, 1], [-1, -1]]) { const X = x + a, Y = y + b, n = Y * w + X; if (!G_.can(X, Y) || from[n] !== -2 || a && b && !(G_.can(X, y) && G_.can(x, Y))) continue; from[n] = k; q.push(n); } }
  if (from[goal] === -2) return null; const L = []; for (let k = goal; k >= 0; k = from[k]) L.push([k % w, k / w | 0]); return L.reverse().slice(1);
}
// ---- every place in the village that can hide a coconut
const PEEKS = /^(bench|crates|drum|bin|binopen|boulder|pots|cart|bike|laundry|hedge|well|stall|planter)$/, LEAFY = /^(bush|bigbush|fern)$/, TALLS = /^(stall|well|planter|bigbush|cart)$/;
function hideouts(G_) {
  const L = [], beside = (x, y, w = 1) => { for (const [a, b] of [[x, y + 1], [x + w - 1, y + 1], [x - 1, y], [x + w, y], [x, y - 1]]) if (G_.can(a, b)) return [a, b]; return null; };
  for (const k in objs()) { const o = objs()[k], [x, y] = unK(k), X = x * T + 8, Y = y * T + 12, at = o.t === 'weed' ? G_.can(x, y) && [x, y] : beside(x, y); if (!at) continue;
    if (o.t === 'tree') { L.push({ k: 'crown', x: X, y: Y, at, o, palm: o.k === 'palm' }); for (const s of [-1, 1]) if (G_.can(x + s, y)) { L.push({ k: 'peek', x: X + s * 7, y: Y - 1, at: [x + s, y] }); break; } } else if (o.t === 'bush') L.push({ k: 'leaf', x: X, y: Y, at, o }); else if (o.t === 'weed') L.push({ k: 'grass', x: X + (x + y & 1 ? 5 : -5), y: Y - 2, at }); }
  for (const p of MAP.props) { const s = p.k !== 'laundry' && PROPS[p.k] && propSpr(p.k, p.v % 6), w = s ? s.width : 40, tw = propW(p), at = beside(p.tx, p.ty, tw); if (!at) continue;
    if (LEAFY.test(p.k)) L.push({ k: 'leaf', x: p.x, y: p.y, at, p }); else if (PEEKS.test(p.k)) for (const m of [p.v % 2 ? 1 : -1, p.v % 2 ? -1 : 1]) { const x = p.x + m * (w / 2 + 1), t = [(p.x + m * (w / 2 + 3)) / T | 0, p.ty]; if (G_.can(...t)) { L.push({ k: 'peek', x, y: p.y - 3, at: t }); break; } }
    if (TALLS.test(p.k) && G_.can(p.x / T | 0, p.ty - 1)) L.push({ k: 'back', x: p.x, y: (p.ty - 1) * T + 13, at: [p.x / T | 0, p.ty - 1] }); }
  return L;
}
const HUNTMIX = { leaf: 17, crown: 10, peek: 15, back: 6, grass: 8 }; // how many of each, when the village has them
function hideNuts(s) {
  const all = hideouts(s.ground).map(q => [hash2(q.x, q.y, S.days) + rnd(.4), q]).sort((a, b) => a[0] - b[0]).map(q => q[1]), used = [], far = q => dist(q.x, q.y, P.x, P.y) > 70 && !used.some(u => dist(u.x, u.y, q.x, q.y) < 34); s.spots = all;
  for (const k in HUNTMIX) { let n = HUNTMIX[k]; for (const q of all) if (n && q.k === k && !q.nut && far(q)) { q.nut = 1; q.t = rnd(3); used.push(q); n--; } } let left = Object.values(HUNTMIX).reduce((a, b) => a + b) - used.length;
  for (const q of all) if (left > 0 && !q.nut && far(q)) { q.nut = 1; q.t = rnd(3); used.push(q); left--; }
}
// ---- the people who play
function huntPeople(s) {
  const kid = n => NPCS[n.id].look.kid, all = npcs.filter(n => !NPCS[n.id].look.age && n.id !== S.spouse).map(n => [n.id === FINN ? -2 : kid(n) ? -1 : hash2(n.id.length * 7, n.id.charCodeAt(0) + S.year * 13, n.id.charCodeAt(1)), n]).sort((a, b) => a[0] - b[0]).slice(0, RUNNERS).map(q => q[1]), hard = S.diff === 'hard' ? 1 : 0, yr = Math.min(5, S.year - 1) + hard;
  s.men = all.map((b, i) => { const finn = b.id === FINN; b.path = null; b.act2 = null; b.stop = 0; b.seatAt = null; return { b, id: b.id, n: 0, sp: finn ? 1.1 + yr * .05 : kid(b) ? .98 : .86 + hash2(i, S.days, 4) * .1, nose: finn ? .5 + yr * .05 : .26, look: finn ? .95 - yr * .06 : 1.5, wait: rnd(.1, .7), been: [] }; });
  let k = 0; for (const m of s.men) { let c; do { k++; c = [(s.x / T | 0) + (k % 2 ? 1 : -1) * Math.ceil(k / 2) * 2, s.y / T | 0]; } while (k < 40 && !s.ground.can(...c)); if (k < 40) { m.b.x = c[0] * T + 8; m.b.y = c[1] * T + 12; m.b.dir = 0; } }
  for (const n of npcs) if (!s.men.some(m => m.b === n) && Math.abs(n.y - s.y) < 12 && Math.abs(n.x - s.x) < 170) n.y += 26; // the watchers leave the starting line free
}
const gest = (n, c, o) => { if (!hasBody(n.id)) setAct(n, c, o); };
function cheerNear(x, y, c = 'clap') { let k = 0; for (const n of npcs) if (k < 4 && !huntRun(n) && dist(n.x, n.y, x, y) < 110 && !n.act2) { k++; n.dir = Math.abs(x - n.x) > Math.abs(y - n.y) ? x > n.x ? 2 : 1 : y > n.y ? 0 : 3; if (n.dir === 3) n.dir = 0; gest(n, pick([c, 'cheer', 'laugh'])); } }
function runTo(s, m, x, y) { const n = m.b; n.path = huntPath(s.ground, n.x / T | 0, (n.y - 2) / T | 0, x, y); if (!n.path) { m.goal = null; m.wait = .5; return false; } return true; }
function nextPlace(s, m) { // Finn knows the village best. The others often look where there is nothing
  const n = m.b, knows = chance(m.nose); let best = null, bs = 1e9; if (s.king && s.king.on > 1.2 && dist(n.x, n.y, s.king.x, s.king.y) < (m.id === FINN ? 420 : 260)) { m.goal = s.king; runTo(s, m, s.king.x / T | 0, (s.king.y - 2) / T | 0); m.again = .45; return; }
  if (s.toys) { for (const q of s.toys) { const v = dist(q.x, q.y, n.x, n.y) + rnd(60) + (s.men.some(o => o !== m && o.goal === q) ? 120 : 0); if (v < bs) { bs = v; best = q; } } if (best) { m.goal = best; runTo(s, m, best.x / T | 0, (best.y - 2) / T | 0); m.again = .6; } return; }
  for (const q of s.spots) { if (!!q.nut !== knows || m.been.includes(q) || s.men.some(o => o !== m && o.goal === q)) continue; const v = dist(q.x, q.y, n.x, n.y) + rnd(50) + (s.men.some(o => o !== m && o.goal && dist(o.goal.x, o.goal.y, q.x, q.y) < 60) ? 140 : 0); if (v < bs) { bs = v; best = q; } } if (!best) { m.been = []; m.wait = .4; return; } m.goal = best; m.been.push(best); if (m.been.length > 12) m.been.shift(); if (runTo(s, m, ...best.at)) m.search = m.look * rnd(.7, 1.3);
}
function manGot(s, m, k = 1) { const n = m.b; m.n += k; fx.text(n.x, n.y - 42, '+' + k, '#ffd75a'); const d = dist(n.x, n.y, P.x, P.y); if (d < 150) sfx('pop', n.x, n.y); if (d < 110 && (k > 1 || chance(.5))) fx.text(n.x, n.y - 54, pick(m.id === FINN ? ['Mine!', 'Too slow!', 'Easy!'] : ['Got one!', 'Mine!', 'Here!']), '#ffffff'); m.goal = null; m.wait = k > 1 ? 1 : .35; if (k > 1) gest(n, 'joy', { dir: 0 }); cheerNear(n.x, n.y); hudDirty = 1; }
function runMan(s, m, dt) {
  const n = m.b; n.w = 1; if (m.wait > 0) { m.wait -= dt; return; } if (!m.goal) { nextPlace(s, m); return; } const g = m.goal, live = s.toys || g === s.king;
  if (live) { if (g === s.king ? !s.king || g.got : !s.toys.includes(g)) { m.goal = null; n.path = null; return; } if (dist(n.x, n.y, g.x, g.y) < 12 && !(g.z > 10)) { if (g === s.king) { g.got = 1; manGot(s, m, KINGWORTH); s.king = null; kingWon(NPCS[m.id].n); } else if (chance(m.id === FINN ? .25 : .55)) { const a = Math.atan2(g.y - n.y, g.x - n.x); g.vx = Math.cos(a) * 1.6; g.vy = Math.sin(a) * 1.6; for (let i = 0; i < 9; i++) moveBody(g, g.vx, g.vy, 4); gest(n, 'jolt'); m.goal = null; m.wait = .9; if (dist(n.x, n.y, P.x, P.y) < 120) fx.text(n.x, n.y - 42, 'Missed!', '#ffffff'); } else { s.toys.splice(s.toys.indexOf(g), 1); fx.burst(g.x, g.y, ['#7a7', '#fff'], 8); manGot(s, m); } n.path = null; return; } m.again -= dt; if (m.again <= 0 || !(n.path && n.path.length)) { m.goal = null; nextPlace(s, m); } }
  if (n.path && n.path.length) { let go = m.sp * dt * 60 - .62 * dt * 60; n.ft += dt * .6; while (go > 0 && n.path.length) { const [x, y] = n.path[0], dx = x * T + 8 - n.x, dy = y * T + 12 - n.y, d = Math.hypot(dx, dy); if (d <= go) { n.x += dx; n.y += dy; go -= d; n.path.shift(); } else { n.x += dx / d * go; n.y += dy / d * go; go = 0; } } return; }
  if (live) return; if (!m.busy) { m.busy = 1; n.dir = Math.abs(g.x - n.x) > 5 ? g.x > n.x ? 2 : 1 : g.y > n.y ? 0 : 3; if (g.k === 'crown' || g.k === 'leaf') { stir(g); gest(n, 'reach'); } else gest(n, 'pick_up'); } m.search -= dt; if (m.search > 0) return; m.busy = 0;
  if (g.nut) { g.nut = 0; g.who = m.id; fx.burst(g.x, g.y - (g.k === 'crown' ? 20 : 4), ['#fd6', '#fff'], 5); manGot(s, m); } else { gest(n, 'headshake', { dir: 0 }); m.goal = null; m.wait = rnd(.3, .7); }
}
// ---- your hands: shake a bush or a tree, or make a grab at a toyol
const stir = q => { if (q.o) q.o.sh = 10; else if (q.p) q.p.stir = clock + .45; if (inView(q.x, q.y, 30)) { sfx('cut', q.x, q.y); fx.burst(q.x, q.y - (q.k === 'crown' ? 48 : 10), ['#4a4', '#6c5', '#2f8a3a'], 7); } };
function shakeNear() { const s = scramble; if (!s.spots) return null; let b = null, bd = 25; const x = P.x + DV[P.dir][0] * 9, y = P.y - 3 + DV[P.dir][1] * 9; for (const q of s.spots) if (q.k === 'leaf' || q.k === 'crown') { const d = dist(q.x, q.y - 4, x, y); if (d < bd) { bd = d; b = q; } } return b; }
function shakeIt(q) { const s = scramble; stir(q); meDo('reach'); actCd = .4; if (!q.nut) return; q.nut = 0; const a = Math.atan2(P.y - q.y, P.x - q.x), up = q.k === 'crown'; s.loose.push({ x: P.x - Math.cos(a) * 5, y: P.y - Math.sin(a) * 3, vx: Math.cos(a) * (up ? .5 : .3) + rnd(-.25, .25), vy: Math.sin(a) * .3 + rnd(-.15, .25), z: up ? 46 : 8, vz: up ? 0 : 1.9, t: 0, roll: 0 }); if (up) sfx('swish'); }
function grabToy() { actCd = .55; const [a, b] = DV[P.dir]; P.kx = a * 3.2; P.ky = b * 3.2; scramble.grab = .28; meDo('reach'); sfx('swish'); }
function youGot(s, k, x, y) { s.n += k; sfx('pop'); fx.burst(x, y, ['#fd6', '#fff'], 8 * Math.min(2, k)); fx.text(P.x, P.y - 42, '+' + k, '#ffe98a'); buzz(12); hudDirty = 1; cheerNear(P.x, P.y); }
// ---- the King Coconut: near the end it rolls across the square, and everybody runs after it
function kingWon(who) { sfx('coins_big'); banner(who ? `${who} has the King Coconut!` : 'You have the King Coconut!'); }
function kingIn(s) { const st = MAP.blds.find(b => b.k === 'statue'), c = openNear(st ? st.x + 1 : 37, st ? st.y + 2 : 27), a = rnd(.15, .85) * Math.PI; s.king = { x: c[0] * T + 8, y: c[1] * T + 10, z: 70, vz: 0, vx: Math.cos(a) * 1.5, vy: Math.sin(a) * 1.1, on: 0, roll: 0 }; sfx('ready'); banner('The King Coconut is in the square!'); for (const m of s.men) if (dist(m.b.x, m.b.y, s.king.x, s.king.y) < 200 && !m.busy) { m.goal = null; m.b.path = null; m.wait = rnd(.5, 1.3); } }
function rollNut(i, f, soft) { i.t = (i.t || 0) + f / 60; i.vz -= .16 * f; i.z += i.vz * f; if (i.z <= 0) { i.z = 0; if (i.vz < -.7) { i.vz *= -.45; sfx('plip' in SOUND && !soft ? 'knock' : 'pop', i.x, i.y, { v: .4 }); } else i.vz = 0; } i.roll += Math.hypot(i.vx, i.vy) * f; const x = i.x, y = i.y; moveBody(i, i.vx * f, 0, 4); if (i.x === x && Math.abs(i.vx) > .05) i.vx *= -.85; moveBody(i, 0, i.vy * f, 4); if (i.y === y && Math.abs(i.vy) > .05) i.vy *= -.85; }
// ---- begin, every frame, and the end
function startScramble(f) { fade(() => {
  P.ride = 0; if (MAP.id !== 'village') enterMap('village', 37, 30, 0); P.x = 37 * T + 8; P.y = 30 * T + 12; P.dir = 0; stopWalk(); camSnap = 1; if (!npcs.length) spawnNPCs(); const s = { f, t: HUNTSEC, n: 0, go: 3.4, x: P.x, y: P.y, loose: [], said: 4 }; s.ground = huntGround(); scramble = s; huntPeople(s);
  if (f.moving) { s.toys = []; for (let i = 0; i < 72; i++) { let x, y; do { x = ri(4, MAP.w - 5); y = ri(4, MAP.h - 5); } while (!s.ground.can(x, y) || dist(x * T, y * T, P.x, P.y) < 60); s.toys.push({ x: x * T + 8, y: y * T + 10, vx: 0, vy: 0 }); } } else hideNuts(s); }); }
function updateScramble(dt) {
  const s = scramble, f = dt * 60; if (MAP.id !== 'village') { endHunt(); return; } npcTick = 2; hudDirty = 1; if (s.grab > 0) s.grab -= dt;
  if (s.over > 0) { P.x = s.x; P.y = s.y; s.over -= dt; if (s.over <= 0) endHunt(); return; }
  if (s.go > 0) { P.x = s.x; P.y = s.y; s.go -= dt; const c = Math.ceil(s.go); if (c < s.said && s.said) { s.said = c; banner(c ? String(c) : 'Go!'); sfx(c ? 'knock' : 'ready'); if (c === 3) for (const m of s.men) gest(m.b, pick(['stretch', 'hips', 'nod', 'cheer']), { dir: 0 }); if (!c) cheerNear(P.x, P.y, 'cheer'); } return; }
  const was = Math.ceil(s.t); s.t -= dt; if (Math.ceil(s.t) !== was && s.t < 5 && s.t > 0) sfx('knock'); for (const m of s.men) runMan(s, m, dt);
  if (s.spots) for (const q of s.spots) { if (!q.nut) continue; if (q.k === 'leaf' && (q.t -= dt) < 0) { q.t = rnd(1.5, 3.2); if (q.o) q.o.sh = 12; else q.p.stir = clock + .5; if (inView(q.x, q.y, 10)) fx.burst(q.x, q.y - 12, ['#6c5', '#4a4', '#fd6'], 4, .8); } else if (q.k !== 'leaf' && q.k !== 'crown' && dist(q.x, q.y, P.x, P.y - 2) < 13) { q.nut = 0; youGot(s, 1, q.x, q.y); const m = s.men.find(m => m.goal === q); if (m && dist(m.b.x, m.b.y, P.x, P.y) < 70) fx.text(m.b.x, m.b.y - 42, 'Hey!', '#ffffff'); } }
  s.loose = s.loose.filter(i => { rollNut(i, f); i.vx *= Math.pow(.97, f); i.vy *= Math.pow(.97, f); if (i.t > .3 && i.z < 14 && dist(i.x, i.y, P.x, P.y - 2) < 14) { youGot(s, 1, i.x, i.y); return false; } return true; });
  if (s.toys) { const run = [P, ...s.men.map(m => m.b)]; s.toys = s.toys.filter(i => { let c = null, cd = 60; for (const q of run) { const d = dist(i.x, i.y, q.x, q.y); if (d < cd) { cd = d; c = q; } } if (c) { const a = Math.atan2(i.y - c.y, i.x - c.x) + Math.sin(clock * 3 + i.x) * .5; i.vx = Math.cos(a) * .88; i.vy = Math.sin(a) * .88; } else if (chance(dt)) { i.vx = rnd(-.6, .6); i.vy = rnd(-.6, .6); } if (!moveBody(i, i.vx * f, i.vy * f, 4)) { i.vx = -i.vx + rnd(-.5, .5); i.vy = -i.vy; } if (dist(i.x, i.y, P.x, P.y) < (s.grab > 0 ? 23 : 14)) { youGot(s, 1, i.x, i.y); return false; } return true; }); }
  else { if (!s.kinged && s.t < KINGAT) { s.kinged = 1; kingIn(s); } const k = s.king; if (k) { k.on += dt; rollNut(k, f); if (k.on > 1.2 && k.z < 14 && dist(k.x, k.y, P.x, P.y - 2) < 15) { s.king = null; k.got = 1; youGot(s, KINGWORTH, k.x, k.y); kingWon(''); } } }
  if (s.t <= 0 || !(s.toys ? s.toys.length : s.loose.length || s.king || !s.kinged || s.spots.some(q => q.nut))) { s.over = 1.5; s.x = P.x; s.y = P.y; s.t = Math.max(0, s.t); banner('Time!'); sfx('ready'); for (const m of s.men) m.b.path = null; const first = !s.men.some(m => m.n > s.n); meDo(first ? 'joy' : 'nod'); for (const n of npcs) gest(n, pick(['cheer', 'clap', 'clap', 'dance']), { dir: 0 }); const F_ = s.men.find(m => m.id === FINN); if (F_ && first) gest(F_.b, 'upset', { dir: 0 }); }
}
function endHunt() {
  const s = scramble; scramble = null; if (!s) return; npcTick = 0; for (const m of s.men) { m.b.path = null; m.b.gx = -9; } const L = s.men.slice().sort((a, b) => b.n - a.n), place = L.filter(m => m.n > s.n).length, top = L[0], who = top && NPCS[top.id].n, did = s.toys ? 'caught' : 'found';
  festResult(s.f, place ? place === 1 ? .5 : 0 : 1, !top ? `You ${did} ${s.n}.` : top.n === s.n ? `You and ${who} both ${did} ${s.n}. The judges give it to you.` : !place ? `You ${did} ${s.n}, more than anybody. ${who} ${did} ${top.n}. The whole square shouts your name.` : `${who} ${did} ${top.n} and wins. You ${did} ${s.n}${place === 1 ? ', and that is second place' : ''}.`);
}
// ---- what the rest of the game does while it runs
{ const plain = interactInfo; interactInfo = () => { if (!scramble) return plain(); if (uiOpen || scramble.go > 0 || scramble.over > 0) return null; if (scramble.toys) return { label: 'Grab', p: 1, fn: grabToy }; const q = shakeNear(); return q ? { label: 'Shake', p: 1, fn: () => shakeIt(q) } : null; }; }
{ const plain = primary; primary = first => { if (!scramble) return plain(first); if (!first || uiOpen || warping || actCd > 0) return; const i = interactInfo(); if (i) i.fn(); }; }
{ const plain = tapWork; tapWork = (x, y) => scramble ? scramble.spots && scramble.spots.some(q => (q.k === 'leaf' || q.k === 'crown') && Math.abs(q.x - x * T - 8) < 9 && Math.abs(q.y - y * T - 12) < 9) ? { hand: 1 } : null : plain(x, y); }
{ const plain = inTheWay; inTheWay = (x, y) => scramble ? null : plain(x, y); } // people jump aside for a runner
{ const plain = solid; solid = (x, y) => plain(x, y) || !!scramble && !!MAP && MAP.exits.some(e => x >= e.x && x < e.x + e.w && y >= e.y && y < e.y + e.h); }
{ const plain = useDoor; useDoor = b => { if (!scramble) return plain(b); toast('The doors stay shut until the game is over.', null); }; }
{ const plain = npcMark; npcMark = id => { if (!scramble) return plain(id); const m = scramble.go <= 0 && huntTop().find(m => m.id === id && m.n); return m ? `${NPCS[id].n} ${m.n}` : ''; }; }
// ---- pictures: a coconut no bigger than a fist, and the big one
const NUTPX = ['..ooooo..', '.oyyyyyo.', 'oyWWyyyyo', 'oyWyydyyo', 'oyyyyyygo', 'oyydyydgo', 'oyyyyyggo', '.oyggggo.', '..ooooo..'];
const nutSprite = r => spr('huntnut' + r, () => { const p = new Px(9, 9), C = { o: '4a2410', y: 'f8c02c', W: 'fff3b0', g: 'd08a18', d: '7a4410' }; NUTPX.forEach((row, y) => { for (let x = 0; x < 9; x++) { const c = row[r === 1 ? 8 - x : x]; if (c !== '.') p.set(x, r === 2 ? 8 - y : y, C[c]); } }); return p.canvas(); });
const kingPic = r => spr('kingnut' + r, () => { const c = mk(18, 18), g = c.getContext('2d'); g.imageSmoothingEnabled = false; g.translate(9, 9); g.rotate(r * Math.PI / 2); g.drawImage(icon('golden_coconut'), -9, -9, 18, 18); return c; });
function drawHunt(put, g) {
  const s = scramble, at = (c, x, y) => g.drawImage(c, Math.round(x - c.width / 2 - camX), Math.round(y - c.height - camY));
  if (s.spots) for (const q of s.spots) { if (!q.nut || !inView(q.x, q.y, 60)) continue; const h_ = hash2(q.x, q.y, 6); if (q.k === 'crown') { const l = Math.round(leanAt(q.x - 8, q.y - 12, 1.15, 1.3)), x = q.x + (h_ > .5 ? 7 : -8), y = q.y - (q.palm ? 47 : 40) + h_ * 5; put(q.y + 3, () => { at(nutSprite(h_ > .5 ? 1 : 0), x + l, y); if (!q.palm) { g.fillStyle = '#2f7a34'; const X = Math.round(x + l - camX), Y = Math.round(y - camY); g.fillRect(X - 5, Y - 3, 4, 3); g.fillRect(X - 1, Y - 2, 5, 2); g.fillStyle = '#4aa03c'; g.fillRect(X - 4, Y - 3, 2, 1); g.fillRect(X + 1, Y - 2, 2, 1); } }); } else if (q.k !== 'leaf') put(q.y, () => { at(nutSprite(h_ > .5 ? 1 : 0), q.x, q.y + 1); });
    if (q.k === 'back' || q.k === 'crown') { const w = (clock + h_ * 9) % 3.4; if (w < .28) put(1e5, () => sparkle(q.k === 'back' ? q.x : q.x + (h_ > .5 ? 7 : -8), q.k === 'back' ? q.y - 5 : q.y - (q.palm ? 51 : 44), w < .14 ? 1 : 2)); } }
  for (const i of s.loose) if (inView(i.x, i.y)) put(i.y + 2, () => { shadow(i.x, i.y, 8, .25); at(nutSprite(Math.floor(i.roll / 5) % 3), i.x, i.y - i.z + 1); }); const k = s.king; if (k && inView(k.x, k.y, 90)) put(k.y, () => { shadow(k.x, k.y, 15, .3); at(kingPic(Math.floor(k.roll / 7) % 4), k.x, k.y - k.z + 2); if (clock % .5 < .12) sparkle(k.x + 4, k.y - k.z - 12, 2); });
  if (s.toys) for (const i of s.toys) if (inView(i.x, i.y)) put(i.y, () => { shadow(i.x, i.y, 11); g.drawImage(monsterSprite('imp', '7a7', 'c33', Math.floor(clock * 6 + i.x) % 2), i.x - 13 - camX | 0, i.y - 24 - camY | 0); });
}
// the line at the top: the time, you, and the two best of the others
const huntTop = () => scramble.men.slice().sort((a, b) => b.n - a.n).slice(0, 2);
function huntBar() { const s = scramble, L = huntTop(), best = Math.max(s.n, L[0] ? L[0].n : 0), who = (n, k) => h('span', { class: k && k === best ? 'top' : '' }, h('i', null, n), h('b', null, String(k))); return [h('div', { class: 'race' }, h('span', { class: 'sec' }, s.go > 0 ? 'Ready...' : `${Math.ceil(s.t)} seconds`), who('You', s.n), ...L.map(m => who(NPCS[m.id].n, m.n))), bar(s.t, HUNTSEC, 'en')]; }
