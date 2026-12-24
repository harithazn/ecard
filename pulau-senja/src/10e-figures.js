// ---------- which pose everybody is in right now, and the picture of it ----------
const figs = {}; let figN = 0; // finished pictures, kept until there are too many
function figure(key, look, dir, pose, held, hk = '') {
  const id = key + '|' + dir + '|' + pose.k + '|' + hk; let c = figs[id]; if (c) return c; if (++figN > 1600) { for (const k in figs) delete figs[k]; figN = 0; }
  const L = /^me/.test(key) || !look.skin ? look : { ...look, skin: litSkin(look.skin) }, f = bodyPx(L, dir, dir === 3 && held ? behind(pose.q) : pose.q, held); c = f.shot(); if (f.tip && f.tip.x !== undefined) c.tip = [f.tip.x - 12, f.tip.y - 37]; return figs[id] = c;
}
const drawFig = (g, c, x, y) => g.drawImage(c, Math.round(x) - c.ax, Math.round(y) - c.ay);
// ---- poses with names, so that the same one is only drawn once
const clipPose = (name, dir, i) => ({ k: name + i, q: poseAt(name, dir, clipU(name, i)) });
const walkOf = (i, dir, load) => { const q = walkPose(i, dir); return { k: 'w' + i + (load ? 'c' : ''), q: load ? { ...q, ...CARRY[dir === 1 || dir === 2 ? 's' : 'f'] } : q }; };
// eyes close now and then, never on a beat
const blinkNow = seed => { const t = clock + seed * 13.7, n = Math.floor(t / 3.1), at = hash2(n, seed * 97 | 0, 5) * 2.6, u = t - n * 3.1 - at; return u > 0 && u < .13 || hash2(n, seed * 97 | 0, 8) > .8 && u > .24 && u < .35; };
const standOf = (seed, o = {}) => { const d = Math.floor(clock * 1.25 + seed) % 2 && !stillLife() ? 1 : 0, e = blinkNow(seed) ? 1 : o.e || 0, k = o.k || 0, m = o.m || 0; return { k: `s${d}${e}${k}${m}${o.load ? 'c' : ''}`, q: { ...REST, d, e, k, m, ...(o.load || {}) } }; };
const seedOf = id => hash2(id.length, id.charCodeAt(0) * 31 + id.charCodeAt(id.length - 1), 2);
// ---- little marks that float off a piece of work: steam, notes, dust
const NOTE = ['..#.', '..##', '..#.', '###.', '##..'];
let marks = []; const mark = (k, x, y) => { if (marks.length < 40) marks.push({ k, x, y, t: 0, s: rnd(9) }); };
function drawMarks(g, dt) { marks = marks.filter(m => (m.t += dt) < 1.5); for (const m of marks) { const q = m.t / 1.5, x = Math.round(m.x + Math.sin(m.t * 4 + m.s) * 3 - camX), y = Math.round(m.y - q * 18 - camY); g.globalAlpha = Math.min(1, (1 - q) * 2); if (m.k === 'note') for (const [c, o] of [['#3a2430', 1], ['#fff6d8', 0]]) { g.fillStyle = c; NOTE.forEach((r, j) => { for (let i = 0; i < 4; i++) if (r[i] === '#') g.fillRect(x + i + o, y + j + o, 1, 1); }); } else { g.fillStyle = m.k === 'steam' ? '#ffffff' : '#d8c8b0'; g.globalAlpha *= .6; const s = 2 + Math.round(q * 2); g.fillRect(x - (s >> 1), y, s, s - 1); g.fillRect(x - (s >> 1) + 1, y - 1, s - 2, s + 1); } } g.globalAlpha = 1; }
function shed(off, x, y, dir) { const m = dir === 1 ? -1 : 1, X = x + (dir === 1 || dir === 2 ? m * 9 : 0), Y = y - 14; if (off === 'note') mark('note', x + m * 8, y - 36); else if (off === 'steam') mark('steam', X, Y - 6); else if (off === 'dust') for (let i = 0; i < 2; i++) fx.ps.push({ x: X + rnd(-5, 5), y: y - rnd(1, 4), vx: rnd(-.3, .3), vy: -rnd(.05, .3), c: '#e0c898', t: 0, l: 20, g: 0, s: 1 }); else if (off === 'spark') for (let i = 0; i < 4; i++) fx.ps.push({ x: X, y: Y, vx: rnd(-.8, .8), vy: -rnd(.3, 1.2), c: pick(['#ffe27a', '#ff9a3a', '#fff']), t: 0, l: ri(8, 16), g: .08, s: 1 }); else if (off === 'chip') for (let i = 0; i < 3; i++) fx.ps.push({ x: X, y: Y + 3, vx: rnd(-.6, .6), vy: -rnd(.4, 1), c: pick(['#e8c890', '#b87a42']), t: 0, l: ri(12, 20), g: .09, s: 1 }); else if (off === 'drip') fx.ps.push({ x: X, y: Y, vx: 0, vy: .3, c: '#9fe4ff', t: 0, l: 16, g: .06, s: 1 }); }
// ---------- villagers ----------
function setAct(n, c, o = {}) { const C = CLIPS[c]; if (!C) return; n.act2 = { c, t: clock, dur: o.dur || (C.loop ? rnd(3.2, 5.5) : C.t), p: o.p, o: o.o, off: o.off, again: 0 }; if (o.dir !== undefined) n.dir = o.dir; }
const heldBy = a => { if (!a.p && !a.o) return [null, '']; const at = CLIPS[a.c].at || 'hand'; return [holdProp(a.p, at, a.o), a.p + (a.o || '')]; };
const faceTo = n => { const dx = P.x - n.x, dy = P.y - n.y; return Math.abs(dx) > Math.abs(dy) ? dx > 0 ? 2 : 1 : dy > 0 ? 0 : 3; };
function npcFig(n) { // the picture of a code-drawn villager now, and where it stands if that is not where they are
  const L = NPCS[n.id].look, seed = n.seed = n.seed || seedOf(n.id) + .01; if (n.path && n.path.length && !(n.stop > 0)) { n.act2 = null; const i = n.fr * 2 + (n.ft > .08 ? 1 : 0); return { c: figure(n.id, L, n.dir, walkOf(i, n.dir)) }; }
  const a = n.act2; if (a) { const t = clock - a.t; if (t < 0 || t > a.dur) n.act2 = null; else { const i = stillLife() ? Math.floor(CLIPS[a.c].n / 2) : clipFrame(a.c, t), [h_, hk] = heldBy(a), beat = Math.floor(t / (CLIPS[a.c].loop ? CLIPS[a.c].t : .7) + .5); if (a.off && beat !== a.again) { a.again = beat; if (a.off !== 'note' || beat % 2) shed(a.off, n.x, n.y, n.dir); } return { c: figure(n.id, L, n.dir, clipPose(a.c, n.dir, i), h_, hk) }; } }
  const at = seatOf(n); if (at) { const d = at[2] === 'sit_right' ? 2 : at[2] === 'sit_left' ? 1 : 0, i = blinkNow(seed) ? 5 : Math.floor(clock * 1.25 + seed) % 2 ? 2 : 0; return { c: figure(n.id, L, d, clipPose('sit', d, i)), x: at[0] * T + 8, y: at[1] * T + T + 1 }; }
  if (lanternNight() && n.dir === 0) return { c: figure(n.id, L, 0, clipPose('hold', 0, blinkNow(seed) ? 5 : Math.floor(clock * 1.25 + seed) % 2 * 2), holdProp('lamp', 'hands'), 'lamp') };
  const near = dist(P.x, P.y, n.x, n.y) < 60 && n.dir === 0, k = near && Math.abs(P.x - n.x) > 10 ? Math.sign(P.x - n.x) : 0; return { c: figure(n.id, L, n.dir, standOf(seed * 2, { k })) }; // their eyes follow you
}
const atWork = n => { const w = livesIn().work[n.id]; return w ? w[0] === MAP.id : NPCS[n.id].s[0] && NPCS[n.id].s[0][1] === MAP.id; };
{ const plain = updateNPCs; updateNPCs = dt => { plain(dt); if (stillLife()) return; for (const n of npcs) { if (hasBody(n.id) || n.path && n.path.length) continue; if (n.next2) { setAct(n, n.next2, { dir: n.next2 === 'joy' || n.next2 === 'upset' ? 0 : undefined }); n.next2 = 0; n.idle = rnd(3, 6); continue; } if (n.act2) { n.w = Math.max(n.w, .6); continue; } if (n.stop > 0 || n.seatAt || lanternNight()) continue;
  // somebody you know waves when you come by, once a day
  if (n.hi !== S.days && dist(n.x, n.y, P.x, P.y) < 54 && hearts(n.id) >= 2 && !S.npc[n.id].talk) { n.hi = S.days; n.dir = faceTo(n) === 3 ? 0 : faceTo(n); setAct(n, chance(.75) ? 'wave' : 'nod'); continue; }
  n.idle = (n.idle === undefined ? rnd(.5, 5) : n.idle) - dt; if (n.idle > 0) continue; n.idle = rnd(3, 8); const H = HABITS[n.id], own = H && chance(atWork(n) ? .85 : .5); if (own) { const h = H[chance(atWork(n) ? .6 : .3) ? 0 : ri(1, H.length - 1)]; setAct(n, h.c, { p: h.p, o: h.o, off: h.off, dir: n.dir === 3 ? 0 : n.dir }); } else setAct(n, S.time > 1290 && chance(.5) ? 'yawn' : onStorm() && outdoor() && chance(.4) ? 'shiver' : pick(IDLES)); } }; }
{ const plain = speak; speak = (id, text) => { const n = bodyOf(id); if (n && !hasBody(id) && !n.seatAt) { const s = String(text || ''); setAct(n, /\bno\b|never|don't/i.test(s) && chance(.5) ? 'headshake' : /ha ha|haha|joke|laugh/i.test(s) ? 'laugh' : /\?/.test(s) && chance(.4) ? 'shrug' : /!/.test(s) ? 'talk2' : pick(['talk1', 'talk2', 'talk1', 'nod']), { dur: CLIPS.talk1.t }); } return plain(id, text); }; }
{ const plain = giftTo; giftTo = id => { const s = held(), t = s ? giftTaste(id, s.id) : 0, was = s && s.id, r = plain(id), n = bodyOf(id); if (n && !hasBody(id)) n.next2 = t === 2 ? 'joy' : t < 0 ? 'upset' : 'nod'; if (was && !S.inv.some(q => q === s && q.n === s.n + 1)) meDo('offer', { id: was }); return r; }; }
// ---------- you ----------
// one thing at a time: P.act = { c clip, t since, dur, id what is held, keep it goes on while walking }
let meAct = null; const WALKON = new Set(['eat', 'drink', 'sow', 'pick_up', 'put', 'reach', 'offer', 'wipe']), RESTS = new Set(['yawn', 'wipe', 'stretch', 'look', 'scratch', 'tap', 'shiver', 'ground', 'think', 'hips']);
function meDo(c, o = {}) { const C = CLIPS[c]; if (!C || !P) return; meAct = { c, t: 0, dur: o.dur || C.t, id: o.id, prop: o.prop, dir: o.dir, idle: o.idle }; idleFor = 0; }
let idleFor = 0, nextRest = 9, blowAt = null, hitStop = 0, swingN = 0;
const isArm = id => ITEMS[id] && (ITEMS[id].tool || ITEMS[id].cat === 'weapon');
const carried = () => { const h = heldItem(); return h && !picks.length && P.swing <= 0 && !fishing && P.charge < 0 && !['tool', 'weapon', 'hat', 'boots', 'charm', 'book'].includes(h.cat) ? h : null; };
const swingClip = id => { const it = ITEMS[id]; return it.tool === 'rod' ? 'rodcast' : it.tool || (it.wtype === 'sword' && swingN & 1 ? 'sword2' : it.wtype); };
function meFig() {
  const L = playerLook(), key = 'me' + lookN, d = P.dir, side = d === 1 || d === 2, F = (pose, held, hk) => figure(key, L, d, pose, held, hk), arm = (c, i, id) => F(clipPose(c, d, i), holdTool(id), id);
  if (P.swing > 0 && ITEMS[P.swTool] && !(meAct && meAct.c === 'ouch')) { const c = P.jolt ? 'jolt' : swingClip(P.swTool), C = CLIPS[c]; if (C) return arm(c, clamp(Math.floor((1 - P.swing / P.swDur) * C.n), 0, C.n - 1), P.swTool); }
  if (P.charge >= 0 && P.chTool) { const it = P.chTool, c = it.tool === 'rod' ? 'rodback' : it.wtype === 'sling' ? 'slingpull' : it.tool === 'can' ? 'chargecan' : 'charge', C = CLIPS[c], i = C.loop ? clipFrame(c, clock) : Math.min(C.n - 1, Math.floor(clamp(P.charge / .7, 0, 1) * C.n)); if (P.mv) { const w = walkOf(Math.floor(P.gait * 8) % 8, d), q = clipPose(c, d, i); return figure(key, L, d, { k: w.k + q.k, q: { ...q.q, F: w.q.F, G: w.q.G, w: w.q.w, c: 0 } }, holdTool(it.id), it.id); } return arm(c, i, it.id); }
  if (fishing) { const c = fishing.st === 'reel' ? 'rodreel' : fishing.st === 'bite' ? 'rodbite' : 'rodhold'; return arm(c, clipFrame(c, clock), fishing.tool.id); }
  if (P.ride) { const c = P.mv ? 'trot' : 'ride'; return F(clipPose(c, d, clipFrame(c, clock))); }
  const a = meAct; if (a) { const C = CLIPS[a.c], i = clipFrame(a.c, a.t, C.loop ? undefined : a.dur), u = a.t / a.dur, thing = a.id && !(C.gone && u > C.gone) ? a.id : null, held = thing ? isArm(thing) ? holdTool(thing) : holdThing(thing, C.at || 'hand') : a.prop ? holdProp(a.prop, C.at || 'hand') : null, hk = thing || a.prop || ''; const pose = clipPose(a.c, d, i); if (P.mv && WALKON.has(a.c)) { const w = walkOf(Math.floor(P.gait * 8) % 8, d); return F({ k: w.k + pose.k, q: { ...w.q, L: pose.q.L, R: pose.q.R, e: pose.q.e, m: pose.q.m, o: pose.q.o, T: pose.q.T } }, held, hk); } return F(pose, held, hk); }
  const h = carried(), load = h ? CARRY[side ? 's' : 'f'] : null, hold = h ? holdThing(h.id, 'over') : null, hk = h ? h.id : ''; if (P.mv) return F(walkOf(Math.floor(P.gait * 8) % 8, d, load), hold, hk);
  const low = S.energy < maxEN() * .12 || S.time > 1440; let k = 0; if (d === 0) { let b = null, bd = 46; for (const n of npcs) { const q = dist(n.x, n.y, P.x, P.y); if (q < bd && Math.abs(n.x - P.x) > 10) { bd = q; b = n; } } if (petObj && dist(petObj.x, petObj.y, P.x, P.y) < 30 && Math.abs(petObj.x - P.x) > 8) b = petObj; if (b) k = Math.sign(b.x - P.x); else if (mouse.on) { if (gaze.x !== mouse.sx || gaze.y !== mouse.sy) { gaze.x = mouse.sx; gaze.y = mouse.sy; gaze.t = clock; } if (clock - gaze.t < 2.5 && Math.abs(mouse.wx - P.x) > 26) k = Math.sign(mouse.wx - P.x); } } return F(standOf(0, { e: low ? 5 : 0, k, load }), hold, hk);
}
// what the body does by itself when nobody asks anything of it
function meIdle(dt) {
  if (meAct) { meAct.t += dt; if (meAct.t >= meAct.dur || P.mv && !WALKON.has(meAct.c) && meAct.c !== 'ouch' || P.swing > 0 && meAct.c !== 'ouch' || meAct.idle && (P.charge >= 0 || fishing)) meAct = null; }
  if (P.mv || P.swing > 0 || P.charge >= 0 || fishing || uiOpen || P.ride || meAct && !meAct.idle) { idleFor = 0; nextRest = rnd(7, 11); return; } idleFor += dt; if (stillLife() || meAct || idleFor < nextRest || carried()) return;
  if (idleFor > 45 && outdoor()) { meDo('ground', { idle: 1, dur: 9 }); idleFor = 46; nextRest = 46.1; return; } const t = idleFor, c = onStorm() && outdoor() && chance(.6) ? 'shiver' : S.time > 1290 && chance(.6) ? 'yawn' : S.energy < maxEN() * .25 && chance(.7) ? 'wipe' : pick(['look', 'stretch', 'scratch', 'tap', 'look']); meDo(c, { idle: 1, dur: CLIPS[c].loop ? 1.6 : undefined }); idleFor = t; nextRest = t + rnd(6, 11);
}
const gaze = { x: 0, y: 0, t: -9 }; // your eyes go to the pointer for a moment
let abed = null; // set while you are getting into bed, lying in it, or getting out of it
const inputNow = () => input.mx || input.my || input.a || input.aNew;
