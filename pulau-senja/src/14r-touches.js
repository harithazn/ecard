// ---------- small things nobody is meant to notice. Each is a few lines, and all of them are off for people who asked for less movement ----------
const nowS = () => performance.now() / 1000, touch_ = { off: 0, at: 0, len: .24 };
// ---- through a door on your own feet: a few steps in before the dark, a few steps out after it
function stepThrough(from, to, len = .24) { if (stillLife() || !MAP || P.ride) return; Object.assign(touch_, { a: from, b: to, at: nowS(), len }); }
{ const plain = useDoor; useDoor = b => { const w = warping; plain(b); if (!w && warping) stepThrough(0, -10); }; }
{ const plain = enterMap; enterMap = (...a) => { const was = MAP && MAP.id, r = plain(...a); touch_.at = 0; if (warping && was && MAP.id !== was && !abed && !nightfall && !voyage && !S.ko) stepThrough(P.dir === 3 ? 12 : P.dir === 0 ? -12 : 0, 0, .42); return r; }; }
{ const plain = drawMe; drawMe = () => {
  const u = touch_.at ? (nowS() - touch_.at) / touch_.len : 9; if (u >= 1.6 || !(touch_.a || touch_.b)) return plain(); const y = P.y, mv = P.mv, g = P.gait, v = clamp(u, 0, 1); P.y += Math.round(lerp(touch_.a, touch_.b, v)); if (v < 1) { P.mv = 1; P.gait = (nowS() * 2.4) % 1; } plain(); P.y = y; P.mv = mv; P.gait = g;
}; }
// ---- a fish comes out of the water in a curve, into your hands
let leap = null, leapFrom = null;
{ const plain = caughtFish; caughtFish = (id, perfect, treasure) => { leapFrom = !treasure && !stillLife() && fishing && fishing.x !== undefined ? [fishing.x, fishing.y] : null; plain(id, perfect, treasure); leapFrom = null; }; }
{ const plain = showCatch; showCatch = (id, ...r) => { if (!leapFrom) return plain(id, ...r); const [x, y] = leapFrom; leap = { id, x, y, t: 0, go: () => plain(id, ...r) }; actCd = 1.1; fx.burst(x, y, ['#dff6ff', '#8ad4f0', '#ffffff'], 12); sfx('splash'); meDo('reach', { dir: P.dir }); }; }
function leapTick(g, dt) { const l = leap; if (!l) return; if (!playing) { leap = null; return; } l.t += dt; const u = l.t / .48; if (u < 1) { const x = lerp(l.x, P.x, u), y = lerp(l.y, P.y - 34, u) - Math.sin(u * Math.PI) * 26, c = icon(l.id, 1); turnedIcon(g, c, x - camX, y - camY, Math.floor(u * 6) % 4); if (chance(.5)) fx.ps.push({ x, y, vx: rnd(-.2, .2), vy: .2, c: '#c8f0ff', t: 0, l: 18, g: .08, s: 1 }); return; } if (!l.up) { l.up = 1; buzz(18); sfx('pop'); meDo('raise', { id: l.id, dur: 1.2 }); P.dir = 0; } if (l.t > 1.05) { leap = null; const tip = [...$('#toasts').children].find(t => t.textContent.startsWith('Hold to make the ring')); if (tip) tip.remove(); l.go(); } }
const turnedIcon = (g, c, x, y, q) => { g.save(); g.translate(Math.round(x), Math.round(y)); g.rotate(q * Math.PI / 2); g.drawImage(c, -(c.width >> 1), -(c.height >> 1)); g.restore(); };
// ---- breath in the cold morning air up in the hills
const coldHere = () => outdoor() && (MAP.id === 'highland' || MAP.id === 'mountain' || MAP.id === 'mist') && S.time < 540; let breathAt = 0;
{ const plain = drawMarks; drawMarks = (g, dt) => { if (!stillLife() && !uiOpen && coldHere() && (breathAt -= dt) < 0) { breathAt = 2.6; mark('steam', P.x + (P.dir === 1 ? -9 : P.dir === 2 ? 9 : 0), P.y - 22); for (const n of npcs) if (inView(n.x, n.y) && chance(.6)) mark('steam', n.x + (n.dir === 1 ? -9 : n.dir === 2 ? 9 : 0), n.y - 22); } plain(g, dt); leapTick(g, dt); }; }
// ---- the street lamps come on one after another, and every flame moves a little
const lampAt = (x, y) => 1062 + hash2(x, y, 9) * 34; let lampsOn = {};
const lampLit = (x, y) => { if (MAP.dun || MAP.base || !outdoor()) return 1; const on = S.time < 390 - hash2(x, y, 4) * 20 || S.time > lampAt(x, y) || S.weather === 'storm', k = MAP.id + x + '.' + y; if (on && lampsOn[k] === 0 && !stillLife()) { lampsOn[k] = clock; } else if (!on) lampsOn[k] = 0; const u = lampsOn[k] ? clock - lampsOn[k] : 9; return !on ? 0 : u < .5 && u >= 0 ? Math.floor(u * 14) % 2 ? .3 : .9 : 1 - (hash2(x, y, Math.floor(clock * 6)) > .86 && !stillLife() ? .08 : 0); };
// ---- windows open with a small step up, the thing you choose hops, new things in the bar hop, and money counts
const small_ = (e, k, t = 130) => { if (e && e.animate && !stillLife()) e.animate(k, { duration: t, easing: 'steps(4)' }); };
{ const plain = panel; panel = o => { const was = uiOpen, w = plain(o); if (!was && !o.keep) small_(w, [{ transform: 'translateY(10px)' }, { transform: 'none' }], 110); return w; }; }
let barWas = null, goldAt = null;
{ const plain = drawHUD; drawHUD = (...a) => { const h0 = hudDirty; plain(...a); if (!S || !playing) return; if (h0 && !uiOpen) { const now = S.inv.slice(0, 12).map(s => s ? s.id + '*' + s.n : ''), key = S.sel; if (barWas && barWas.s === S) { const imgs = [...document.querySelectorAll('#hot .slot')], six = imgs.length <= 6, from = six ? hotFlip * 6 : 0; imgs.forEach((e, i) => { const j = i + from, im = e.querySelector('img'), a_ = barWas.L[j], b = now[j]; if (!im) return; if (j === key && barWas.sel !== key) small_(im, [{ transform: 'translateY(-6px)' }, { transform: 'none' }], 150); else if (b && a_ !== b && (!a_ || a_.split('*')[0] !== b.split('*')[0] || +b.split('*')[1] > +a_.split('*')[1])) small_(im, [{ transform: 'translateY(-8px)' }, { transform: 'translateY(2px)' }, { transform: 'none' }], 190); }); } barWas = { s: S, L: now, sel: key }; }
  if (goldAt === null || goldAt.s !== S || stillLife()) goldAt = { s: S, v: S.gold }; if (goldAt.v !== S.gold) { const d = S.gold - goldAt.v, step = Math.max(1, Math.ceil(Math.abs(d) / 7)); goldAt.v = Math.abs(d) <= step ? S.gold : goldAt.v + Math.sign(d) * step; $('#cgold').replaceChildren(ico('lucky_coin', 20), fmt(goldAt.v)); } }; }
// ---- a phone answers in your hand
{ const plain = land; land = () => { const w = blowAt && blowAt.it; plain(); if (w && (w.tool === 'axe' || w.tool === 'pick' || w.wtype)) buzz(9); }; }
{ const plain = hurtPlayer; hurtPlayer = (...a) => { const was = S.hp; plain(...a); if (S.hp < was) buzz(35); }; }
// ---- people talk to each other, clap at a festival, and a shopkeeper looks up when you come in
let chatIn = 3;
{ const plain = updateNPCs; updateNPCs = dt => { plain(dt); if (stillLife() || !MAP) return; const free = n => !hasBody(n.id) && !(n.path && n.path.length) && !(n.stop > 0) && !n.act2 && !n.seatAt;
  if (festToday() && MAP.id === 'village' && S.time > 560 && S.time < 1380 && !lanternNight()) for (const n of npcs) if (free(n) && chance(dt * .5)) setAct(n, pick(['clap', 'dance', 'cheer', 'laugh', 'clap', 'dance']), { dir: 0 });
  if ((chatIn -= dt) > 0) return; chatIn = rnd(2.5, 5); const L = npcs.filter(n => free(n) && inView(n.x, n.y)); for (const a of L) { const b = L.find(q => q !== a && Math.abs(q.y - a.y) < 12 && Math.abs(q.x - a.x) > 12 && Math.abs(q.x - a.x) < 46); if (!b) continue; const r = b.x > a.x; a.dir = r ? 2 : 1; b.dir = r ? 1 : 2; const d = rnd(1.6, 2.6); setAct(a, pick(['talk1', 'talk2', 'shrug', 'laugh']), { dur: d }); setAct(b, pick(['nod', 'think', 'nod', 'laugh']), { dur: d }); break; } }; }
{ const plain = enterMap; enterMap = (...a) => { const r = plain(...a), k = MAP.keeper, n = k && npcs.find(q => q.id === k); if (n && !hasBody(k)) n.next2 = hearts(k) >= 4 ? 'wave' : 'nod'; return r; }; }
