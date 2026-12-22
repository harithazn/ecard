// ---------- floors, wallpaper and the dark around a room ----------
const dim_ = (c, k) => ((c >>> 24) << 24 | ((c >> 16 & 255) * k | 0) << 16 | ((c >> 8 & 255) * k | 0) << 8 | ((c & 255) * k | 0)) >>> 0;
function roomFloor([st, a, b], px, py, q, C) {
  if (st === 'plank') return tx('plank', a)[q]; if (st === 'slab') return tx('slab', a)[q]; if (st === 'sandy') return tx('sand', a)[q];
  if (st === 'check') { const u = px & 15, v = py & 15, k = (px >> 4) + (py >> 4) & 1 ? b : a; return C(k, u === 0 || v === 0 ? -1 : u === 1 || v === 1 ? .7 : (u + v) % 16 < 2 && hash2(px >> 4, py >> 4, 5) > .6 ? .7 : hash2(px, py, 8) > .9 ? -.25 : 0); }
  if (st === 'mat') { const r = (py >> 5) & 1, u = (px + r * 16) & 31, v = py & 31; return C(a, u < 2 || v < 2 ? -2 : u === 2 || v === 2 ? .6 : (r ? py : px) % 3 === 0 ? -.6 : (px + py) % 7 === 0 ? .3 : 0); }
  if (st === 'herring') { const u = px & 15, v = py & 15, k = ((px >> 4) + (py >> 4)) & 1, m = k ? (u + v) & 7 : (u - v + 32) & 7; return C(a, m === 0 ? -1.9 : m === 1 ? .8 : (hash2(px >> 2, py >> 2, 5) - .5) * .9); }
  if (st === 'hex') { const r = Math.floor(py / 9), u = (px + (r & 1) * 6) % 12, v = py % 9, e = v < 3 ? Math.abs(u - 6) > v * 2 + .5 : 0; return C((Math.floor((px + (r & 1) * 6) / 12) + r) % 3 === 0 ? b : a, u === 0 || e && Math.abs(Math.abs(u - 6) - v * 2) < 2 ? -1.3 : u === 1 ? .5 : 0); }
  if (st === 'bricks') { const r = py >> 3, u = (px + (r & 1) * 8) & 15, v = py & 7; return C(a, u === 0 || v === 0 ? -2.2 : (hash2((px + (r & 1) * 8) >> 4, r, 5) - .5) * 1.6 + (v === 1 ? .7 : v === 7 ? -.5 : 0)); }
  if (st === 'parquet') { const k = ((px >> 4) + (py >> 4)) & 1, m = (k ? px : py) & 3, e = (k ? py : px) & 15; return C(a, m === 0 ? -1.7 : e === 0 ? -1.4 : (k ? .5 : -.2) + (hash2(px >> 2, py >> 2, 6) - .5) * .7 + (m === 1 ? .4 : 0)); }
  if (st === 'terrazzo') { const n = hash2(px >> 1, py >> 1, 7), n2 = hash2(px, py, 8); return n > .93 ? C(b, n2 > .5 ? .8 : -.4) : n > .88 ? C(a, -1.6) : C(a, n2 > .85 ? .4 : 0); }
  if (st === 'stars') { const u = (px & 15) - 7.5, v = (py & 15) - 7.5, p = Math.abs(u), q_ = Math.abs(v), s = Math.min(p, q_) * 1.9 + Math.max(p, q_); return C(s < 7 ? b : a, (px & 15) === 0 || (py & 15) === 0 ? -1 : Math.abs(s - 7) < .8 ? -1.3 : u + v < -4 ? .5 : 0); }
  if (st === 'bands') { const m = px % 32; return C(m < 4 || m > 27 ? b : a, m === 4 || m === 27 ? -1.4 : m === 15 && py % 6 < 3 ? 1.4 : (px + py) & 1 ? -.25 : .1); }
  const u = (px % 24) - 12, v = (py % 24) - 12, d = Math.abs(u) + Math.abs(v); return C(a, d < 2 ? 2 : d === 7 ? 1.2 : d === 8 ? -1 : (px + py) & 1 ? -.3 : .1); // carpet
}
function roomWall([st, a, b], px, yy, q, C) { // yy runs from 0 at the ceiling to 47 at the floor
  const wood = st === 'canvas' ? b : 'a0683a'; if (yy < 4) return C('6b4428', yy === 3 ? -1.8 : yy === 1 ? .9 : 0); if (yy > 42) return C(wood, yy === 43 ? 1.3 : yy === 47 ? -2.2 : px % 24 === 0 ? -1 : 0); const sh = yy < 8 ? -.9 + (yy - 4) * .2 : 0;
  switch (st) {
    case 'stripe': return C((px >> 3) & 1 ? a : b, sh + (px % 8 === 0 ? -.4 : 0));
    case 'plank': { const v = yy % 9; return C(a, sh + (v === 0 ? -2 : v === 1 ? .8 : hash2(px >> 3, yy, 4) > .82 ? -.6 : 0) + ((px + (yy / 9 | 0) * 37) % 64 === 0 ? -1.6 : 0)); }
    case 'log': { const v = yy % 13; return C(a, sh + (v === 0 ? -3 : v < 4 ? .9 : v > 9 ? -1.1 : 0) + (hash2(px >> 3, yy, 4) > .84 ? -.6 : 0)); }
    case 'brick': case 'stone': { const H = st === 'brick' ? 6 : 10, L = st === 'brick' ? 12 : 18, r = yy / H | 0, u = (px + (r & 1) * (L >> 1)) % L, v = yy % H; return v === 0 || u === 0 ? C(b, 0) : C(a, sh + (hash2((px + (r & 1) * (L >> 1)) / L | 0, r, 3) - .5) * 1.5 + (v === 1 ? .7 : v === H - 1 ? -.6 : 0)); }
    case 'bamboo': { const u = px % 6, n = (yy + (px / 6 | 0) * 11) % 21; return C(a, sh + (u === 0 ? -2.4 : u === 2 ? 1 : u === 5 ? -1 : 0) + (n === 0 ? -1.6 : n === 1 ? .8 : 0)); }
    case 'tile': if (yy > 22) { const u = px & 7, v = (yy - 23) & 7; return C(yy < 26 ? b : a, u === 0 || v === 0 ? -1.2 : u === 1 && v === 1 ? .8 : 0); } return C(mix(a, 'fff8e8', .5), sh);
    case 'canvas': { const w = Math.round(Math.sin(px / 7) * 1.4); return C((px >> 4) & 1 ? a : b, sh + (px % 16 < 2 ? -1 : px % 16 > 12 ? .5 : 0) + (yy + w > 38 ? -.8 : 0)); }
    case 'screen': { const u = px & 15, v = yy % 13; return u < 2 || v === 4 ? C(b, u === 0 ? 1 : 0) : C(a, sh + (hash2(px, yy, 3) > .93 ? -.3 : 0)); }
    case 'metal': { const u = px % 5; return yy > 26 && yy < 30 ? C(b, yy === 27 ? .8 : 0) : C(a, sh + (u === 0 ? -1.2 : u === 2 ? .8 : 0) + (px % 40 === 1 && yy % 12 === 6 ? -2 : 0)); }
    case 'batik': { const u = (px % 14) - 7, v = ((yy + 2) % 14) - 7, d = Math.abs(u) + Math.abs(v); return C(d < 2 || d === 5 || d === 9 ? b : a, sh + (d === 3 ? .8 : 0)); }
    case 'leaf': { const r = yy / 12 | 0, u = ((px + (r & 1) * 8) % 16) - 8, v = (yy % 12) - 6, k = Math.abs(u * .8 + v * .5), l = Math.abs(v * .8 - u * .5); return k + l * .6 < 4 ? C(b, k < .7 ? 1.6 : v < 0 ? .4 : -.5) : C(a, sh); }
    case 'bloom': { const r = yy / 16 | 0, u = ((px + (r & 1) * 10) % 20) - 10, v = (yy % 16) - 8, R_ = Math.hypot(u, v), k = 4 + Math.cos(Math.atan2(v, u) * 5) * 1.6; return R_ < 1.4 ? C('f8d040', 0) : R_ < k ? C(b, R_ > k - 1.2 ? -.8 : .5) : u > 5 && v > 3 && u + v < 13 ? C('6aa84a', 0) : C(a, sh); }
    case 'wave': { const r = yy % 11, w = 5 + Math.sin(px / 5 + (yy / 11 | 0) * 2) * 3; return Math.abs(r - w) < 1.2 ? C(b, .4) : r > w ? C(b, 1.8) : C(a, sh); }
    case 'fish': { const r = yy / 12 | 0, u = (px + (r & 1) * 10) % 20, v = (yy % 12) - 6, in_ = ((u - 7) / 5.4) ** 2 + (v / 3.2) ** 2 < 1, tail = u > 11 && u < 16 && Math.abs(v) < (u - 10) * .8; return u === 5 && v === -1 ? C('2a1420', 0) : in_ || tail ? C(b, v < 0 ? .5 : -.4) : C(a, sh); }
    case 'star': { const X = px >> 3, Y = yy >> 3, n = hash2(X, Y, 14), u = (px & 7) - 3, v = (yy & 7) - 3; return n > .72 && Math.abs(u) + Math.abs(v) < (n > .9 ? 3 : 1.5) && (u === 0 || v === 0 || n < .8) ? C('ffe89a', u || v ? -.4 : 1) : C(a, sh - .8 + yy * .02); }
    case 'diamond': { const u = (px & 15) - 7.5, v = (yy % 16) - 7.5, d = Math.abs(u) + Math.abs(v); return C(d < 2.2 ? b : d < 7 ? a : mix(a, b, .28), sh + (Math.abs(d - 7) < .8 ? -.7 : 0)); }
    case 'scale': { const r = yy >> 3, u = ((px + (r & 1) * 6) % 12) - 5.5, v = yy & 7, R_ = Math.hypot(u, v); return C(R_ < 3 ? mix(a, b, .5) : a, sh + (R_ > 6 ? 0 : 0) + (Math.abs(R_ - 6) < .7 ? -1.6 : Math.abs(R_ - 5) < .6 ? .7 : 0)); }
    case 'plaid': { const u = px % 20, v = yy % 20, m = (u < 6 ? 1 : 0) + (v < 6 ? 1 : 0); return C(m === 2 ? b : m ? mix(a, b, .45) : a, sh + (u === 12 || v === 12 ? .9 : 0)); }
    case 'dots': { const r = yy / 8 | 0, u = ((px + (r & 1) * 6) % 12) - 6, v = (yy % 8) - 4; return u * u + v * v < 5 ? C(b, u + v < 0 ? .6 : -.2) : C(a, sh); }
    case 'fruit': { const r = yy / 14 | 0, u = ((px + (r & 1) * 9) % 18) - 9, v = (yy % 14) - 7, R_ = Math.hypot(u + 1, v + 4); return R_ > 5.5 && R_ < 8.6 && v > -2 && Math.abs(u) < 6 ? C('f4c83a', v > 2 ? -.5 : .5) : u === 5 && v > -4 && v < 0 ? C('7a5a24', 0) : (u === -7 || u === -8) && v === -5 ? C(b, 0) : C(a, sh); }
    case 'weave': { const k = ((px >> 3) + (yy >> 3)) & 1, m = (k ? px : yy) & 3; return C(a, sh + (m === 0 ? -1.3 : m === 1 ? .7 : 0) + (k ? .2 : -.3)); }
    case 'dado': return yy > 27 ? C(b, yy === 28 ? 1.6 : yy === 29 ? -1.4 : (px % 16 < 2 || yy === 31 || yy === 41) ? -.9 : (px % 16 === 2 || yy === 32) ? .7 : 0) : C(a, sh + ((px % 12 === 6 && yy % 10 === 5) ? -.9 : 0));
    default: { const u = (px % 12) - 6, v = (yy % 12) - 6, d = Math.abs(u) + Math.abs(v); return yy > 31 ? C(b, yy === 32 ? 1.5 : yy === 33 ? -1.2 : px % 8 === 0 ? -.8 : 0) : C(d < 2 ? b : a, sh + (d === 2 ? -.35 : px % 24 === 0 ? -.3 : 0)); }
  }
}
// a thick timber frame round the room, then the light falls away into black
function roomEdge(m, px, py, C) {
  const x = px >> 4, y = py >> 4; let d = 99, side = 0; for (let b = -1; b <= 1; b++) for (let a = -1; a <= 1; a++) if (m.at(x + a, y + b) !== G.VOID) { const X = (x + a) * 16, Y = (y + b) * 16, dx = px < X ? X - px : px > X + 15 ? px - X - 15 : 0, dy = py < Y ? Y - py : py > Y + 15 ? py - Y - 15 : 0, e = Math.max(dx, dy); if (e < d) { d = e; side = dy >= dx && py > Y ? 1 : 0; } }
  if (d === 1) return C('2a1418', 0); if (d < 8) return C('7a4a2c', (d === 2 ? 1.5 : d === 7 ? -2 : 0) + (hash2((px + py * 3) >> 3, d, 6) > .75 ? -.5 : 0) + (side ? -.4 : 0)); if (d === 8) return C('2a1418', 0);
  const k = clamp(1 - (d - 8) / 8, 0, 1) * .5; return abgr(mix('1a1020', '4a2a2c', k * (hash2(px, py, 3) * .5 + .5)));
}
