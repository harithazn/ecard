// ---------- foliage: single leaves laid like shingles into clumps, clumps held up by branches, dark gaps left between ----------
// one leaf: a dark one underneath, a lit half, a shaded half, a pale tip
function oneLeaf(p, x, y, a, L, W, c, t) {
  const ux = Math.cos(a), uy = Math.sin(a), lit = ux * .9 - uy * .45 > 0 ? -1 : 1, at = (dx, dy, f) => { for (let i = 0; i <= L * 2; i++) { const q = i / L / 2, w = W * Math.sin(Math.PI * Math.pow(q * .86 + .1, .85)); for (let j = -w; j <= w; j += .5) f(Math.round(x + ux * i / 2 - uy * j + dx), Math.round(y + uy * i / 2 + ux * j + dy), q, j); } };
  at(0, 1, (X, Y) => p.set(X, Y, tone(c, Math.max(-3.1, t - 1.9)))); at(0, 0, (X, Y, q, j) => p.set(X, Y, tone(c, t + (j * lit > .4 ? .55 : j * lit < -.4 ? -.5 : 0) + (q > .72 ? .35 : q < .2 ? -.8 : 0))));
}
// one clump: rows of leaves from the bottom up, so every row hangs over the one below it
function clump(p, x, y, r, cols, R, gl, o = {}) {
  const fl = o.flat || .84, L = o.L || 5, W = o.W || 1.7, sx = o.sx || 4.1, sy = o.sy || 2.9; for (let a = -r; a <= r; a++) for (let b = -r * fl; b <= r * fl; b++) if ((a / r) ** 2 + (b / r / fl) ** 2 < .86) p.set(x + a, y + b + 1, tone(cols[0], -3.2));
  let k = 0; for (let b = r * fl * .86; b >= -r * fl; b -= sy, k++) { const w = Math.sqrt(Math.max(0, 1 - (b / r / fl) ** 2)) * r, n = Math.max(1, Math.round(w * 2 / sx)); for (let i = 0; i < n; i++) { const a = -w + (i + .5 + (k % 2 ? .25 : -.25)) * w * 2 / n + (R() - .5) * 1.3, bb = b + (R() - .5) * 1.4, l = -(a / r * .6 + bb / r / fl * 1.35) + .12 + gl * .6 + (R() - .5) * .35, t = l > 1.05 ? 1.45 : l > .5 ? .8 : l > .02 ? .05 : l > -.45 ? -.95 : l > -.95 ? -1.9 : -2.7; oneLeaf(p, x + a, y + bb - L * .3, Math.atan2(bb + r * 1.15, a * 1.25) + (R() - .5) * .5, L * (.85 + R() * .3), W, cols[Math.floor(R() * cols.length)], t); } }
}
function leafMass(p, blobs, cols, seed, [bx, by, brx, bry], o) { const R = mulberry(seed); [...blobs].sort((a, b) => a[1] - b[1]).forEach(([x, y, r]) => clump(p, x, y, r, cols, R, -((x - bx) / brx * .4 + (y - by) / bry * .85), o)); }
// a trunk with roots that grip the ground, and arms that reach the clumps
function trunk(p, cx, by, h, w0, w1, c, seed, arms = []) {
  for (const [d, l] of [[-1, 5.5], [1, 6], [-.35, 3], [.5, 3.4]]) limb(p, [[cx + d * w0 * .5, by - 5], [cx + d * w0, by - 1], [cx + d * l + d * w0 * .5, by + 1]], w0 * .55, .8, c, seed + d * 9, { t: d < 0 ? .1 : -.5 });
  for (const [x, y, w = 1.7] of arms) { const m = (cx + x) / 2, k = by - h * .78; limb(p, [[cx + Math.sign(x - cx), k], [m + (x - cx) * .12, (k + y) / 2 + 2], [x, y]], w, .8, c, seed + x, { t: x < cx ? 0 : -.7 }); }
  limb(p, [[cx, by - 1], [cx + (seed % 3 - 1) * 1.2, by - h * .5], [cx, by - h]], w0, w1, c, seed, { knob: .22 });
}
const TREECOL = { jungle: ['1c8a2a', '27a12a', '14803a', '36b226'], fruit: ['2f9c1e', '43b01c', '258e24'], bloom: ['e868a8', 'f48cc0', 'd84f94', 'fba8cc'], ember: ['d04a1c', 'ec7422', 'b8321f'], mist: ['56b4d0', '78d0e0', '4694c8'], pine: ['157a44', '1f8e44', '0e683e'], mangrove: ['3a9038', '52a636', '237a44'] };
const BARKCOL = { bloom: '8a5a50', ember: '6e4c46', mist: '7a7a94', jungle: '8a6244' };
// crowns, as clumps [x, y, r] around the middle of the crown. Gaps are part of the drawing
const CROWNS = {
  fruit: [[[0, -11, 9], [-13, -5, 8.5], [13, -6, 8.5], [-6, 2, 8.5], [8, 3, 9], [-17, 6, 7.5], [18, 7, 7], [-2, 11, 7]], [[-5, -12, 9], [9, -9, 8.5], [-16, -2, 8], [2, -1, 9], [18, 1, 8], [-11, 9, 8], [8, 10, 8]], [[3, -13, 9], [-10, -8, 8.5], [14, -4, 8.5], [-18, 3, 7.5], [-1, 1, 9], [12, 9, 8], [-10, 11, 7.5]]],
  jungle: [[[0, -20, 9], [-12, -13, 9], [12, -12, 9], [-18, -1, 8.5], [1, -5, 9.5], [18, 1, 8.5], [-9, 8, 9], [9, 9, 9], [-20, 11, 7], [21, 12, 6.5]], [[-3, -17, 10], [12, -14, 9], [-17, -9, 9.5], [4, -4, 10], [21, -4, 9], [-23, 4, 8], [-9, 6, 9.5], [12, 8, 9.5], [25, 8, 6.5], [-20, 14, 6]], [[-6, -19, 9], [8, -17, 8.5], [-16, -8, 8.5], [18, -7, 8.5], [1, -6, 9], [-20, 5, 8], [-6, 6, 9], [11, 5, 9], [22, 7, 7], [2, 15, 6.5]]],
  bloom: [[[-2, -13, 8], [-15, -8, 7.5], [12, -9, 8], [-22, 2, 6.5], [-7, 0, 7.5], [8, 2, 7.5], [21, 0, 7], [-14, 10, 6.5], [17, 10, 6]], [[4, -14, 8], [-9, -11, 8], [17, -7, 7.5], [-20, -3, 7], [2, -1, 7.5], [-10, 6, 7], [13, 6, 7], [24, 5, 5.5], [-22, 9, 5.5]]],
  ember: [[[0, -10, 9], [-14, -8, 8.5], [14, -8, 8.5], [-24, -2, 7], [25, -1, 7], [-9, 1, 7.5], [8, 1, 7.5], [-19, 7, 5.5], [19, 7, 5.5]], [[-6, -11, 9], [8, -10, 9], [-19, -5, 8], [21, -5, 8], [0, -1, 8], [-28, 3, 5], [12, 4, 6.5], [-12, 5, 6.5], [27, 4, 5.5]]],
  mist: [[[0, -14, 9], [-13, -7, 8.5], [13, -7, 8.5], [-20, 3, 7], [0, -2, 8.5], [20, 3, 7], [-9, 8, 7], [10, 9, 7]]],
};
function broadTree(p, kind, v, fruit, cx, by) {
  const set = CROWNS[kind] || CROWNS.fruit, B = set[v % set.length], big = kind === 'jungle', h = big ? 34 : kind === 'ember' ? 34 : 28, cy = by - h - (big ? 24 : kind === 'ember' ? 16 : 16) + (v % 3), cols = TREECOL[kind] || TREECOL.fruit, bark = BARKCOL[kind] || '96684a', w = big ? 4.4 : 3.4, f = v % 2 ? -1 : 1, bl = B.map(([x, y, r]) => [cx + x * f * (kind === 'ember' ? .9 : 1.04), cy + y * 1.08, r * .84]), low = [...bl].sort((a, b) => b[1] - a[1]);
  for (const [x, y, r] of bl) p.ell(lerp(cx, x, .7), lerp(cy, y, .66), r * .95, r * .85, tone(cols[2], -3.6), 1); // the dark inside of the crown
  trunk(p, cx, by, h + 6, w, w * .6, bark, v + 5, [...low.slice(0, 4).map(([x, y]) => [x, y + 1, 1.8]), ...low.slice(4, 7).map(([x, y]) => [x, y, 1.3])]);
  leafMass(p, bl, cols, v * 13 + strSeed(kind) % 97, [cx, cy, 27, 24], kind === 'mist' ? { L: 6.5, W: 1.3 } : kind === 'bloom' ? { L: 4, W: 1.8, sx: 3.7 } : kind === 'jungle' ? { L: 5.8, W: 1.9 } : 0);
  const R = mulberry(v + 31); if (big) for (let i = 0; i < 4; i++) { const x = cx - 20 + i * 12 + R() * 5; let y = cy + 12; while (y < by - 14 && p.get(x | 0, y | 0) !== -1) y++; const n = 6 + R() * 9; for (let k = 0; k < n; k++) { const X = x + Math.sin(k * .5) * .8; p.set(X, y + k - 2, tone('4a9a2c', -k * .08 - .3)); if (k % 3 === 1) p.set(X + (k % 2 ? 1 : -1), y + k - 2, tone('6ab83a', .2)); } }
  if (kind === 'mist') for (let i = 0; i < 13; i++) { const x = cx - 25 + i * 4.1; let y = cy + 20; while (y > cy - 10 && p.get(x | 0, y | 0) === -1) y--; const n = 7 + R() * 9; for (let k = 0; k < n; k++) p.set(x + Math.sin(k * .4 + i) * .7, y + k, tone(cols[i % 3], 1.2 - k / n * 2)).set(x + 1 + Math.sin(k * .4 + i) * .7, y + k, tone(cols[i % 3], -.8 - k / n)); }
  if (kind === 'ember' || kind === 'bloom') for (let i = 0; i < 6; i++) p.set(cx - 18 + R() * 36, by - R() * 3 + 1, tone(cols[i % 3], .4)); // fallen petals
  if (fruit) { const t = TREES[fruit]; bl.forEach(([x, y, r], i) => { const a = x + (i % 2 ? 2 : -2), c = y + r * .35; p.ell(a, c, 4.1, 4.1, '0a060c', 1).ell(a, c, 3.1, 3.1, t.c1).set(a - 1, c - 1, 'fff').line(a, c - 3, a, c - 5, '5a3a24'); }); }
}
// boughs in tiers: each tier hangs over the one below and leaves a dark slot where the trunk shows
function pineTree(p, v, cx, by) {
  const R = mulberry(v * 31 + 7), cols = TREECOL.pine, n = 6; trunk(p, cx, by, 66, 3.4, 1.2, '8a5e42', v + 2);
  for (let l = n; l >= 0; l--) { const y = by - 80 + l * 10.6 + (l ? 2 : 0), w = 5 + l * 3.5 + (l % 2 ? R() * 2 : 0), th = 7 + l * .7; for (let x = -w * .8; x <= w * .8; x++) for (let k = 2; k < th; k++) if (Math.abs(x) < w * (.25 + k / th * .5)) p.set(cx + x, y + k + 1, tone(cols[2], -2.9));
    const m = 3 + l * 2; for (let q = 0; q < 2; q++) for (let i = 0; i <= m; i++) { const u = (i / m * 2 - 1) * (q ? .72 : 1), X = cx + u * w, len = (th + 2) * (q ? .8 : .95) + (R() - .5) * 2, sx = cx + u * w * .35, sy = y - 3 + Math.abs(u) * 2 - (q ? 1 : 0), ey = sy + len * (.8 + Math.abs(u) * .1), li = -u * .75 + (q ? .35 : -.55) + (R() - .5) * .4 - l * .05;
      for (let k = 0; k <= 10; k++) { const t = k / 10, a = lerp(sx, X, Math.pow(t, .8)), b = lerp(sy, ey, Math.pow(t, 1.25)), c = cols[(i + q + l) % 3], e = 1 + t * 1.6; p.set(a, b + e + 1, tone(c, -2.8)); for (let j = -e; j <= e; j++) p.set(a + j * .7, b + Math.abs(j) * .8, tone(c, li + (j < 0 ? .5 : -.5) + (k > 8 ? .9 : k < 3 ? -.7 : 0))); } } }
  p.line(cx, by - 86, cx, by - 80, tone(cols[1], .6), 2); if (v % 2) for (let i = 0; i < 6; i++) { const a = cx - 13 + R() * 26, b = by - 26 - R() * 22; if (p.get(a | 0, b | 0) !== -1) p.ell(a, b, 1.6, 2.4, 'a8683a'); }
}
