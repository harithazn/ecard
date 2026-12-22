// ---------- foliage built from hundreds of small overlapping leaves ----------
function leafMass(p, blobs, cols, seed, bounds) {
  const R = mulberry(seed), [bx, by, brx, bry] = bounds, st = [];
  for (const [x, y, r] of blobs) p.ell(x, y, r, r * .92, tone(cols[0], -3), 1);
  for (const [x, y, r] of blobs) { const n = Math.round(r * r * .62); for (let i = 0; i < n; i++) { const a = R() * TAU, q = Math.sqrt(R()) * r, lx = x + Math.cos(a) * q, ly = y + Math.sin(a) * q * .92; const gl = -((lx - bx) / brx * .42 + (ly - by) / bry * .8), ll = -(Math.cos(a) * .45 + Math.sin(a) * .9) * q / r; st.push([lx, ly, gl * .9 + ll * .75 + (R() - .5) * .4, R()]); } }
  st.sort((a, b) => a[1] - b[1]);
  for (const [x, y, l, r] of st) { const c = cols[Math.floor(r * cols.length)], t = l > .95 ? 1.7 : l > .55 ? .95 : l > .15 ? .1 : l > -.25 ? -.95 : l > -.7 ? -2 : -3, X = Math.round(x), Y = Math.round(y);
    p.set(X, Y - 1, tone(c, t + .7)).set(X + 1, Y - 1, tone(c, t + .5)).set(X - 1, Y, tone(c, t + .3)).set(X, Y, tone(c, t)).set(X + 1, Y, tone(c, t)).set(X + 2, Y, tone(c, t - .5)); p.set(X - 1, Y + 1, tone(c, t - 1.1)); if (r > .35) p.set(X + 2, Y + 1, tone(c, t - 1.4)); }
}
function trunk(p, cx, by, h, w0, w1, c, seed, bend = 0) {
  for (let i = 0; i < h; i++) { const t = i / h, w = lerp(w0, w1, t) + (i < 6 ? (6 - i) ** 1.5 * .22 : 0), x0 = cx + bend * t * t; for (let k = -Math.round(w); k <= Math.round(w); k++) { const u = k / w, g = hash2(Math.round(k * 1.3 + 40), (i + k * 2) / 5 | 0, seed); p.set(x0 + k, by - i, tone(c, (u < -.55 ? 1 : u < -.1 ? .3 : u < .45 ? -.6 : -1.7) + (g > .74 ? -1.1 : g < .16 ? .7 : 0))); } }
  for (const d of [-1, 1]) p.line(cx + d * (w0 + 1), by, cx + d * (w0 + 4), by + 1, tone(c, d < 0 ? 0 : -1.6), 2);
}
function palmFrond(p, x, y, ang, len, c, shadeT, droop) {
  let px = x, py = y, vx = Math.cos(ang), vy = Math.sin(ang); const pts = []; for (let i = 0; i < len; i++) { px += vx; py += vy; vy += droop; const m = Math.hypot(vx, vy); vx /= m; vy /= m; pts.push([px, py, vx, vy]); }
  pts.forEach(([a, b, ux, uy], i) => { const t = i / len, L = (Math.sin(Math.min(1, t * 1.25 + .16) * Math.PI) * 7 + 1.4) * (len / 24); if (i % 2 === 0 || i > len - 4) for (const s of [-1, 1]) { const nx = -uy * s * .72 + ux * .62, ny = ux * s * .72 + uy * .62 + .28; for (let k = 0; k <= L; k++) { const dr = k * k * .028; p.set(a + nx * k, b + ny * k + dr, tone(c, shadeT + (s * (ux > 0 ? 1 : -1) < 0 ? .7 : -.7) - k / L * .8 + (i % 4 === 0 ? .35 : 0))); } } });
  pts.forEach(([a, b], i) => p.set(a, b, tone(c, shadeT + 1.6 - i / len)));
}
const TREECOL = { jungle: ['1c8a2a', '27a12a', '0f7434', '36b226'], fruit: ['2f9c1e', '43b01c', '1d8626'], bloom: ['e868a8', 'f48cc0', 'd84f94', 'fba8cc'], ember: ['d04a1c', 'ec7422', 'a82e28'], mist: ['56b4d0', '78d0e0', '4694c8'], pine: ['157a44', '1f8e44', '0e683e'], mangrove: ['3a9038', '52a636', '237a44'] };
function treeSprite(kind, v, fruit) {
  return spr('tree_' + kind + v + (fruit || ''), () => {
    const p = new Px(72, 92), cx = 36, by = 88, R = mulberry(v * 77 + strSeed(kind));
    if (kind === 'palm') {
      const lean = [-9, 7, -3, 10, 0, -12][v % 6], H = 50 + (v % 3) * 4; let tx = cx, ty = by;
      for (let i = 0; i < H; i++) { const t = i / H, x = cx + lean * Math.pow(t, 1.7), w = i < 5 ? 4.4 - i * .3 : 2.7 - t * .7, ring = i % 5; for (let k = -Math.round(w); k <= Math.round(w); k++) { const u = k / w; p.set(x + k, by - i, tone('b98d5e', (u < -.5 ? 1.2 : u < 0 ? .4 : u < .5 ? -.5 : -1.8) + (ring === 0 ? -1.4 : ring === 1 ? .6 : 0))); } tx = x; ty = by - i; }
      const g = '2fa62a'; for (const [a, l, s, d] of [[-2.2, 20, -1.8, .035], [-.94, 20, -1.8, .035], [-3.05, 22, -1.2, .045], [-.1, 22, -1.2, .045], [-1.75, 17, -.9, .05]]) palmFrond(p, tx, ty, a, l, g, s, d);
      [[-3, 3], [3, 4], [0, 5.5]].forEach(([a, b], i) => p.ell(tx + a, ty + b, 2.8, 2.8, ['8a5a34', '9c6a3c', '7a4c30'][i]));
      for (const [a, l, s, d] of [[-2.62, 25, 0, .046], [-.52, 25, -.2, .046], [-1.98, 21, .6, .052], [-1.15, 21, .4, .052], [2.95, 18, -.4, .05], [.2, 18, -.6, .05]]) palmFrond(p, tx, ty, a, l, g, s, d);
    } else if (kind === 'banana') {
      trunk(p, cx, by, 30, 3.6, 2.6, '9cbc58', v); const L = (a, len, s) => { let x = cx, y = by - 28, vx = Math.cos(a), vy = Math.sin(a); for (let i = 0; i < len; i++) { x += vx; y += vy; vy += .03; const w = Math.sin(Math.min(1, i / len * 1.05 + .06) * Math.PI) * 5.6; for (let k = -w; k <= w; k++) { if ((i + 1) % 6 === 0 && Math.abs(k) > w * .55) continue; p.set(x - vy * k, y + vx * k, tone('5dba3e', s + (Math.abs(k) < .6 ? 1.8 : k * (vx > 0 ? 1 : -1) < 0 ? .7 : -.6) + (i % 3 === 0 ? -.35 : 0))); } } };
      L(-2.2, 27, -1.3); L(-.94, 27, -1.4); L(-1.6, 30, -.8); L(-2.75, 25, .1); L(-.4, 25, -.1); [[4, 6], [5, 9], [3, 11], [6, 7]].forEach(([a, b]) => p.ell(cx + a, by - 28 + b, 1.6, 2.4, 'f6d23c'));
    } else if (kind === 'mangrove') {
      for (const [d, m] of [[-15, -.5], [-9, .1], [13, -1.2], [8, -.6], [2, 0]]) for (let i = 0; i <= 24; i++) { const t = i / 24, x = cx + d * Math.pow(1 - t, .6), y = by - t * 24; p.set(x, y, tone('8a6a54', m + .6)).set(x + 1, y, tone('8a6a54', m)).set(x + 2, y, tone('8a6a54', m - 1.2)); }
      trunk(p, cx, by - 22, 18, 3, 2.4, '8a6a54', v); const b = []; for (let i = 0; i < 11; i++) { const a = R() * TAU, r = 5 + R() * 14; b.push([cx + Math.cos(a) * r * 1.2, by - 50 + Math.sin(a) * r * .55, 7 + R() * 3]); } leafMass(p, b, TREECOL.mangrove, v + 3, [cx, by - 50, 26, 17]);
    } else if (kind === 'pine') {
      trunk(p, cx, by, 18, 3.4, 3, '8a5e42', v); for (let l = 5; l >= 0; l--) { const y = by - 76 + (5 - l) * 0 + l * 11.5, w = 6 + l * 3.6, b = []; }
      const st = []; for (let i = 0; i < 1100; i++) { const q = Math.pow(R(), .62), y = by - 82 + q * 70, tier = (q * 6) % 1, w = 1.5 + q * 17 + tier * 6.5, u = (R() * 2 - 1); st.push([cx + u * w, y + Math.abs(u) * 3.4, u, tier, R()]); } st.sort((a, b) => a[1] - b[1]);
      for (const [x, y, u, tier, r] of st) { const c = TREECOL.pine[Math.floor(r * 3)], t = -u * .9 + (tier > .72 ? .9 : tier < .22 ? -1.7 : -.2) + (r - .5) * .5; p.set(x, y, tone(c, t + .5)).set(x + Math.sign(u || 1), y + 1, tone(c, t)).set(x, y + 1, tone(c, t - .7)).set(x + Math.sign(u || 1) * 2, y + 2, tone(c, t - .5)); }
    } else {
      const big = kind === 'jungle' && v % 2, h = big ? 34 : 28, cy = by - h - (big ? 20 : 17), rx = big ? 27 : 23, ry = big ? 22 : 19; trunk(p, cx, by, h, big ? 4.6 : 3.6, big ? 3.4 : 2.7, kind === 'bloom' ? '8a5a50' : kind === 'ember' ? '5e4444' : '96684a', v); p.line(cx - 1, by - h + 6, cx - 9, by - h - 4, tone('96684a', -.6), 3).line(cx + 1, by - h + 8, cx + 10, by - h - 3, tone('96684a', -1.6), 3);
      const b = [[cx, cy, 13]]; for (let i = 0; i < 9; i++) { const a = i / 9 * TAU + R() * .4; b.push([cx + Math.cos(a) * (rx - 9), cy + Math.sin(a) * (ry - 8), 8.5 + R() * 2.4]); } leafMass(p, b, TREECOL[kind] || TREECOL.fruit, v * 13 + 5, [cx, cy, rx, ry]);
      if (kind === 'jungle') for (let i = 0; i < 4; i++) { const x = cx - 18 + i * 11 + R() * 5, y = cy + 10 + R() * 5; for (let k = 0; k < 9 + R() * 8; k++) p.set(x + Math.sin(k * .5) * .7, y + k, tone('5cae48', -k * .12)); }
      if (fruit) { const t = TREES[fruit]; [[-12, -7], [2, -11], [13, -4], [-15, 5], [-3, 1], [8, 7], [-7, 12], [16, 7]].forEach(([a, c]) => { p.ell(cx + a, cy + c + 1, 3.3, 3.3, tone(t.c1, -3), 1).ell(cx + a, cy + c, 2.7, 2.7, t.c1).set(cx + a - 1, cy + c - 1, 'fff').set(cx + a, cy + c - 3, '5a3a24'); }); }
    }
    return p.out(-2.6).canvas();
  });
}
const TREEW = 72, TREEH = 92;
// ---------- people: 18 px wide, 34 px tall, three-quarter shading, four directions, four step frames ----------
// portraits know many more hair styles and outfits than a 24-pixel body can hold; this picks the closest small version
const MINIHAIR = { wavy: 'long', half: 'long', dread: 'long', twin: 'twin', braid: 'pony', mullet: 'long', updo: 'bun', topknot: 'bun', messy: 'messy', wild: 'spiky', slick: 'short', under: 'short', pixie: 'short' };
const MINIHAT = { bucket: ['hat_bucket', '7a9a6a', '4a6a4a'], cap: ['hat_cap', '3a6ac8', 'fff'], captain: ['hat_cap', '2a3a6a', 'f4c84a'], fez: ['hat_fez', 'b8283a', 'f4c84a'], goggles: ['hat_band', '6a4a2a', '8ad0e8'], straw: ['hat_cone', 'e8c870', 'c8943a'], tri: ['hat_tri', '3a2a3a', 'f4c84a'], turban: ['hat_turban', 'e8a83a', 'c8502a'], wrap: ['hat_turban', 'd8584a', 'f4d06a'] };
function miniLook(L0) { if (L0.mini) return L0; const L = { ...L0, mini: 1 }, F = L.f, o = L.out; if (L.apron && !/^[0-9a-f]{3,6}$/.test(L.apron)) L.apron = 'f0e4cc'; L.hs = MINIHAIR[L.hs] || L.hs; if (o === 'robe' || o === 'kebaya' && F || L.dress) { L.dress = 1; } if (o === 'melayu') L.sarong = 1; if (L.phat && !L.hat) L.hat = L.phat; if (L.ph && !L.hat) L.mhat = MINIHAT[L.ph]; return L; }
function personPx(L, dir, fr) {
  L = miniLook(L);
  const p = new Px(24, 40), S = hx(L.skin || 'e9b48a'), H = hx(L.hair || '2a1c1a'), C = hx(L.shirt || 'd54'), Q = hx(L.pants || '46a'), shoe = L.shoe || '7a4a30', side = dir === 1 || dir === 2, st = [0, 1, 0, -1][fr], cx = 12, kid = L.kid ? 1 : 0, dn = (fr % 2) + (kid ? 4 : 0), m = dir === 1 ? -1 : 1;
  const R4 = (x, y, w, h, c) => { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const u = w < 2 ? 0 : i / (w - 1); p.set(x + i, y + j, tone(c, (u < .2 ? .8 : u < .6 ? 0 : u < .85 ? -.7 : -1.5) + (j === h - 1 ? -.7 : 0))); } };
  const legY = 28 + (kid ? 1 : 0), foot = 36, torsoY = 19 + dn * 1, tH = legY - torsoY + 1;
  // legs or skirt
  if (L.sarong || L.dress) { const c = L.dress ? C : Q, top = L.dress ? torsoY + 4 : legY - 2; for (let y = top; y < 35; y++) { const w = 4 + (y - top) / (35 - top) * 1.6; for (let x = -w; x <= w; x++) { const u = x / w, f = Math.sin(x * 1.5 + st * (y - top) * .12); p.set(cx + x, y, tone(c, (u < -.5 ? .8 : u < .2 ? 0 : u < .7 ? -.8 : -1.6) + (f > .75 ? -.7 : 0))); } } for (let x = -5; x < 6; x += 2) p.set(cx + x, 33, tone(c, 2)).set(cx + x + 1, 32, tone(c, 1.4)); R4(cx - 4 + (st > 0 ? 1 : 0), 35, 3, 2 - (st > 0 ? 1 : 0), shoe); R4(cx + 1 + (st < 0 ? 1 : 0), 35, 3, 2 - (st < 0 ? 1 : 0), shoe); }
  else if (side) { const a = st * 2.4; for (const [o, d] of [[-a, -1.2], [a, 0]]) for (let y = legY; y < foot; y++) { const t = (y - legY) / (foot - legY), x = cx - 2 + o * t * m; for (let i = 0; i < 4; i++) p.set(x + i, y, tone(y > foot - 3 ? shoe : Q, d + (i === 0 ? .6 : i === 3 ? -1 : 0))); if (y === foot - 1) p.set(x + (m > 0 ? 4 : -1), y, tone(shoe, d)); } }
  else for (const [x, up] of [[cx - 4, st > 0], [cx + 1, st < 0]]) { const e = foot - (up ? 2 : 0); R4(x, legY, 4, e - legY - 2, Q); R4(x, e - 2, 4, 2, shoe); p.set(x, e - 2, tone(shoe, 1.4)); }
  if (!side && !L.sarong && !L.dress) p.rect(cx, legY + 1, 1, 6, tone(Q, -2.2));
  // torso
  const bg = L.body === 'big' ? 2 : 0, thn = L.body === 'thin' ? 1 : 0, tw = (side ? 6 : 9) + bg - thn * (side ? 1 : 2), tx = cx - (side ? 3 : 4) - (bg >> 1) + thn; R4(tx, torsoY, tw, tH, C); if (!side) { p.set(tx, torsoY, -1).set(tx + tw - 1, torsoY, -1); } p.rect(tx, torsoY + tH - 2, tw, 1, tone(L.dress ? C : L.sash || '6a4028', L.dress ? -1.4 : 0));
  if (dir === 0) { p.poly([[cx - 2, torsoY], [cx + 3, torsoY], [cx + .5, torsoY + 3]], tone(S, -.6)); if (!L.apron) for (let y = 3; y < tH - 2; y += 2) p.set(cx, torsoY + y, tone(C, 1.8)); else { R4(cx - 3, torsoY + 3, 7, tH + 3, hx(L.apron)); p.line(cx - 3, torsoY + 3, cx - 3, torsoY, L.apron).line(cx + 3, torsoY + 3, cx + 3, torsoY, L.apron).rect(cx - 1, torsoY + 6, 3, 1, tone(L.apron, -1.6)); } if (L.sash) p.line(cx - 4, torsoY + 1, cx + 3, torsoY + tH - 3, L.sash, 2); }
  { const U = hx(L.trim || 'f4e8c8'), o = L.out, X = tx + tw - 1; if (dir === 3) { if (o === 'coat' || o === 'hood') { R4(tx, torsoY, tw, tH + (o === 'coat' ? 4 : 0), C); } if (o === 'hood') p.ell(cx, torsoY + 1, 5, 2.4, tone(C, -.8)); if (o === 'armor') p.rect(tx, torsoY + 3, tw, 1, U).rect(tx, torsoY + 6, tw, 1, U); }
    else { if (o === 'vest') { for (let y = 0; y < tH - 1; y++) { const w = side ? 2 : 3; for (let i = 0; i < w; i++) { p.set(tx + i, torsoY + y, tone(U, i ? -.2 : .6)); if (!side) p.set(X - i, torsoY + y, tone(U, i ? -.9 : -1.4)); } } } if (o === 'coat') { for (let y = 0; y < tH + 4; y++) { p.set(tx, torsoY + y, tone(C, .8)).set(tx + 1, torsoY + y, C).set(X, torsoY + y, tone(C, -1.4)).set(X - 1, torsoY + y, tone(C, -.7)); } if (!side) for (let y = 1; y < tH - 1; y++) p.rect(cx - 1, torsoY + y, 3, 1, tone(U, y % 3 ? 0 : -.8)); }
      if (o === 'armor') { p.rect(tx, torsoY, 2, 2, U).rect(X - 1, torsoY, 2, 2, tone(U, -1)); for (let y = 3; y < tH; y += 3) p.rect(tx, torsoY + y, tw, 1, tone(U, -.3)); } if (o === 'hood') p.rect(tx + 1, torsoY, tw - 2, 2, tone(C, 1.1)).rect(cx - 1, torsoY + 2, 1, 3, U).rect(cx + 2, torsoY + 2, 1, 3, U); if (o === 'kebaya' || o === 'melayu' || o === 'robe') { for (let y = 0; y < tH - 1; y++) p.set(cx + (o === 'robe' ? Math.round((y - 3) * .5) : 0), torsoY + y, U); p.rect(tx, torsoY + tH - 2, tw, 2, tone(U, -.3)); } if (o === 'tee') p.rect(tx + 1, torsoY + 4, tw - 2, 2, U); } }
  // arms
  const arm = (x, y, sw, d) => { for (let j = 0; j < 8; j++) for (let i = 0; i < 3; i++) p.set(x + i + sw * j * .28, y + j, tone(j > 5 ? S : L.out === 'tank' && !L.scarf ? S : ['coat', 'hood', 'robe', 'kebaya', 'melayu'].includes(L.out) ? C : j > 3 && !L.scarf ? S : C, d + (i === 0 ? .8 : i === 2 ? -1 : 0) + (j === 4 ? -.8 : 0))); };
  if (side) arm(cx - 1, torsoY + 1, st * 1.4 * m, .2); else { arm(cx - 7 - (bg >> 1) + thn, torsoY + 1 + (st > 0 ? 1 : 0), 0, .4); arm(cx + 5 + (bg >> 1) - thn, torsoY + 1 + (st < 0 ? 1 : 0), 0, -.7); }
  // head
  const hy = 4 + dn, ey = hy + 9, face = dir !== 3; for (let y = 0; y < 15; y++) for (let x = -6; x <= 6; x++) { const w = y < 3 ? 3.6 + y * .9 : y < 10 ? 6 : 6 - (y - 9) * .95; if (Math.abs(x) <= w) p.set(cx + x, hy + y, tone(S, x < -3 ? .7 : x > 4 ? -1.1 : x > 2 ? -.4 : y > 12 ? -.7 : 0)); }
  if (face) { // ears, eyes, nose, mouth
    if (dir === 0) { for (const s of [-1, 1]) { const x = cx + (s < 0 ? -3 : 3); p.rect(x - (s < 0 ? 1 : 0), ey - 1, 2, 1, tone(H, -.4)); p.rect(x - (s < 0 ? 1 : 0), ey, 2, 3, 'fff').rect(x - (s < 0 ? 0 : 0) - (s < 0 ? 0 : 0), ey, 1, 3, L.eye || '4a2c22').set(x, ey, '1c1016'); p.set(cx + s * 5, ey + 3, mix(S, 'f0504a', .42)).set(cx + s * 4, ey + 3, mix(S, 'f0504a', .3)); } p.set(cx, ey + 2, tone(S, -1)).rect(cx - 1, ey + 4, 3, 1, 'b0504a'); }
    else { const x = cx + m * 3; p.rect(x - (m < 0 ? 0 : 0), ey, 1, 3, '2a1820').set(x - m, ey, 'fff').set(x - m, ey + 1, 'fff').set(cx + m * 7, ey + 2, S).set(cx + m * 6, ey + 1, S).set(x - m, ey + 3, mix(S, 'f0504a', .4)).set(cx + m * 4, ey + 4, 'b0504a').set(cx + m * 5, ey + 4, 'b0504a').rect(x - 1, ey - 2, 3, 1, tone(H, -.4)); p.rect(cx - m * 2, ey, 2, 3, tone(S, -.9)); }
    if (L.beard) { const B = hx(L.beard); for (let y = 3; y < 8; y++) for (let x = -5; x <= 5; x++) { if (dir !== 0 && x * m < -1) continue; if (Math.abs(x) <= 6.4 - (y - 3) * .8 && !(y === 4 && Math.abs(x - (dir ? m * 3 : 0)) < 2) && !(y === 3 && Math.abs(x) < 4)) p.set(cx + x, ey + y - 1, tone(B, x < -2 ? .6 : x > 2 ? -1 : (x + y) % 3 ? 0 : -.6)); } }
    if (L.glasses) { if (dir === 0) for (const s of [-1, 1]) { const x = cx + (s < 0 ? -5 : 2); p.rect(x, ey - 1, 4, 1, '3a2a3a').rect(x, ey + 3, 4, 1, '3a2a3a').rect(x, ey, 1, 3, '3a2a3a').rect(x + 3, ey, 1, 3, '3a2a3a'); } else p.rect(cx + m * 3 - 1, ey - 1, 4, 1, '3a2a3a').rect(cx + m * 3 - 1, ey + 3, 4, 1, '3a2a3a').rect(cx + (m > 0 ? 5 : -4), ey, 1, 3, '3a2a3a').rect(cx - 2, ey, 3, 1, '3a2a3a'); }
  }
  // hair with a shine band and strand shadows
  const hair = (x, y, extra = 0) => { const X = x - cx, Y = y - hy, band = Math.abs(Y - 3.4 - Math.abs(X + 2) * .34) < .9 && X < 4 ? 1.5 : 0, strand = ((X * 3 + (Y >> 1) + 60) % 5 === 0) ? -.9 : 0; p.set(x, y, tone(H, extra + band + strand + (X < -4 ? .4 : X > 3 ? -.9 : 0) + (Y < 0 ? .6 : 0))); };
  const dome = test => { for (let y = -2; y < 16; y++) for (let x = -8; x <= 8; x++) { const e = (x / 7.3) ** 2 + ((y - 6.4) / 8) ** 2; if (e <= 1 && test(x, y)) hair(cx + x, hy + y); } };
  if (L.scarf) { const F = hx(L.scarf), sc = (x, y) => p.set(cx + x, hy + y, tone(F, (x < -4 ? .9 : x < 1 ? .2 : x > 4 ? -1.4 : -.5) + ((x * 2 + y + 40) % 7 === 0 ? -.7 : 0) + (y < 1 ? .8 : 0))); for (let y = -2; y < 19; y++) for (let x = -8; x <= 8; x++) { const e = (x / 7.4) ** 2 + ((y - 6.8) / 8.6) ** 2, inF = dir === 0 ? (x / 4.8) ** 2 + ((y - 8.6) / 5) ** 2 <= 1 : dir === 3 ? false : ((x - m * 3.4) / 3.8) ** 2 + ((y - 8.6) / 5) ** 2 <= 1; if ((e <= 1 || y > 11 && Math.abs(x) < 6.6 - (y - 14) * .4) && !inF) sc(x, y); } }
  else if (L.hs === 'balding') { for (let y = 3; y < 11; y++) for (let x = -7; x <= 7; x++) { const f = x * m; if (dir === 0 ? Math.abs(x) > 5.4 : dir === 3 ? y > 4 : f < -1 && y > 3) { if ((x / 7.3) ** 2 + ((y - 6.4) / 8) ** 2 <= 1) hair(cx + x, hy + y); } } p.set(cx - 2, hy + 1, tone(S, 1.8)).set(cx - 1, hy + 1, tone(S, 1.8)); }
  else if (L.hs === 'mohawk') { for (let y = -5; y < 5; y++) for (let x = -2; x <= 2; x++) if (side ? 0 : Math.abs(x) <= 2.2 - Math.max(0, y - 1) * .3) hair(cx + x, hy + y, x < 0 ? .5 : 0); if (side) for (let x = -7; x <= 4; x++) for (let k = 0; k < 5 - (x + 20) % 2; k++) hair(cx + x * m, hy + 2 - k + (x < -4 ? 3 : 0), .2); if (dir === 3) for (let y = 4; y < 11; y++) p.rect(cx - 1, hy + y, 3, 1, H); }
  else if (L.hs === 'afro') { for (let y = -5; y < 10; y++) for (let x = -10; x <= 10; x++) if ((x / 9.6) ** 2 + ((y - 3) / 8) ** 2 <= 1 && (dir === 3 || y < 4.4 || (dir === 0 ? Math.abs(x) > 6 : x * m < 0))) hair(cx + x, hy + y, hash2(x + 20, y + 20, 3) > .72 ? 1 : hash2(x + 9, y + 9, 5) > .75 ? -.8 : 0); }
  else if (L.hs !== 'bald') {
    const hs = L.hs || 'short', len = { bob: 9, messy: 2, twin: 3, long: 20, short: 0, pony: 0, bun: 0, spiky: 0, curly: 3 }[hs] || 0;
    if (dir === 3) dome((x, y) => y < 12 + (len ? 3 : 0)); else if (dir === 0) dome((x, y) => y < 4.6 + (Math.sin(x * 1.25 + 1) * 1.5) + (x > 1 ? -.9 : 0) || Math.abs(x) > 5.2 && y < 9 + (len ? 5 : 0)); else dome((x, y) => { const f = x * m; return y < 5 + Math.sin(x) * .9 && f < 6.4 || f < -.5 && y < 11 + (len ? 4 : 0) || f < 1.4 && y < 7.5; });
    if (hs === 'bob') for (let y = 8; y < 15; y++) for (let x = -8; x <= 8; x++) { const f = x * m; if (dir === 3 ? Math.abs(x) < 7.4 : dir === 0 ? Math.abs(x) > 5 && Math.abs(x) < 7.6 : f < -.6 && f > -7.6) hair(cx + x, hy + y, y > 12 ? -.9 : 0); }
    if (hs === 'twin') for (const s2 of side ? [-m] : [-1, 1]) { const bx = cx + s2 * 8; for (let y = 4; y < 19; y++) for (let x = -2; x <= 1; x++) if (y < 15 || x > -2) hair(bx + x, hy + y, y % 4 === 0 ? -1.2 : 0); p.rect(bx - 2, hy + 4, 4, 2, L.trim || 'e8584a'); }
    if (hs === 'messy') for (let i = 0; i < 7; i++) { const x = -7 + i * 2.2, k = 1 + (i * 7) % 3; for (let j = 0; j < k; j++) hair(Math.round(cx + x + j * .4), hy - 1 - j + (Math.abs(i - 3) > 2 ? 2 : 0), .4); }
    if (hs === 'long') for (let y = 10; y < 23; y++) for (let x = -7; x <= 7; x++) { const f = x * m; if (dir === 3 ? Math.abs(x) < 6.6 : dir === 0 ? Math.abs(x) > 4.8 && y < 20 : f < -1.4 && f > -7) hair(cx + x, hy + y, y > 18 ? -.8 : 0); }
    if (hs === 'bun') { for (let y = -5; y < 1; y++) for (let x = -3; x <= 3; x++) if ((x / 3.4) ** 2 + ((y + 2) / 3) ** 2 <= 1) hair(cx + x - (side ? m * 3 : 0), hy + y, .4); p.rect(cx - 2 - (side ? m * 3 : 0), hy, 5, 1, 'e8584a'); }
    if (hs === 'pony') { const bx = dir === 0 ? 7 : dir === 3 ? 0 : -m * 7; for (let y = 2; y < 17; y++) for (let x = -2; x <= 2; x++) if (Math.abs(x) <= 2.4 - Math.max(0, y - 11) * .3) hair(cx + bx + x + (side ? -m * Math.sin(y * .2) * 1.6 : 0), hy + y, y > 12 ? -.8 : 0); p.rect(cx + bx - 1, hy + 3, 3, 2, 'e8584a'); }
    if (hs === 'spiky') for (let i = 0; i < 6; i++) { const x = -6 + i * 2.4; for (let k = 0; k < 5; k++) for (let w = 0; w < 3 - k * .5; w++) hair(Math.round(cx + x + w + k * .3), hy + 1 - k, .5); }
    if (hs === 'curly') for (let i = 0; i < 26; i++) { const a = -3.5 + (i % 13) * .32, rr = i < 13 ? 6.6 : 3.4, x = cx + Math.cos(a) * rr, y = hy + 4.4 + Math.sin(a) * rr; if (dir !== 3 && y > hy + 3.4 && Math.abs(x - cx - (dir ? -m * 2 : 0)) < 5) continue; p.ell(x, y, 2.3, 2.3, H).set(x - 1, y - 1, tone(H, 2)); }
  }
  if (L.flower) { const x = cx + (dir === 1 ? 2 : 5); [[0, -1], [0, 1], [1, 0], [-1, 0]].forEach(([a, b]) => p.set(x + a, hy + 4 + b, L.flower)); p.set(x, hy + 4, 'fc3'); }
  if (L.mhat || L.hat && ITEMS[L.hat]) { const q = new Px(16, 16), A = L.mhat || ITEMS[L.hat].art; ICON[A[0]](q, A[1], A[2], A); let mx = 0; for (let y = 0; y < 16; y++) for (let x = 0; x < 16; x++) if (q.get(x, y) !== -1) mx = Math.max(mx, y); const oy = hy + 4 - mx + (A[0] === 'hat_hood' ? 7 : 0); for (let y = 0; y < 16; y++) for (let x = 0; x < 20; x++) { const v = q.get(dir === 1 ? 15 - (x * .8 | 0) : x * .8 | 0, y); if (v !== -1) p.set(cx - 9 + x, oy + y, v); } }
  return p.out(-2.4);
}
const PW = 24, PH = 40;
const personSprite = (key, L, dir, fr) => spr('per' + key + dir + fr, () => personPx(L, dir, fr).canvas());
