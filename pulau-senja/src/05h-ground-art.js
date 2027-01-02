// ---------- stones, tilled soil, and what the old town left behind ----------
// A stone is cut from flat planes, so it has faces and corners. Ruins still use these blocks: x, y, width, height, seed, how flat the top is.
function stoneBlock(W, H, [bx, by, w, h, seed, top = .42], c, crisp) {
  const p = new Px(W, H), R = mulberry(seed * 97 + 13), n = 6 + (seed % 3), a = w / 2, b = h / 2, off = R() * 6.28, P = [];
  for (let i = 0; i < n; i++) { const t = off + (i + (R() - .5) * .75) / n * 6.28; P.push([Math.cos(t), Math.sin(t), .74 + R() * .24, .8 + R() * .9]); } P.push([0, 1, .8, 1.5]);
  const lit = P.map(([x, y, , s]) => { const l = (-.52 * x * s - .7 * y * s + .5) / Math.hypot(s, 1); return l > .72 ? 1.5 : l > .42 ? .8 : l > .1 ? 0 : l > -.25 ? -.9 : -1.7; }), id = (x, y) => { const u = (x + .5 - bx - a) / a, v = (y + .5 - by - b) / b; let z = top + v * .1 - u * .05, k = -1; P.forEach((q, i) => { const m = (q[2] - u * q[0] - v * q[1]) * q[3]; if (m < z) { z = m; k = i; } }); return z < 0 ? -9 : k; };
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const k = id(x, y); if (k === -9) continue; let t = k < 0 ? 1.1 : lit[k]; const r = id(x + 1, y), d = id(x, y + 1), g = q => q === -9 ? 9 : q < 0 ? 1.1 : lit[q]; if (g(r) < t - .5 || g(d) < t - .5) t += .7; else if (hash2(x >> 1, y >> 1, seed) > .86) t += crisp ? -.55 : -.4; else if (hash2(x, y, seed + 3) > .95) t += .5; p.set(x, y, tone(c, t)); }
  return p;
}
function stoneArt(W, H, blocks, c) { const p = new Px(W, H); for (const b of blocks) p.blit(stoneBlock(W, H, b, c, W > 20).out(-2.8), 0, 0); return p; }
// A rock is one heavy body. Knobs of unequal size grow out of it, half sunk, and share its light; dark seams run where they meet, and the face is pitted.
// Each shape: knobs as x, y, half width, half height (parts of the whole), how far it stands out.
const MASSES = [
  [[.44, .66, .41, .33, .3], [.72, .42, .25, .24, .52], [.31, .4, .25, .22, .5], [.52, .2, .19, .16, .6], [.22, .74, .19, .18, .62], [.8, .76, .17, .19, .55], [.55, .62, .16, .14, .78], [.74, .2, .1, .09, .5]],
  [[.5, .7, .45, .29, .3], [.34, .42, .3, .31, .46], [.7, .5, .26, .25, .56], [.6, .26, .16, .17, .5], [.16, .64, .13, .15, .6], [.45, .79, .22, .15, .66], [.27, .22, .13, .12, .66], [.86, .74, .12, .15, .56]],
  [[.52, .62, .43, .36, .3], [.6, .3, .27, .25, .48], [.27, .54, .24, .25, .55], [.78, .62, .18, .23, .62], [.4, .19, .13, .12, .58], [.52, .74, .19, .19, .64], [.19, .82, .14, .13, .62], [.66, .48, .11, .1, .82]],
  [[.47, .68, .43, .31, .3], [.27, .5, .23, .3, .5], [.62, .46, .3, .27, .46], [.5, .24, .14, .13, .6], [.8, .7, .17, .22, .62], [.36, .8, .2, .16, .66], [.73, .3, .14, .13, .7], [.59, .7, .12, .12, .78]],
  [[.5, .66, .46, .32, .3], [.5, .34, .31, .28, .44], [.2, .6, .18, .24, .56], [.75, .55, .22, .22, .58], [.64, .18, .13, .12, .62], [.62, .8, .21, .15, .66], [.33, .72, .15, .14, .7], [.3, .27, .12, .11, .66]],
];
const PEBBLEMASS = [
  [[.5, .62, .46, .36, .3], [.36, .4, .28, .26, .5], [.7, .62, .22, .24, .58]], [[.48, .6, .42, .38, .3], [.6, .34, .28, .28, .48], [.28, .7, .22, .22, .58]],
  [[.5, .66, .47, .32, .3], [.3, .5, .26, .28, .52], [.66, .44, .26, .26, .5]], [[.52, .58, .42, .4, .3], [.44, .3, .26, .24, .52], [.7, .72, .24, .22, .58]],
  [[.5, .64, .46, .34, .3], [.62, .42, .3, .3, .46], [.24, .68, .2, .22, .6], [.42, .28, .15, .14, .6]], [[.48, .62, .45, .36, .3], [.32, .42, .26, .28, .5], [.72, .52, .2, .24, .56], [.54, .76, .2, .16, .66]],
];
function rockMass(W, H, knobs, seed, c, small) {
  const p = new Px(W, H), w = W - 4, h = H - 4, id = new Int8Array(W * H).fill(-1), Z = new Float32Array(W * H), T_ = new Float32Array(W * H);
  for (let y = 1; y < H - 1; y++) for (let x = 1; x < W - 1; x++) { const wob = small ? .05 : .035, X = (x - 1.5) / w + (vnoise(x * .3, y * .3, seed) - .5) * wob * 2, Y = (y - 1.5) / h + (vnoise(x * .3 + 40, y * .3, seed) - .5) * wob * 2; let z = 0;
    knobs.forEach(([a, b, rx, ry, up], i) => { const u = (X - a) / rx, v = (Y - b) / ry, d = Math.pow(Math.abs(u), 2.5) + Math.pow(Math.abs(v), 2.5); if (d >= 1) return; const q = up + (i ? .3 : .42) * Math.pow(1 - d, .55); if (q > z) { z = q; id[y * W + x] = i; const n = Math.pow(d, .75), l = -(u * .5 + v * .86), body = -((X - .5) * .7 + (Y - .5) * 1.25); T_[y * W + x] = l * n * 1.55 + body * 1.15 + .12; } });
    Z[y * W + x] = z; }
  const at = (x, y) => id[y * W + x], out_ = [];
  for (let y = 1; y < H - 1; y++) for (let x = 1; x < W - 1; x++) { const k = at(x, y); if (k < 0) continue; let t = T_[y * W + x] + (vnoise(x * .38, y * .5, seed + 5) - .5) * .8, z = Z[y * W + x];
    const over = (a, b) => at(x + a, y + b) >= 0 && at(x + a, y + b) !== k && Z[(y + b) * W + x + a] > z; // tucked in beside something that stands out
    if (over(0, -1) || over(-1, 0)) t = -2.7; else if (over(1, 0) || over(0, 1)) t -= 1; else if (y > 2 && over(0, -2) || over(-1, -1)) t -= .9; else if (at(x, y - 1) !== k || at(x - 1, y) !== k) t += .5;
    t = t > 1.05 ? 1.5 : t > .5 ? .8 : t > -.08 ? 0 : t > -.62 ? -.75 : t > -1.25 ? -1.4 : t > -2.2 ? -2 : -2.7; out_.push([x, y, t]); }
  for (const [x, y, t] of out_) p.set(x, y, tone(c, t));
  const R = mulberry(seed * 13 + 1); for (let i = 0; i < W * H / (small ? 70 : 48); i++) { const x = 3 + R() * (W - 7) | 0, y = 4 + R() * (H - 8) | 0, k = at(x, y); if (k < 0 || [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [2, 0]].some(([a, b]) => at(x + a, y + b) !== k)) continue; p.set(x, y, tone(c, -1.9)); if (R() < .5) p.set(x + 1, y, tone(c, -1.3)); p.set(x + (R() < .5 ? 1 : 0), y + 1, tone(p.get(x, y + 1), .45)); }
  return p;
}
// moss settles on a few upper ledges and thins out; it never lies over the whole rock like a cloth
function mossOn(p, seed, amount = .4, c = '6f9a38') { // it takes the light and the seams of what it grows on
  const lum = q => (q >> 16) * .3 + (q >> 8 & 255) * .6 + (q & 255) * .1, L = [...p.d].filter(q => q !== -1).map(lum).sort((a, b) => a - b), mid = L[L.length * .6 | 0], top = []; for (let x = 0; x < p.w; x++) { let y = 0; while (y < p.h && p.get(x, y) === -1) y++; top[x] = y; }
  const cover = (x, y) => p.get(x, y) !== -1 && vnoise(x * .17, y * .22, seed + 70) * .8 + hash2(x, y >> 1, seed) * .12 + .2 - (y - top[x]) / p.h * .75 > 1 - amount, Q = []; for (let x = 1; x < p.w - 1; x++) for (let y = 1; y < p.h - 1; y++) if (cover(x, y)) { const l = lum(p.get(x, y)) / mid, t = l > 1.2 ? 1 : l > 1.03 ? .5 : l > .82 ? 0 : l > .6 ? -.9 : -2.2; Q.push([x, y, cover(x, y + 1) ? t : Math.min(t, -1.2)]); }
  for (const [x, y, t] of Q) p.set(x, y, tone(c, t)); return p; }
let rockSprite = (c, v, ore) => spr('rock' + c + v + (ore || ''), () => {
  const p = rockMass(18, 18, PEBBLEMASS[v % 6], v * 5 + 3, c, 1).out(-2.9), R = mulberry(v + 5); if (ore) for (let i = 0, k = 0; k < 4 && i < 60; i++) { const x = 3 + R() * 11 | 0, y = 5 + R() * 9 | 0; if ([[0, 0], [2, 0], [0, 2], [2, 1]].some(([a, b]) => p.get(x + a, y + b) === -1)) continue; k++; p.rect(x, y, 3, 2, ore).set(x + 1, y - 1, tone(ore, 1.6)).set(x, y, 'ffffff').rect(x + 1, y + 2, 2, 1, tone(ore, -1.8)); }
  return p.canvas();
});
function cragArt(k, c, v) {
  const p = k === 'basalt' ? new Px(42, 40) : rockMass(42, 40, MASSES[v % 5], v * 11 + 2, c), R = mulberry(v * 7 + 3);
  if (k === 'basalt') { for (let i = 0; i < 6; i++) { const x = 3 + i * 6, h = 14 + Math.round([[6, 13, 18, 15, 9, 1], [1, 8, 5, 16, 19, 11], [15, 19, 9, 3, 12, 7], [9, 3, 14, 18, 7, 13], [18, 12, 15, 5, 9, 2]][v % 5][i]), b = 38 - (i % 2); for (let y = b - h; y < b; y++) for (let q = 0; q < 6; q++) p.set(x + q, y, tone(c, (q < 2 ? .8 : q > 3 ? -1.2 : 0) + ((y + i * 5 + v) % 11 === 0 ? -1.2 : 0))); p.poly([[x, b - h], [x + 2, b - h - 2], [x + 5, b - h - 2], [x + 6, b - h], [x + 5, b - h + 2], [x + 1, b - h + 2]], tone(c, 1.7)); } return p.out(); }
  return p;
}
// ---- tilled soil: one soft patch of turned earth, however many squares it covers. mask: up 1, right 2, down 4, left 8, then the four corners
// Drawn 3 pixels larger all round: the earth thins out and crumbles over the ground beside it, with no hard rim.
function soilSprite(wet, mask, v) {
  return spr('soil' + wet + '/' + mask + '/' + v, () => {
    const cv2 = document.createElement('canvas'); cv2.width = cv2.height = 22; const g2 = cv2.getContext('2d'), c = wet ? '6e4226' : 'a0642f', up = mask & 1, rt = mask & 2, dn = mask & 4, lf = mask & 8, R = mulberry(v * 31 + 7), OUT = 1.6, RAD = 7.5;
    // an edge wanders in and out, but always comes back to the same place at the corners of the square so that neighbours meet
    const wob = (t, k) => Math.sin(clamp(t, 0, 16) / 16 * Math.PI) * (Math.sin(t * .9 + v * 2.1 + k * 1.7) * 1.3 + (hash2(t / 2 | 0, v + k * 7, 6) - .5) * 2.4);
    const depth = (x, y) => { // how far inside the patch a pixel lies
      let d = 9; const X = x + .5, Y = y + .5, L = X + OUT + wob(Y, 1), Q = 16 - X + OUT + wob(Y, 2), U = Y + OUT + wob(X, 3), D = 16 - Y + OUT + wob(X, 4);
      const round = (a, b) => a < RAD && b < RAD ? RAD - Math.hypot(RAD - a, RAD - b) : Math.min(a, b);
      if (!lf) d = Math.min(d, L); if (!rt) d = Math.min(d, Q); if (!up) d = Math.min(d, U); if (!dn) d = Math.min(d, D);
      if (!lf && !up) d = Math.min(d, round(L, U)); if (!rt && !up) d = Math.min(d, round(Q, U)); if (!lf && !dn) d = Math.min(d, round(L, D)); if (!rt && !dn) d = Math.min(d, round(Q, D));
      for (const [a, b, m, X0, Y0] of [[up, rt, 16, 16, 0], [dn, rt, 32, 16, 16], [dn, lf, 64, 0, 16], [up, lf, 128, 0, 0]]) if (a && b && !(mask & m)) d = Math.min(d, Math.hypot(X - X0, Y - Y0) + OUT);
      return d;
    };
    const dot = (x, y, col, a) => { g2.globalAlpha = a; g2.fillStyle = '#' + hx(col).toString(16).padStart(6, '0'); g2.fillRect(x + 3, y + 3, 1, 1); };
    for (let y = -3; y < 19; y++) for (let x = -3; x < 19; x++) {
      if (x < 0 && lf || x > 15 && rt || y < 0 && up || y > 15 && dn) continue; // the next square paints there itself
      const d = depth(x, y), n = hash2(x + 40 + v * 17, y + 40, 4); if (d <= -.4) continue; let t = n > .92 ? .6 : n < .08 ? -.6 : 0;
      if (d < .5) { if (n > .72) dot(x, y, tone(c, -.3), .55); continue; } // loose crumbs
      if (d < 1.5) { dot(x, y, tone(c, .3), n > .55 ? .62 : .3); continue; }
      if (d < 2.6) { dot(x, y, tone(c, .2 + t), n > .3 ? .82 : .58); continue; }
      if (d < 4 && !up && y < 6) t -= .7; else if (d < 4 && !dn && y > 10) t += .6; // the bed lies a little lower than the ground
      dot(x, y, tone(c, t), 1);
    }
    const clod = (x, y, t) => { if (depth(x, y) > 3) dot(x, y, tone(c, t), 1); };
    for (let i = 0; i < 5; i++) { const x = 2 + (i * 5 + R() * 3) % 11 | 0, y = 3 + i * 2.3 + R() | 0; if (i % 2) { clod(x, y, 1); clod(x + 1, y, .8); clod(x + 1, y + 1, -1); clod(x, y + 1, -.6); } else { clod(x, y, -.9); clod(x + 1, y, -.9); clod(x + 2, y - 1, -.7); } }
    return cv2;
  });
}
const soilMask = (So, x, y) => [[0, -1], [1, 0], [0, 1], [-1, 0], [1, -1], [1, 1], [-1, 1], [-1, -1]].reduce((m, [a, b], i) => m | (So[K(x + a, y + b)] ? 1 << i : 0), 0);
// ---- New Sundown before you: dead trees and the ruins of the first town
let deadTreeSprite = v => spr('deadtree' + v, () => {
  const p = new Px(40, 50), c = ['7c6458', '6e5c5c', '866a50'][v % 3], R = mulberry(v * 53 + 19), H = [25, 20, 28, 13, 23, 17][v % 6], lean = [0, 4, -3, 0, -5, 3][v % 6];
  const limb = (x, y, a, len, th) => { const X = x + Math.cos(a) * len, Y = y + Math.sin(a) * len; p.line(x, y, X, Y, tone(c, -.7), th); p.line(x - (th > 1 ? 1 : 0), y, X, Y, tone(c, .9)); if (len > 4) { limb(X, Y, a - .35 - R() * .4, len * .62, th - 1); limb(X, Y, a + .3 + R() * .5, len * .55, th - 1); } };
  for (const [a, w] of [[-1, 8], [1, 8], [-.3, 5], [.5, 5]]) p.poly([[17, 40], [20 + a * w, 48], [20 + a * w + 2, 48], [23, 40]], tone(c, a < 0 ? .3 : -1));
  for (let y = 0; y < H; y++) { const t = y / H, w = 3.6 - t * 1.5, x = 20 + lean * t * t; for (let q = -w; q <= w; q++) p.set(x + q, 46 - y, tone(c, (q < -1 ? 1 : q > 1 ? -1.4 : 0) + (hash2(q + 9 | 0, y >> 2, v) > .75 ? -.9 : 0))); }
  const tx = 20 + lean, ty = 47 - H; if (v % 6 === 3) p.poly([[tx - 4, ty + 1], [tx - 3, ty - 5], [tx - 1, ty - 1], [tx + 1, ty - 7], [tx + 3, ty + 1]], tone(c, .7)); else { limb(tx, ty, -2.3 - R() * .3, 8, 2); limb(tx, ty, -.9 + R() * .3, 9, 2); limb(tx, ty, -1.6, 6, 2); } limb(20 + lean * .3, 46 - H * .55, v % 2 ? -.5 : -2.6, 6, 2);
  p.ell(20, 37, 1.6, 2.2, '2a1c1c', 1); return p.out().canvas();
});
let scrapSprite = v => spr('scrapheap' + v, () => {
  const p = new Px(24, 26), wood = 'a06c3c', rust = 'b8582c', brick = 'b8604a';
  if (v % 6 === 0) { for (const [x, y, l, d, k] of [[1, 20, 21, 0, -.5], [3, 16, 19, -1, .2], [1, 12, 17, 1, -.2], [6, 8, 13, -2, .5]]) for (let q = 0; q < l; q++) { const Y = y + Math.round(q / l * d); p.rect(x + q, Y, 1, 4, tone(wood, k + (q > l - 3 ? 1 : 0))).set(x + q, Y, tone(wood, k + 1.1)).set(x + q, Y + 3, tone(wood, k - 1.5)); if (q === 3 || q === l - 5) p.set(x + q, Y + 1, 'e4e4e4'); } }
  if (v % 6 === 1) { p.ell(12, 21, 7, 3.4, rust); for (let y = 7; y < 21; y++) for (let x = -7; x < 7; x++) p.set(12 + x, y, tone(rust, (x < -4 ? 1 : x > 3 ? -1.4 : 0) + (hash2(x + 9, y >> 1, 3) > .8 ? -.9 : 0) + (y === 11 || y === 17 ? 1.1 : y === 12 || y === 18 ? -1.4 : 0))); p.ell(12, 7, 7, 3, tone(rust, .6), 1).ell(12, 7, 5.4, 2, '2c1a18', 1).rect(9, 13, 5, 3, '4a90b0'); }
  if (v % 6 === 2) { const top = [15, 9, 5, 7, 12, 18]; for (let i = 0; i < 6; i++) for (let y = top[i]; y < 24; y++) for (let x = i * 4 - 1; x < i * 4 + 3; x++) { const r = (y >> 2), m = y % 4 === 3 || (x + (r % 2) * 3) % 6 === 5; p.set(x + 1, y, m ? 'd0b89c' : tone(brick, (hash2((x + (r % 2) * 3) / 6 | 0, r, 7) - .5) * 1.8 + (y === top[i] ? 1.2 : 0))); } p.rect(17, 21, 5, 3, brick).rect(17, 21, 5, 1, tone(brick, 1.2)); }
  if (v % 6 === 3) { for (let i = 0; i < 90; i++) { const a = i / 90 * TAU; p.ell(12 + Math.cos(a) * 8.6, 14 + Math.sin(a) * 8.6, 1.2, 1.2, tone(wood, -Math.sin(a + .7) * 1.2), 1); } for (const a of [.4, 1.45, 2.5, 4.6, 5.65]) p.line(12, 14, 12 + Math.cos(a) * 8, 14 + Math.sin(a) * 8, tone(wood, .3), 2); p.ell(12, 14, 2.4, 2.4, '8a94a0').rect(1, 22, 9, 3, tone(wood, -.5)).rect(1, 22, 9, 1, tone(wood, .8)); }
  if (v % 6 === 4) { p.box(3, 10, 17, 14, wood).rect(5, 12, 13, 10, tone(wood, -1.9)); for (const x of [5, 9, 14]) p.rect(x, 12, 3, x === 9 ? 5 : 10, tone(wood, .4)).rect(x, 12, 1, x === 9 ? 5 : 10, tone(wood, 1.2)); p.poly([[2, 10], [16, 3], [19, 5], [6, 11]], tone(wood, .7)).ell(12, 21, 2, 1.6, 'e8dcc0', 1); for (const [x, y] of [[4, 11], [18, 11], [4, 22], [18, 22]]) p.set(x, y, 'e0e0e0'); }
  if (v % 6 === 5) { const m = '7c98a4'; p.line(2, 21, 19, 13, m, 4).line(2, 19, 18, 11, tone(m, 1.4)).ell(19, 12, 2.6, 3.6, tone(m, .8), 1).ell(19, 12, 1.4, 2.3, '1c2430', 1); for (let i = 0; i < 8; i++) { const a = i / 8 * TAU; p.rect(8 + Math.cos(a) * 5, 14 + Math.sin(a) * 5, 3, 3, tone(rust, -.4)); } p.ell(9, 15, 5, 5, rust).ell(9, 15, 1.8, 1.8, '2a1a18', 1).line(12, 23, 21, 21, rust, 2); }
  return p.out().canvas();
});
// ---- fences join to whatever fence or gate stands beside them. links: right 1, left 2, up 4, down 8
let fenceLinks = (O, x, y) => [[1, 0], [-1, 0], [0, -1], [0, 1]].reduce((m, [a, b], i) => { const o = O[K(x + a, y + b)]; return m | (o && o.t === 'p' && (o.id === 'fence' || o.id === 'garden_gate' && i < 2) ? 1 << i : 0); }, 0);
let fenceSprite = (st, m) => spr('fence' + st + '/' + (m &= 15), () => {
  const p = new Px(18, 25), [, a, b] = FINISHES.fence[st || 0] || FINISHES.fence[0], rail = (x, w) => { for (const y of [11, 17]) p.rect(x, y, w, 3, b).rect(x, y, w, 1, tone(b, 1.2)).rect(x, y + 2, w, 1, tone(b, -1.2)); };
  if (m & 1) rail(10, 8); if (m & 2) rail(0, 8); if (!m) rail(3, 12);
  const run = m & 8, foot = run ? 16 : 23; if (run) p.rect(7, 16, 4, 9, b).rect(7, 16, 1, 9, tone(b, 1.1)).rect(10, 16, 1, 9, tone(b, -1.2)); if (m & 4) p.rect(7, 5, 4, 4, b).rect(7, 5, 1, 4, tone(b, 1.1)).rect(10, 5, 1, 4, tone(b, -1.2));
  p.rect(6, 7, 6, foot - 7, a).rect(6, 7, 2, foot - 7, tone(a, .9)).rect(10, 7, 2, foot - 7, tone(a, -1.1)).rect(7, 6, 4, 1, tone(a, 1.6)).rect(6, 7, 6, 1, tone(a, 1.4)).rect(6, foot - 1, 6, 1, tone(a, -1.6)); return p.out().canvas();
});
