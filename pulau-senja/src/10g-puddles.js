// ---------- puddles. The bare ground has a hidden height map. Rain fills the low places first, so puddles start small, grow, run together, and dry out from the edges ----------
const PUDC = 128, PUDT = PUDC / T, PUDGROUND = new Set([G.DIRT, G.STONE, G.ROAD, G.MUD]), PUDSTEPS = 16; // one piece of ground is 128 art pixels wide
let puds = new Map(), pudsOf = null, pudMask = null, pudPic = null, pudWave = null, pudShot = {};
// how wet the ground is, 0 to 1. It follows the clock and not the screen, and a night after a storm leaves enough for the morning
function pudTick() {
  const now = abs(), rain = S.weather === 'storm' ? 1 : S.weather === 'rain' ? .62 : 0; let w = S.pud || 0; if (!(S.pudAt >= 0)) S.pudAt = now;
  if (S.pudDay !== S.days) { if (S.pudDay !== undefined) w = Math.max(0, w - .22 * Math.max(1, S.days - S.pudDay)); w = Math.max(w, rain * .7); S.pudDay = S.days; S.pudAt = now; }
  const m = clamp(now - S.pudAt, 0, 600); S.pudAt = now; w = w < rain ? Math.min(rain, w + m * .008) : Math.max(rain, w - m * (rain ? .0015 : S.weather === 'wind' ? .004 : .0027)); S.pud = Math.round(w * 1e4) / 1e4; puddles = S.pud;
}
// the height map of one piece: 0 floods first, 255 never. Grass, its ragged edge and everything built stay dry
function pudLand(cx, cy) {
  const M = MAP, H = new Uint8Array(PUDC * PUDC).fill(255), ox = cx * PUDC, oy = cy * PUDC, okT = (x, y) => PUDGROUND.has(M.at(x, y)) && !M.exits.some(e => x >= e.x && x < e.x + e.w && y >= e.y && y < e.y + e.h); let any = 0; for (let j = 0; j < PUDT && !any; j++) for (let i = 0; i < PUDT; i++) if (okT(cx * PUDT + i, cy * PUDT + j)) { any = 1; break; } if (!any) return null;
  const gc = groundCanvas(M), w = Math.min(PUDC, gc.width - ox), h = Math.min(PUDC, gc.height - oy); if (w < 1 || h < 1) return null; const c = mk(w, h), q = c.getContext('2d', { willReadFrequently: true }); q.drawImage(gc, -ox, -oy); const D = q.getImageData(0, 0, w, h).data, seed = strSeed(String(M.id)) % 900, green = (x, y) => { if (x < 0 || y < 0 || x >= w || y >= h) return false; const i = (y * w + x) * 4; return D[i + 1] > D[i] + 6; };
  for (let ty = 0; ty < PUDT; ty++) for (let tx = 0; tx < PUDT; tx++) {
    const X = cx * PUDT + tx, Y = cy * PUDT + ty; if (!okT(X, Y)) continue; const hard = M.at(X, Y) !== G.DIRT && M.at(X, Y) !== G.MUD ? .06 : 0, L = okT(X - 1, Y), R = okT(X + 1, Y), U = okT(X, Y - 1), B = okT(X, Y + 1), LU = okT(X - 1, Y - 1), RU = okT(X + 1, Y - 1), LB = okT(X - 1, Y + 1), RB = okT(X + 1, Y + 1);
    for (let j = 0; j < T; j++) for (let i = 0; i < T; i++) { const x = tx * T + i, y = ty * T + j; if (x >= w || y >= h || green(x, y) || green(x - 2, y) || green(x + 2, y) || green(x, y - 2) || green(x, y + 2)) continue;
      let e = 16; if (!L) e = Math.min(e, i); if (!R) e = Math.min(e, 15 - i); if (!U) e = Math.min(e, j); if (!B) e = Math.min(e, 15 - j); if (!LU) e = Math.min(e, Math.max(i, j)); if (!RU) e = Math.min(e, Math.max(15 - i, j)); if (!LB) e = Math.min(e, Math.max(i, 15 - j)); if (!RB) e = Math.min(e, Math.max(15 - i, 15 - j));
      const a = ox + x, b = oy + y, n = vnoise(a / 74, b / 58, seed + 5) * .3 + vnoise(a / 29, b / 17, seed) * .5 + vnoise(a / 11, b / 7, seed + 1) * .15 + vnoise(a / 4, b / 3, seed + 2) * .03 + hard + (e < 9 ? (9 - e) * .014 : 0);
      H[y * PUDC + x] = clamp((n - .16) / .4 * 254, 0, 254); } }
  return pudSweep(H);
}
// a dip of a few pixels is a stain and not a puddle: every low spot too small at the water line of a storm is lifted out
function pudSweep(H) {
  const seen = new Uint8Array(H.length), wet = pudLine(1), top = wet + 13; for (let s = 0; s < H.length; s++) { if (seen[s] || H[s] >= top) continue; const L = [s]; let edge = 0, deep = 0; seen[s] = 1; for (let q = 0; q < L.length; q++) { const i = L[q], x = i % PUDC, y = i / PUDC | 0; if (H[i] < wet) deep++; if (!x || !y || x === PUDC - 1 || y === PUDC - 1) edge = 1; for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const X = x + a, Y = y + b, k = Y * PUDC + X; if (X < 0 || Y < 0 || X >= PUDC || Y >= PUDC || seen[k] || H[k] >= top) continue; seen[k] = 1; L.push(k); } } if (deep < 70 && !edge) for (const i of L) H[i] = 255; }
  return H;
}
const pudLine = w => w < .04 ? 0 : 22 + w * 98; // the water line on that map
function pudPiece(cx, cy, make) { const k = cx + ',' + cy; let c = puds.get(k); if (c === undefined && make) { if (puds.size > 48) puds.delete(puds.keys().next().value); const H = pudLand(cx, cy); c = H ? { H, cx, cy, n: 0 } : null; puds.set(k, c); } return c; }
function pudPaint(c, step, fair) { // colours by depth: damp earth, a dark bank at the back, muddy shallows, then the sky
  const H = c.H, line = pudLine(step / PUDSTEPS), pic = c.pic || (c.pic = mk(PUDC, PUDC)), mask = c.mask || (c.mask = mk(PUDC, PUDC)), g = pic.getContext('2d'), g2 = mask.getContext('2d'), I = g.createImageData(PUDC, PUDC), A = I.data, I2 = g2.createImageData(PUDC, PUDC), B = I2.data, seed = c.cx * 31 + c.cy * 17; c.step = step; c.fair = fair; c.n = 0; c.line = line; c.tw = new Uint8Array(PUDT * PUDT); c.gl = [];
  const at = (x, y) => H[clamp(y, 0, PUDC - 1) * PUDC + clamp(x, 0, PUDC - 1)] < line, P_ = fair ? { sh: [122, 98, 62, 150], sh2: [112, 132, 116, 186], mid: [98, 150, 166, 212], deep: [84, 148, 190, 232], sky: [176, 220, 236, 240], lip: [240, 250, 244, 190] } : { sh: [104, 88, 62, 176], sh2: [98, 104, 92, 206], mid: [82, 108, 116, 226], deep: [66, 96, 118, 240], sky: [168, 196, 206, 242], lip: [196, 214, 214, 175] };
  const put_ = (i, q) => { A[i * 4] = q[0]; A[i * 4 + 1] = q[1]; A[i * 4 + 2] = q[2]; A[i * 4 + 3] = q[3]; };
  for (let y = 0; y < PUDC; y++) for (let x = 0; x < PUDC; x++) { const i = y * PUDC + x, h = H[i]; if (h >= 255) continue; const d = line - h; if (d <= 0) { if (d > -13 && line > 30) put_(i, [52, 26, 18, d > -6 ? 112 : 58]); continue; }
    c.n++; c.tw[(y >> 4) * PUDT + (x >> 4)] = 1; B[i * 4] = 226; B[i * 4 + 1] = 238; B[i * 4 + 2] = 246; B[i * 4 + 3] = 255; const wx = c.cx * PUDC + x, wy = c.cy * PUDC + y;
    if (!at(x, y - 1)) put_(i, [44, 24, 24, 205]); else if (!at(x, y - 2)) put_(i, [58, 44, 48, 190]); else if (!at(x, y + 1)) put_(i, hash2(wx >> 2, wy, 6) > .42 ? P_.lip : P_.sh); else if (d < 5 || !at(x - 1, y) || !at(x + 1, y)) put_(i, P_.sh); else if (d < 11 || !at(x - 2, y) || !at(x + 2, y) || !at(x, y + 2)) put_(i, P_.sh2); else { const cloud = vnoise(wx / 17, wy / 3.2, 77) * .75 + vnoise(wx / 6, wy / 1.8, 78) * .25; put_(i, cloud > .6 && d > 14 ? P_.sky : d < 24 ? P_.mid : P_.deep); }
    if (d > 13 && hash2(wx, wy, 41) > .988 && at(x + 5, y) && at(x + 5, y - 2) && at(x, y - 2)) c.gl.push([x, y, 3 + (hash2(wx, wy, 42) * 5 | 0), hash2(wx, wy, 43) * TAU]); }
  g.putImageData(I, 0, 0); g2.putImageData(I2, 0, 0); return c;
}
const pudWetTile = (x, y) => { const c = puds.get((x / PUDT | 0) + ',' + (y / PUDT | 0)); return !!(c && c.tw && c.tw[(y % PUDT) * PUDT + x % PUDT]); };
function inPuddle(px, py) { // is there water at this spot that you can see? Beds, paths and buildings lie on top of it
  if (puddles < .04 || pudsOf !== MAP || px < 0 || py < 0) return false; const c = puds.get((px / PUDC | 0) + ',' + (py / PUDC | 0)); if (!c || !c.step || c.H[(py % PUDC | 0) * PUDC + (px % PUDC | 0)] >= c.line) return false; const x = px / T | 0, y = py / T | 0, o = objs()[K(x, y)]; return !soil()[K(x, y)] && !(o && o.t === 'p' && ITEMS[o.id] && ITEMS[o.id].kind === 'path') && !(MAP.id === 'farm' && (farmBld(x, y) || lotAt(x, y)));
}
const pudLayer = c => { if (!c || c.width !== VW || c.height !== VH) { c = mk(VW, VH); c.getContext('2d').imageSmoothingEnabled = false; } return c; };
function drawPuddles(g) {
  if (!outdoor() || puddles < .04) return; if (pudsOf !== MAP) { puds = new Map(); pudsOf = MAP; } const step = Math.max(1, Math.round(puddles * PUDSTEPS)), fair = S.weather !== 'storm' && S.weather !== 'rain', x0 = Math.max(0, Math.floor(camX / PUDC)), x1 = Math.min(Math.ceil(MAP.w / PUDT) - 1, Math.floor((camX + VW) / PUDC)), y0 = Math.max(0, Math.floor(camY / PUDC)), y1 = Math.min(Math.ceil(MAP.h / PUDT) - 1, Math.floor((camY + VH) / PUDC)), see = []; let busy = 0;
  for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) { const c = pudPiece(x, y, 1); if (!c) continue; if (!c.step) pudPaint(c, step, fair); else if ((c.step !== step || c.fair !== fair) && !busy) { pudPaint(c, step, fair); busy = 1; } see.push(c); }
  if (!busy) out: for (let y = y0 - 1; y <= y1 + 1; y++) for (let x = x0 - 1; x <= x1 + 1; x++) if (x >= 0 && y >= 0 && x * PUDT < MAP.w && y * PUDT < MAP.h && puds.get(x + ',' + y) === undefined) { pudPiece(x, y, 1); break out; } // one more at the edge, before you walk there
  for (const c of see) g.drawImage(c.pic, c.cx * PUDC - camX, c.cy * PUDC - camY); if (!see.some(c => c.n)) return;
  // ---- what stands beside the water stands in it too, upside down
  const old = !pudWave || pudWave.width !== VW || pudWave.height !== VH || pudShot.m !== MAP || clock < pudShot.t || clock - pudShot.t > .055 || Math.abs(camX - pudShot.x) > 9 || Math.abs(camY - pudShot.y) > 9 || pudShot.p !== P.mv;
  if (OPT.fxFull && old) { pudShot = { m: MAP, t: clock, x: camX, y: camY, p: P.mv, n: 0 }; pudMask = pudLayer(pudMask); pudPic = pudLayer(pudPic); pudWave = pudLayer(pudWave); const m = pudMask.getContext('2d'), a = pudPic.getContext('2d'), b = pudWave.getContext('2d'); let n = 0; m.clearRect(0, 0, VW, VH); a.clearRect(0, 0, VW, VH); b.clearRect(0, 0, VW, VH);
    const near = (x, y, w, d) => { for (let j = 0; j <= d; j++) for (let i = -w; i <= w; i++) if (pudWetTile((x / T | 0) + i, (y / T | 0) + j)) return true; return false; }, down = (c, x, y, base, s) => { if (x > VW || x + c.width < 0) return; n++; a.setTransform(1, 0, 0, -s, Math.round(x), Math.round(y + base * s)); a.drawImage(c, 0, 0); a.setTransform(1, 0, 0, 1, 0, 0); };
    for (const q of MAP.blds) if (!q.cond && inView((q.x + q.w / 2) * T, (q.y + 1) * T, 90) && near((q.x + q.w / 2) * T, (q.y + 1) * T, q.w >> 1, 2)) { const c = houseSprite(q); down(c, q.x * T - 4 - camX, (q.y + 1) * T - camY, c.height, .7); }
    if (MAP.id === 'farm') for (const q of S.blds) if (q.k !== 'pond' && near((q.x + BUILDS[q.k].w / 2) * T, (q.y + 1) * T, BUILDS[q.k].w >> 1, 2)) { const c = buildSprite(q.k, q.lv || 1); down(c, q.x * T - 4 - camX, (q.y + 1) * T - camY, c.height, .7); }
    const O = objs(); for (let y = Math.max(0, camY / T - 5 | 0); y <= (camY + VH) / T; y++) for (let x = Math.max(0, camX / T - 4 | 0); x <= (camX + VW) / T + 4; x++) { const o = O[K(x, y)]; if (!o) continue; if (o.t === 'tree' && near(x * T + 8, y * T + 14, 1, 3)) { const c = treeSprite(o.k, o.v); down(c, x * T + 8 - treeX(c) - camX, y * T + 13 - camY, treeY(c), .7); } else if (o.t === 'rock' && pudWetTile(x, Math.min(MAP.h - 1, y + 1))) down(rockSprite(o.c, o.v, o.ore ? ITEMS[o.ore].art[1] : ''), x * T - 1 - camX, y * T + 14 - camY, 15, .7); }
    for (const q of npcs) if (q.pic && inView(q.x, q.y) && near(q.x, q.y, 0, 1)) down(q.pic[0], q.pic[1] - q.pic[3] - camX, q.pic[2] + 1 - camY, q.pic[4], .85);
    if (!voyage && !lift && near(P.x, P.y, 0, 1)) { const c = P.fig || meFig(); down(c, P.x - c.ax - camX, P.y + 1 - camY, c.ay, .85); }
    if (n) { for (const c of see) m.drawImage(c.mask, c.cx * PUDC - camX, c.cy * PUDC - camY); const calm = stillLife(); for (let y = 0; y < VH; y += 2) b.drawImage(pudPic, 0, y, VW, 2, calm ? 0 : Math.round(Math.sin(clock * 3.1 + (y + camY) * .7) * (.5 + wind * .35)), y, VW, 2); b.globalCompositeOperation = 'destination-in'; b.drawImage(pudMask, 0, 0); b.globalCompositeOperation = 'source-over'; pudShot.n = 1; } }
  if (OPT.fxFull && pudShot.n) { g.globalAlpha = fair ? .34 : .42; g.drawImage(pudWave, pudShot.x - camX, pudShot.y - camY); g.globalAlpha = 1; } // drawn anew eighteen times a second and moved with the ground in between
  // ---- light running over the water with the wind, and the whole puddle lit up by lightning
  const calm = stillLife(); g.fillStyle = fair ? '#f8ffff' : '#dfeaf2'; for (const c of see) for (const [x, y, w, f] of c.gl) { const s = calm ? .5 : Math.sin(clock * 1.7 + f); if (s < .15) continue; g.globalAlpha = Math.min(.8, s * .8); g.fillRect(c.cx * PUDC + x - camX + (calm ? 0 : Math.round((1 - s) * 3 * wind)), c.cy * PUDC + y - camY, w, 1); }
  if (bolt > 0) { g.globalAlpha = Math.min(.62, bolt * .62); for (const c of see) g.drawImage(c.mask, c.cx * PUDC - camX, c.cy * PUDC - camY); } g.globalAlpha = 1;
}
// ---- drops falling in, and everybody who walks through
function pudLife(dt) {
  pudTick(); if (puddles < .04) return; const st = S.weather === 'storm', n = st ? 9 : S.weather === 'rain' ? 5 : 0; for (let i = 0; i < n; i++) { const x = camX + rnd(VW), y = camY + rnd(VH); if (!inPuddle(x, y) || !inPuddle(x - 3, y) || !inPuddle(x + 3, y)) continue; ring(x, y, ri(4, st ? 8 : 6), .7); if (OPT.fxFull && chance(.6)) for (const s of [-1, 1]) fx.ps.push({ x: x + s, y: y - 1, vx: s * rnd(.15, .4), vy: -rnd(.5, .95), c: '#dff0f6', t: 0, l: 13, g: .09, s: 1 }); }
  for (const q of npcs) if (q.path && q.path.length && chance(dt * 5) && inPuddle(q.x, q.y - 1)) ring(q.x, q.y, 9, .8); if (petObj && (petObj.vx || petObj.vy) && chance(dt * 6) && inPuddle(petObj.x, petObj.y - 1)) ring(petObj.x, petObj.y, 7, .8);
}
