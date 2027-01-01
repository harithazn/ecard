// ---------- landing a fish: hold to make the ring bigger, let go to make it smaller, keep it right around the circle ----------
// How hard a fish is = how fast the ring changes size. The circle always moves slower than the ring can.
// Green: the ring sits outside the circle, touching it or almost. The part of the circle that comes out past the ring is red.
let reel = null, rollCm = null, lastCm = null; const RINGROOM = 1.1, RINGPACE = .58, ringGap = r => r.r - r.c; // room outside the circle, in the same pixels as the sizes
function ringSetup(F, sk, tk, tier) { // sizes are in picture pixels, speeds in pixels a second
  const d = F.diff; return {
    v: RINGPACE * (9 + d * 1.75) * { easy: .8, normal: 1, hard: 1.18 }[S.diff] * (tk === 'lead_sinker' ? .78 : 1) * (1 - Math.min(.3, sk * .012)),
    tol: (3.3 - Math.min(1, d * .07) + Math.min(1, sk * .045) + tier * .06 + (tk === 'cork_bobber' ? .9 : 0)) * RINGROOM * (prof('calm') ? 1.15 : 1),
    fill: .85 * (3.8 + d * .3) / (1 + sk * .02 + tier * .05), drain: Math.max(4.2, 9 - d * .35) / (tk === 'naga_hook' ? .3 : 1),
  };
}
function startReel(id, f) {
  const F = FISH[id], sk = skb('fishing'), tk = f.tackle || (S.inv.find(s => s && ITEMS[s.id].kind === 'tackle') || {}).id; f.st = 'reel'; const chest = chance((.09 + sk * .004) * (tk === 'treasure_lure' ? 2 : 1) * (ef('chesty') ? 2 : 1) * (prof('chestf') ? 2 : 1));
  reel = { id, F, ...ringSetup(F, sk, tk, f.tool.tier), way: (FISHWAY[id] || {}).fight || 'plain', far: 0, ph: 0, inky: 0, inkT: 2.4, jt: 2.6, calm: 0, zap: 0, was: [], c: 15, goal: 15, wait: .8, r: 8, rv: 0, p: .3, t: 0, off: 0, met: 0, fit: 0, chest: chest ? rnd(.55, .85) : 0, got: 0, snd: 0 };
  sfx('reel'); input.a = 0; if (!S.flags.ringTip) { S.flags.ringTip = 1; toast('Hold to make the ring bigger, let go to make it smaller. Green: it fits right around the circle. Red: the ring is too small.', f.tool.id); }
}
// Every kind moves its circle in its own way, and never faster than the ring can follow. Words for it: FIGHTS in 03y-two-fish.js
function fightMove(r, dt) {
  const hard = r.F.diff, sp = r.v * (.3 + hard * .012), at = Math.abs(r.goal - r.c) < .3, go = (k = 1) => { r.c += clamp(r.goal - r.c, -1, 1) * sp * k * dt; }, rest = 1 - hard * .035; if (r.inky > 0) { r.inky -= dt; return; } r.wait -= dt;
  switch (r.way) {
    case 'dart': if (r.wait >= 0) break; if (at) { r.goal = clamp(r.c + rnd(3, 7) * pick([-1, 1]), 8, 23); r.wait = rnd(.08, .4); } else go(1.15); break;
    case 'run': if (at) { r.far ^= 1; r.goal = r.far ? rnd(20, 23) : rnd(8, 12); r.wait = rnd(.5, .9); } else if (r.wait < 0) go(1.2); break;
    case 'spin': if (r.wait < 0) { r.ph += dt * sp * 1.25 / 7; r.c = 15 + 7 * Math.sin(r.ph); } break;
    case 'sulk': if (at) { r.goal = r.c > 15 ? rnd(8, 11) : rnd(19, 23); r.wait = rnd(1.3, 2.4) * rest; } else if (r.wait < 0) go(1.75); break;
    case 'puff': if (at) { r.far ^= 1; r.goal = r.far ? 23 : 9; r.wait = r.far ? .5 : 1; } else if (r.wait < 0) go(r.far ? .95 : 1.6); break;
    case 'echo': r.was.push([r.t, r.r]); while (r.was.length > 1 && r.was[0][0] < r.t - 1.1) r.was.shift(); r.goal = clamp(r.was[0][1] - 1.5, 7, 24); go(1.5); break;
    default: if (r.wait < 0) { if (at) { r.goal = rnd(8, 23); r.wait = rnd(.5, 1.7) * rest; } else go(); }
  }
  if (r.way === 'ink' && (r.inkT -= dt) < 0) { r.inky = .75; r.inkT = rnd(3, 5); sfx('splash'); }
  if (r.way === 'jolt' && (r.jt -= dt) < 0) { r.jt = rnd(2.6, 4); r.r = clamp(r.r + pick([-3.2, 3.2]), 5, 27); r.zap = .22; r.calm = .6; sfx('snapline'); buzz(30); }
}
// Only the circle, the ring and a thin bar, straight on the game: over the head, or beside the player when there is no room above
const RINGR = 25, ringSpots = () => { const s = P.dir === 2 ? -1 : 1; return [[0, -76], [44 * s, -26], [-44 * s, -26], [0, 38], [62 * s, -4], [-62 * s, -4]]; };
function ringPlace() {
  const k = viewW / VIEW.w, x0 = P.x - camX, y0 = P.y - camY, inWay = ['#vitals', '#goal', '#clock', '#menuB', '#hot', '#stick', '#actB', '#toasts'].map(q => $(q)).filter(e => e && e.offsetWidth).map(e => [e.offsetLeft * k, e.offsetTop * k, (e.offsetLeft + e.offsetWidth) * k, (e.offsetTop + e.offsetHeight) * k]);
  const fits = ([a, b]) => { const l = x0 + a - RINGR, t = y0 + b - RINGR, r = x0 + a + RINGR, u = y0 + b + RINGR + 9; return l > 2 && t > 2 && r < viewW - 2 && u < viewH - 2 && !inWay.some(q => l < q[2] && r > q[0] && t < q[3] && u > q[1]); };
  const all = ringSpots(); return all.find(fits) || [clamp(x0, RINGR + 4, viewW - RINGR - 4) - x0, clamp(y0 - 76, RINGR + 4, viewH - RINGR - 14) - y0];
}
function drawRing(g) { // square by square, so that nothing is smooth
  const r = reel; if (!r) return; if (!r.at || r.vw !== viewW) { r.at = ringPlace(); r.vw = viewW; }
  const sway = stillLife() ? 0 : Math.min(2, .3 + r.F.diff * .15), cx = Math.round(P.x - camX + r.at[0] + Math.sin(r.t * 1.7) * sway), cy = Math.round(P.y - camY + r.at[1] + Math.cos(r.t * 2.3) * sway * .7), k = .85, ring = Math.round(r.r * k * 2) / 2, disc = Math.round(r.c * k * 2) / 2;
  for (let y = -RINGR; y < RINGR; y++) for (let x = -RINGR; x < RINGR; x++) {
    const d = Math.hypot(x + .5, y + .5); let c = ''; if (r.inky > 0) { if (d < 24 - hash2(x >> 1, y >> 1, r.t * 8 | 0) * 5) c = hash2(x >> 1, y >> 1, 7) > .8 ? '#3a2a5a' : '#1c1430'; if (c) { g.fillStyle = c; g.fillRect(cx + x, cy + y, 1, 1); } continue; } if (d < disc) c = d > disc - 1.4 ? '#143a62' : y < -disc * .4 && d < disc - 2.4 ? '#8ad8f0' : '#58b4e0'; const over = d < disc && d >= ring;
    if (r.zap > 0 && d >= ring && d < ring + 2) c = '#fff8a0'; else if (over) c = d < ring + 2 ? '#ff9a80' : d > disc - 1.4 ? '#7a1414' : '#e03a2a'; else if (d >= ring && d < ring + 2) c = r.fit ? '#7ae03a' : '#fff0c0'; else if (r.fit && d >= disc && d < ring) c = '#54b42c'; else if (d >= ring - 1 && d < ring + 3 && !(d < disc)) c = r.fit ? '#1f5a20' : '#5a2c1a';
    if (c) { g.fillStyle = c; g.fillRect(cx + x, cy + y, 1, 1); }
  }
  const x = Math.round(P.x - camX + r.at[0]) - 16, y = Math.round(P.y - camY + r.at[1]) + RINGR + 2; g.fillStyle = '#3a1c14'; g.fillRect(x, y, 32, 6); g.fillStyle = '#7a5a48'; g.fillRect(x + 2, y + 2, 28, 2); g.fillStyle = r.fit ? '#7ae03a' : '#ffb03a'; g.fillRect(x + 2, y + 2, Math.round(clamp(r.p, 0, 1) * 28), 2);
  if (r.chest && !r.got) g.drawImage(icon('sealed_chest', 1), x + Math.round(r.chest * 28) - 5, y - 3, 11, 11);
}
function reelTick(dt) {
  const r = reel; if (!r) return; if (!fishing || uiOpen) { reel = null; return; } r.t += dt; r.calm -= dt; r.zap -= dt; fightMove(r, dt); const wet = r.way === 'heavy';
  r.rv += ((input.a ? wet ? .84 : 1 : wet ? -1.2 : -1) * r.v - r.rv) * Math.min(1, dt * 12); r.r = clamp(r.r + r.rv * dt, 5, 27); if (r.r === 5 || r.r === 27) r.rv = 0;
  const was = r.fit; r.fit = ringGap(r) >= -.25 && ringGap(r) <= r.tol ? 1 : 0;
  if (r.fit) { r.met = 1; r.p += dt / r.fill; if ((r.snd -= dt) < 0) { r.snd = .24; sfx('reel'); } } else { if (r.t > 1.5 && !(r.calm > 0)) r.p -= dt / r.drain; if (r.met) r.off += dt; } if (r.fit && !was && r.t > 1.5) buzz(12);
  if (r.chest && !r.got && r.p > r.chest) { r.got = 1; sfx('gift'); toast('Something heavy is caught on the line.', 'sealed_chest'); }
  const end = fn => { reel = null; input.a = 0; actCd = .3; fn(); };
  if (r.p >= 1) end(() => caughtFish(r.id, r.off < .7, r.got)); else if (r.p <= 0) end(() => { fishing = null; sfx('snapline'); toast('It got away. Keep the ring right around the circle.'); });
}
