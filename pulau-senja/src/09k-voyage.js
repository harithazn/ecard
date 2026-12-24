// ---------- sailing: hop in, push off, sail right out of the picture, and only then the other island ----------
let voyage = null;
const boatOf = m => m.blds.find(b => b.k === 'boat' && (!b.cond || b.cond()));
function boatWay(b) { // the way out: the side with open water for the longest stretch, until the boat has left the picture
  const wet = (x, y) => x < 0 || y < 0 || x >= MAP.w || y >= MAP.h || MAP.at(x, y) === G.WATER; let best = [1, 0], far = -1;
  for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1]]) { let n = 0; for (let k = 1; k < 30; k++) { let ok = 1; for (let i = 0; i < b.w; i++) for (let j = 0; j < b.d; j++) { const x = b.x + i + dx * k, y = b.y - j + dy * k; if (!(x >= b.x && x < b.x + b.w && y <= b.y && y > b.y - b.d) && !wet(x, y)) ok = 0; } if (!ok) break; n = k; } if (n > far + 2) { far = n; best = [dx, dy]; } } return best;
}
function setSail(to) {
  const b = boatOf(MAP), go = () => { enterMap(...to); S.time += 20; }; if (!b || OPT.scenes === 0) { sfx('sail'); fade(go); return; } if (warping) return;
  const [dx, dy] = boatWay(b); npcs = npcs.filter(n => n.id !== 'bala'); warping = 1; P.mv = 0; P.fr = 0; mouse.aim = 0; voyage = { b, st: 'hop', t: 0, all: 0, x: 0, y: 0, v: 0, dx, dy, go, from: [P.x, P.y] }; document.body.classList.add('sailing');
}
const deckAt = (v, who) => { const w = v.b.w * T, side = who === 'me' ? .3 : .74; return [v.b.x * T + w * (v.dx < 0 ? 1 - side : side) + v.x, (v.b.y + 1) * T - 9 + v.y]; };
function landfall() { // the hard cut
  const v = voyage; voyage = null; warping = 0; document.body.classList.remove('sailing'); v.go(); const b = boatOf(MAP); if (!b || Math.abs(b.x + 2 - P.x / T) > 9 || Math.abs(b.y - P.y / T) > 9) return; npcs = npcs.filter(n => n.id !== 'bala'); warping = 1; voyage = { b, st: 'off', t: 0, all: 0, x: 0, y: 0, v: 0, dx: 1, dy: 0, from: [P.x, P.y] }; document.body.classList.add('sailing');
}
function voyageEnd() { voyage = null; warping = 0; document.body.classList.remove('sailing'); actCd = .3; }
function voyageSkip() { if (!voyage || voyage.all < .35) return; if (voyage.st === 'off') voyageEnd(); else landfall(); }
function voyageTick(dt) {
  const v = voyage; if (!v) return; v.t += dt; v.all += dt; const [px, py] = deckAt(v, 'me'), next = s => { v.st = s; v.t = 0; };
  if (v.st === 'hop' && v.t > .75) { sfx('splash', px, py, { v: .5 }); fx.burst(px, py + 10, ['#dff6ff', '#8ad4f0'], 10); next('push'); } else if (v.st === 'push' && v.t > .55) { sfx('sail'); next('sail'); }
  else if (v.st === 'sail') {
    v.v = Math.min(118, v.v + dt * 62); v.x += v.dx * v.v * dt; v.y += v.dy * v.v * dt; const bx = v.b.x * T + v.x, by = (v.b.y + 1) * T + v.y, w = v.b.w * T;
    if (Math.random() < dt * 34) { const back = v.dx ? (v.dx > 0 ? bx + 4 : bx + w - 4) : bx + rnd(6, w - 6); fx.ps.push({ x: back, y: by - rnd(1, 7), vx: -v.dx * rnd(.2, .7), vy: rnd(-.12, .2) - v.dy * .4, g: 0, t: 0, l: rnd(26, 60), s: ri(1, 3), c: pick(['#ffffff', '#dff6ff', '#9fe0ee']) }); }
    if (bx > camX + VW + 14 || bx + w < camX - 14 || by - 70 > camY + VH || v.t > 9) landfall();
  } else if (v.st === 'off' && v.t > .8) voyageEnd();
}
{ const plain = update; update = dt => { plain(dt); if (voyage) voyageTick(dt); }; }
function drawVoyage(g) {
  const v = voyage, b = v.b, c = houseSprite(b), bob = Math.round(Math.sin(clock * 3.1) * (v.st === 'sail' ? 1.4 : 1)), dip = v.st === 'push' && v.t < .25 ? 2 : 0, X = Math.round(b.x * T - 4 + v.x - camX), Y = Math.round((b.y + 1) * T - c.height + 2 + v.y + bob + dip - camY), left = v.dx < 0, H = 17;
  const hull = (sy, h) => { g.save(); if (left) { g.translate(X + c.width, 0); g.scale(-1, 1); g.drawImage(c, 0, sy, c.width, h, 0, Y + sy, c.width, h); } else g.drawImage(c, 0, sy, c.width, h, X, Y + sy, c.width, h); g.restore(); }; hull(0, c.height);
  const man = (key, look, x, y, dir, c, i = 0, prop) => drawFig(g, figure(key, look, dir, c === 'stand' ? standOf(key.length) : clipPose(c, dir, i), prop ? holdProp(prop) : null, prop || ''), x - camX, y - camY), beat = clipFrame('row', v.t),  face_ = v.dx < 0 ? 1 : v.dx > 0 ? 2 : 0, me = 'me' + lookN, [mx, my] = deckAt(v, 'me'), [kx, ky] = deckAt(v, 'bala');
  { const go_ = v.st === 'push' || v.st === 'sail'; man('bala', NPCS.bala.look, kx, ky + bob + dip, face_, go_ && !stillLife() ? 'row' : 'stand', beat, go_ ? 'paddle' : 0); if (go_) { const w = v.st === 'sail' && v.t > .5 && v.t < .5 + CLIPS.wave.t && !stillLife(); man(me, playerLook(), mx, my + bob + dip, w ? 0 : face_, w ? 'wave' : 'sit', w ? clipFrame('wave', v.t - .5) : blinkNow(0) ? 5 : 0); } } hull(c.height - H, H);
  if (v.st === 'hop' || v.st === 'off') { const q = clamp((v.t - .15) / .6, 0, 1), k = v.st === 'hop' ? q : 1 - q, x = lerp(v.from[0], mx, k), y = lerp(v.from[1], my, k), d = Math.abs(mx - v.from[0]) > 9 ? (mx > v.from[0] ? 2 : 1) : my > v.from[1] ? 0 : 3; man(me, playerLook(), x, y - Math.sin(k * Math.PI) * 20 + (v.t < .15 ? 2 : 0), v.st === 'hop' ? d : [3, 2, 1, 0][d], 'hop', clamp(Math.floor(q * 7), 0, 6)); }
}
