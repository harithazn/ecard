// ---------- fallen and felled wood: twigs, stumps, logs. Everything is made of limbs: a tapering round length with bark that runs along it ----------
function limb(p, pts, r0, r1, c, seed, o = {}) { // pts: bends of the centre line; r0 to r1: how thick at each end
  const S_ = []; let len = 0; for (let i = 0; i + 1 < pts.length; i++) { const [ax, ay] = pts[i], [bx, by] = pts[i + 1], d = Math.hypot(bx - ax, by - ay), n = Math.ceil(d * 2); for (let k = 0; k < n; k++) S_.push([lerp(ax, bx, k / n), lerp(ay, by, k / n), (bx - ax) / d, (by - ay) / d, len + d * k / n]); len += d; }
  const m = Math.max(r0, r1) + 2; let x0 = 99, y0 = 99, x1 = 0, y1 = 0; for (const [x, y] of pts) { x0 = Math.min(x0, x - m); y0 = Math.min(y0, y - m); x1 = Math.max(x1, x + m); y1 = Math.max(y1, y + m); }
  for (let y = Math.floor(y0); y <= y1; y++) for (let x = Math.floor(x0); x <= x1; x++) { let best = 1, q = null, u = 0; for (const s of S_) { const f = s[4] / len, r = lerp(r0, r1, f) * (1 + (vnoise(s[4] * .35, seed, 8) - .5) * (o.knob === undefined ? .3 : o.knob)), a = x - s[0], b = y - s[1], d = Math.hypot(a, b) / Math.max(.6, r); if (d < best) { best = d; q = s; u = (a * -s[3] + b * s[2]) / Math.max(.6, r); } } if (!q) continue;
    const nx = -q[3] * u, ny = q[2] * u, l = -(nx * .55 + ny * .85), big = Math.max(r0, r1) > 4, g = vnoise(u * (big ? 4.2 : 2) + 20 + Math.sin(q[4] * .22) * .4, q[4] * (big ? .14 : .25), seed + 3); let t = l * 1.7 + (o.t || 0); if (g > .64) t -= big ? 1.5 : .8; else if (g < .3) t += .6; if (ny > .62 && best > .72) t -= .5;
    t = t > 1.2 ? 1.5 : t > .55 ? .8 : t > -.1 ? 0 : t > -.7 ? -.8 : t > -1.4 ? -1.5 : -2.2; p.set(x, y, tone(c, t)); }
  return p;
}
// the sawn or broken face: rough bark rim, rings that are not quite round, a split
function cutFace(p, cx, cy, rx, ry, c, seed, hollow) {
  for (let y = Math.floor(cy - ry - 1); y <= cy + ry + 1; y++) for (let x = Math.floor(cx - rx - 1); x <= cx + rx + 1; x++) { const a = Math.atan2((y - cy) / ry, (x - cx) / rx), d = Math.hypot((x - cx) / rx, (y - cy) / ry) + (vnoise(Math.cos(a) * 2 + 9, Math.sin(a) * 2 + 9, seed) - .5) * .22; if (d > 1) continue;
    if (hollow) { const in_ = d < .68; p.set(x, y, in_ ? tone('4a2a1c', d > .52 && (y > cy || x > cx) ? .5 : y < cy - ry * .1 ? -1.8 : -.9) : tone(c, d > .9 ? -1.3 : (x - cx) / rx + (y - cy) / ry > .3 ? .6 : -.4)); continue; }
    const ring = d * Math.max(1.9, rx * .27) % 1; p.set(x, y, tone(c, d > .88 ? ((x - cx) / rx + (y - cy) / ry > .5 ? -1.9 : -1) : ring > .66 ? -.7 : (x - cx) / rx * -.3 - (y - cy) / ry * .3 + .15)); }
  if (!hollow) { const a = seed * 2.4 % 6.28; p.line(cx + Math.cos(a) * rx * .15, cy + Math.sin(a) * ry * .15, cx + Math.cos(a) * rx * .85, cy + Math.sin(a) * ry * .85, tone(c, -2)); p.set(cx, cy, tone(c, -1.6)); }
}
function stumpArt(W, H, v, c, face, moss) { // roots grip the ground, each its own way
  const p = new Px(W, H), R = mulberry(v * 31 + 5), cx = W / 2 - .5, r = W * .29, top = H * .3, foot = H - 3, k = W / 42;
  const roots = [[-1, .8, .74], [1, .82, .76], [-.62, .97, .92], [.66, .96, .94], [.05 + (v % 2 ? .12 : -.14), 1, 1]].map(([s, y, q]) => [s * (W * .46 - 1) * (.88 + R() * .12), foot * y - R() * 1.5 * k, q]);
  for (const [i, [dx, y]] of roots.entries()) if (i < 2) limb(p, [[cx + Math.sign(dx) * r * .5, top + H * .3], [cx + dx * .62, y - H * .1], [cx + dx, y]], r * .46, 1.4 * k + .5, c, v * 7 + i, { t: dx < 0 ? 0 : -.7 });
  for (let y = Math.floor(top); y < foot - 1; y++) { const f = (y - top) / (foot - top), w = r * (1 + Math.pow(f, 2.6) * .3); for (let x = Math.ceil(-w); x <= w; x++) { const u = x / w, g = vnoise(u * 4.4 + 30 + Math.sin(y * .25 + v) * .25, y * .1, v + 11); let t = -u * 1.25 - f * .35 + .25; if (g > .62) t -= 1.4; else if (g < .32) t += .55; if (Math.abs(u) > .9) t -= .5; if (y - top < H * .19) t -= .35; p.set(cx + x, y, tone(c, t > .75 ? 1.1 : t > .2 ? .5 : t > -.4 ? -.2 : t > -1 ? -1 : t > -1.7 ? -1.7 : -2.4)); } }
  for (const [i, [dx, y]] of roots.entries()) if (i > 1) limb(p, [[cx + dx * .34, top + H * .36], [cx + dx * .52, y - H * .15], [cx + dx * .9, y]], r * .4, 1.8 * k + .4, c, v * 7 + i, { t: dx < 0 ? .25 : dx > 3 ? -.45 : 0 });
  if (v % 3 === 1) limb(p, [[cx - r * .8, top + H * .2], [cx - r * 1.5, top + H * .06]], 2.3 * k, 1.5 * k, c, v + 40); // a branch somebody missed
  if (moss) mossOn(p, v + 21, .34); cutFace(p, cx, top, r * 1.06, r * .52, face, v + 3); return p;
}
function logArt(W, H, v, c, face) {
  const p = new Px(W, H), k = W / 42, r = H * .24, L = v % 2, X = x => L ? W - 1 - x : x, end = [X(W * .26), H * .7], far = [X(W * .77), H * .52];
  limb(p, [[X(W * .72), H * .46], [X(W * .8), H * .22], [X(W * .76), H * .08]], 2.4 * k, 1.1 * k, c, v + 20, { t: -.2 }); limb(p, [[X(W * .8), H * .26], [X(W * .9), H * .14]], 1.6 * k, .9 * k, c, v + 21, { t: -.4 });
  limb(p, [end, [X(W * .55), H * .6], far], r, r * .82, c, v + 5, { knob: .16 });
  limb(p, [[X(W * .46), H * .5], [X(W * .37), H * .27], [X(W * .28), H * .2]], 2.6 * k, 1.2 * k, c, v + 22, { t: .2 }); limb(p, [[X(W * .38), H * .3], [X(W * .42), H * .13]], 1.5 * k, .8 * k, c, v + 23);
  limb(p, [[X(W * .62), H * .7], [X(W * .7), H * .86]], 2.2 * k, 1.5 * k, c, v + 24, { t: -.6 });
  mossOn(p, v + 12, .36); cutFace(p, end[0], end[1], r * .86, r * 1.04, face, v + 2, 1); return p;
}
const TWIGS = [
  p => { limb(p, [[2, 13], [9, 9], [17, 4]], 2.3, 1.3, 'a4662e', 1); limb(p, [[8, 9], [7, 4]], 1.5, .8, 'a4662e', 2); limb(p, [[12, 8], [17, 11]], 1.4, .8, 'a4662e', 3, { t: -.5 }); p.rect(1, 12, 2, 3, 'e0a860'); },
  p => { limb(p, [[17, 13], [10, 9], [3, 5]], 2.1, 1.2, '8e5426', 4, { t: -.3 }); limb(p, [[6, 6], [7, 2]], 1.2, .8, '8e5426', 5); limb(p, [[2, 13], [9, 10], [16, 3]], 2, 1.2, 'ac6e34', 6); limb(p, [[13, 6], [18, 7]], 1.1, .7, 'ac6e34', 7); p.rect(1, 12, 2, 2, 'e0a860').rect(17, 12, 1, 3, 'c88e4c'); },
  p => { limb(p, [[16, 12], [10, 11], [3, 12]], 2.5, 1.7, 'a0622c', 8); limb(p, [[8, 10], [4, 5], [5, 2]], 1.6, .8, 'a0622c', 9); limb(p, [[13, 10], [15, 5]], 1.3, .8, 'a0622c', 10); p.rect(16, 11, 2, 3, 'e0a860'); },
];
const twigSprite = v => spr('twig' + v, () => { const p = new Px(20, 17); TWIGS[v](p); return p.out(-2.8).canvas(); });
const stumpSprite = (v = 0) => spr('stump' + v, () => stumpArt(24, 21, v, '96602e', 'e4b06c').out(-2.8).canvas());
