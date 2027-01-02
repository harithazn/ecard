// ---------- pixel canvas with automatic shading and outlines ----------
const _hx = {};
function hx(s) { if (typeof s === 'number') return s; if (_hx[s] !== undefined) return _hx[s]; const t = s.length === 3 ? s[0] + s[0] + s[1] + s[1] + s[2] + s[2] : s; return _hx[s] = parseInt(t, 16); }
function mix(a, b, t) { a = hx(a); b = hx(b); const f = k => Math.round(((a >> k) & 255) * (1 - t) + ((b >> k) & 255) * t) << k; return f(16) | f(8) | f(0); }
// Hue-shifted colour ramps: shadows cool down and saturate, highlights warm up. This is what makes pixel art look painted.
const _tn = new Map();
function hsv(c) { const r = (c >> 16) / 255, g = (c >> 8 & 255) / 255, b = (c & 255) / 255, M = Math.max(r, g, b), m = Math.min(r, g, b), d = M - m; let h = 0; if (d) h = M === r ? ((g - b) / d + 6) % 6 : M === g ? (b - r) / d + 2 : (r - g) / d + 4; return [h * 60, M ? d / M : 0, M]; }
function rgb(h, s, v) { h = ((h % 360) + 360) % 360 / 60; const f = n => { const k = (n + h) % 6; return Math.round(255 * (v - v * s * Math.max(0, Math.min(k, 4 - k, 1)))); }; return f(5) << 16 | f(3) << 8 | f(1); }
function tone(c, n) {
  c = hx(c); if (!n) return c; const key = c * 256 + Math.round(n * 16) + 128; let o = _tn.get(key); if (o !== undefined) return o;
  let [h, s, v] = hsv(c); const grey = s < .1;
  if (n < 0) { const k = -n; if (grey) { h = 262; s = Math.min(.42, s + .075 * k); } else { const goal = h < 75 ? -28 : h < 200 ? 205 : h < 300 ? 262 : 300; const d = goal - h; h += Math.sign(d) * Math.min(Math.abs(d), (h >= 75 && h < 200 ? 13 : 8.5) * k); s = Math.min(.96, s + (1 - s) * .13 * k); } v *= Math.pow(.79, k); }
  else { const k = n, leaf = h > 68 && h < 185 && s > .35, skin = h > 8 && h < 40 && s < .62; if (grey) { h = 48; s = Math.min(.14, s + .02 * k); } else { const goal = leaf ? 72 : h < 200 ? 50 : h < 300 ? 190 : 390; const d = goal - h; h += Math.sign(d) * Math.min(Math.abs(d), (leaf ? 13 : 9) * k); s = leaf ? Math.min(.93, s + .05 * k) : s * Math.pow(skin ? .86 : .92, k); } v += (1 - v) * Math.min(.9, .34 * k); }
  o = rgb(h, s, v); _tn.set(key, o); return o;
}
const css = c => '#' + hx(c).toString(16).padStart(6, '0');
class Px {
  constructor(w, h) { this.w = w; this.h = h; this.d = new Int32Array(w * h).fill(-1); }
  set(x, y, c) { x = Math.round(x); y = Math.round(y); if (x >= 0 && y >= 0 && x < this.w && y < this.h) this.d[y * this.w + x] = c === -1 ? -1 : hx(c); return this; }
  get(x, y) { return x >= 0 && y >= 0 && x < this.w && y < this.h ? this.d[y * this.w + x] : -1; }
  rect(x, y, w, h, c) { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) this.set(x + i, y + j, c); return this; }
  box(x, y, w, h, c) { this.rect(x, y, w, h, c); this.rect(x, y, w, 1, tone(c, 1)); this.rect(x, y + h - 1, w, 1, tone(c, -1)); this.rect(x + w - 1, y, 1, h, tone(c, -1)); return this; }
  ell(cx, cy, rx, ry, c, flat) {
    for (let y = Math.floor(cy - ry); y <= cy + ry; y++) for (let x = Math.floor(cx - rx); x <= cx + rx; x++) {
      const nx = (x - cx) / (rx + .3), ny = (y - cy) / (ry + .3), r = nx * nx + ny * ny; if (r > 1) continue;
      if (flat) { this.set(x, y, c); continue; }
      const l = -(nx * .55 + ny * .8), bounce = r > .74 && nx + ny > .75; const t = l > .7 ? 2 : l > .42 ? 1.2 : l > .1 ? .4 : l > -.22 ? -.3 : l > -.52 ? -1.1 : bounce ? -1.3 : -2; this.set(x, y, tone(c, t));
    } return this;
  }
  line(x0, y0, x1, y1, c, th = 1) { const n = Math.max(1, Math.ceil(Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0)))); for (let i = 0; i <= n; i++) { const x = lerp(x0, x1, i / n), y = lerp(y0, y1, i / n); if (th <= 1) this.set(x, y, c); else for (let a = 0; a < th; a++) for (let b = 0; b < th; b++) this.set(x + a - (th >> 1), y + b - (th >> 1), c); } return this; }
  poly(pts, c, shadeFn) { let y0 = 1e9, y1 = -1e9; for (const [, y] of pts) { y0 = Math.min(y0, y); y1 = Math.max(y1, y); } for (let y = Math.floor(y0); y <= y1; y++) { const xs = []; for (let i = 0; i < pts.length; i++) { const [ax, ay] = pts[i], [bx, by] = pts[(i + 1) % pts.length]; const yy = y + .5; if ((ay <= yy) !== (by <= yy)) xs.push(ax + (yy - ay) / (by - ay) * (bx - ax)); } xs.sort((a, b) => a - b); for (let i = 0; i + 1 < xs.length; i += 2) for (let x = Math.ceil(xs[i] - .5); x < xs[i + 1] - .5 + .01; x++) this.set(x, y, shadeFn ? shadeFn(x, y) : c); } return this; }
  out(amt = -3) { const s = this.d.slice(), g = (x, y) => x >= 0 && y >= 0 && x < this.w && y < this.h ? s[y * this.w + x] : -1; for (let y = 0; y < this.h; y++) for (let x = 0; x < this.w; x++) if (s[y * this.w + x] === -1) { const n = [g(x, y + 1), g(x + 1, y), g(x - 1, y), g(x, y - 1)].filter(v => v !== -1); if (n.length) this.d[y * this.w + x] = tone(n[0], amt); } return this; }
  blit(o, dx, dy, flip) { for (let y = 0; y < o.h; y++) for (let x = 0; x < o.w; x++) { const c = o.d[y * o.w + (flip ? o.w - 1 - x : x)]; if (c !== -1) this.set(dx + x, dy + y, c); } return this; }
  map(fn) { for (let i = 0; i < this.d.length; i++) if (this.d[i] !== -1) this.d[i] = fn(this.d[i], i % this.w, i / this.w | 0); return this; }
  canvas() { const c = document.createElement('canvas'); c.width = this.w; c.height = this.h; const g = c.getContext('2d'), im = g.createImageData(this.w, this.h); for (let i = 0; i < this.d.length; i++) { const v = this.d[i]; if (v === -1) continue; im.data[i * 4] = v >> 16; im.data[i * 4 + 1] = v >> 8 & 255; im.data[i * 4 + 2] = v & 255; im.data[i * 4 + 3] = 255; } g.putImageData(im, 0, 0); return c; }
}
const LEAF = '4a4', WOOD = 'a63';
const stemTop = (p, x, y) => p.line(x, y, x, y - 2, '583').line(x + 1, y - 2, x + 2, y - 3, LEAF);
const leafAt = (p, x, y, dx, dy, len, c, w = 2) => { for (let i = 0; i <= len; i++) { const t = i / len, ww = Math.sin(t * Math.PI) * w, px = x + dx * i, py = y + dy * i; for (let k = -ww; k <= ww; k++) p.set(px - dy * k, py + dx * k, tone(c, k < -.3 ? 1 : k > .4 ? -1 : 0)); } for (let i = 0; i <= len; i++) p.set(x + dx * i, y + dy * i, tone(c, -1)); return p; };
const seeds = (p, pts, c) => { pts.forEach(([x, y]) => p.set(x, y, c)); return p; };
const flowerRing = (p, cx, cy, n, r, pr, c, off = 0) => { for (let i = 0; i < n; i++) { const a = off + i / n * TAU; p.ell(cx + Math.cos(a) * r, cy + Math.sin(a) * r, pr, pr, c); } return p; };
const stemLeaf = p => p.line(8, 9, 8, 14, '583').line(8, 13, 5, 11, LEAF).line(8, 13, 11, 11, '3a3');
const gemPoly = (p, pts, c, c2) => { const cx = 7.5, cy = 7.5; p.poly(pts, c, (x, y) => { const a = Math.atan2(y - cy, x - cx), s = Math.floor((a + Math.PI) / TAU * 8); return tone(c, [1, 2, 1, 0, -1, -2, -1, 0][s]); }); p.rect(6, 5, 3, 2, tone(c2, 1)).set(6, 5, 'fff'); return p; };
const vesselGlass = 'cde';
// ---------- item icons: every shape gets (p, colour1, colour2, art, id) ----------
const ICON = {
  leaf(p, a, b) { leafAt(p, 7, 13, -.45, -.9, 10, a, 2.4); leafAt(p, 8, 13, .5, -.85, 10, a, 2.4); leafAt(p, 7.5, 14, 0, -1, 12, a, 2); p.line(7, 14, 7, 8, b).line(8, 14, 8, 10, b); },
  long(p, a, b) { for (let i = 0; i <= 11; i++) { const t = i / 11, w = 1 + Math.sin(t * Math.PI) * 1.5, x = 3 + i * .85, y = 12 - i * .75 - Math.sin(t * 3) * 1.5; for (let k = -w; k <= w; k++) p.set(x + k * .6, y + k, tone(a, k < -.6 ? 1 : k > .8 ? -1 : 0)); } p.line(12, 3, 13, 2, b).set(11, 3, b).set(13, 4, b); },
  chili(p, a, b) { for (let i = 0; i <= 10; i++) { const w = 2 * (1 - i / 11), x = 11 - i * .8, y = 4 + i * .95 - Math.sin(i / 10 * 3) * .5; for (let k = -w; k <= w; k++) p.set(x + k, y, tone(a, k < -.5 ? 1 : k > .6 ? -1 : 0)); } p.rect(10, 3, 3, 1, b).line(12, 2, 13, 1, b); },
  pepper(p, a, b) { p.ell(5.5, 8.5, 3, 4.5, a).ell(9.5, 8.5, 3.2, 4.5, a).ell(7.5, 9, 2, 4.5, a); p.rect(6, 3, 4, 2, b).line(8, 3, 9, 1, b); },
  gourd(p, a, b) { p.ell(8, 5, 2.5, 3, a).ell(7.5, 10, 4.2, 4, a); for (let y = 4; y < 14; y += 2) p.set(6, y, b).set(9, y + 1, b); stemTop(p, 8, 3); },
  pumpkin(p, a, b) { p.ell(4, 9, 2.8, 4, a).ell(11, 9, 2.8, 4, a).ell(7.5, 9, 3, 4.6, a); p.line(5, 6, 5, 12, tone(a, -1)).line(10, 6, 10, 12, tone(a, -1)); p.rect(7, 2, 2, 3, b).line(9, 3, 11, 2, b); },
  tuber(p, a, b) { p.ell(6, 9, 4, 3.6, a).ell(10, 6.5, 3.4, 3, a); seeds(p, [[4, 8], [7, 11], [9, 7], [11, 5], [6, 7]], tone(a, -2)); p.line(12, 4, 13, 2, b); },
  corn(p, a) { for (let y = 2; y < 13; y++) for (let x = 5; x < 11; x++) if (Math.abs(x - 7.5) < 2.8 - (y < 4 ? 4 - y : 0)) p.set(x, y, tone(a, (x + y) % 2 ? 0 : x < 8 ? 1 : -1)); leafAt(p, 5, 14, -.2, -1, 8, LEAF, 1.8); leafAt(p, 10, 14, .2, -1, 8, '3a3', 1.8); },
  round(p, a, b) { p.ell(7.5, 8.5, 5, 4.8, a); p.set(5, 6, 'fff'); p.line(8, 4, 8, 2, '753'); leafAt(p, 9, 3, .9, -.2, 3, b, 1); },
  berry(p, a, b) { p.ell(5, 10, 2.6, 2.6, a).ell(10.5, 10.5, 2.6, 2.6, a).ell(8, 6.5, 2.6, 2.6, a); seeds(p, [[4, 9], [10, 9], [7, 5]], 'fff'); p.line(8, 3, 8, 2, '583'); leafAt(p, 9, 2, .9, .1, 4, b, 1.2); },
  root(p, a, b) { for (let i = 0; i <= 9; i++) { const w = 3 * (1 - i / 10); for (let k = -w; k <= w; k++) p.set(7.5 + k, 5 + i, tone(a, k < -1 ? 1 : k > 1 ? -1 : 0)); } p.set(5, 7, tone(a, -2)).set(8, 9, tone(a, -2)); leafAt(p, 7, 5, -.6, -.8, 4, b, 1); leafAt(p, 8, 5, .6, -.8, 4, b, 1); p.line(7, 4, 7, 1, b); },
  cabbage(p, a, b) { p.ell(7.5, 8.5, 5.5, 5, a).ell(7.5, 7.5, 3.6, 3.4, b).ell(7.5, 7, 1.8, 1.8, tone(b, 1)); p.line(7, 4, 7, 12, tone(a, 1)); },
  bulb(p, a, b) { p.ell(7.5, 10, 4, 3.6, a); p.poly([[5, 8], [7.5, 3], [10, 8]], a); p.line(6, 8, 6, 12, b).line(9, 8, 9, 12, b).line(7, 3, 7, 1, '6a4').line(8, 3, 9, 1, '6a4'); },
  bean(p, a, b) { [[3, 11], [6, 13]].forEach(([x, y], n) => { for (let i = 0; i <= 8; i++) { const bx = x + i * .9, by = y - i * .95; p.ell(bx, by, 1.4, 1.4, n ? a : tone(a, -1)); } p.ell(x + 2, y - 2, 1, 1, b).ell(x + 5, y - 5, 1, 1, b); }); },
  curl(p, a, b) { p.line(8, 14, 8, 9, a, 2); for (let i = 0; i < 26; i++) { const an = i * .32 + 1.6, r = 4.4 - i * .15; p.set(7 + Math.cos(an) * r, 6 + Math.sin(an) * r, i % 3 ? a : b).set(7 + Math.cos(an) * (r - .8), 6 + Math.sin(an) * (r - .8), tone(a, -1)); } },
  stalk(p, a, b) { [[4, 2], [7, 1], [10, 3]].forEach(([x, y], i) => { p.rect(x, y, 2, 14 - y, a).rect(x, y, 1, 14 - y, tone(a, 1)); for (let k = y + 3 + i; k < 13; k += 4) p.rect(x, k, 2, 1, b); }); p.rect(3, 9, 10, 1, 'c85'); },
  grain(p, a, b) { for (const [dx, h] of [[-3.5, 0], [0, -1], [3.5, 0]]) { p.line(7.5, 14, 7.5 + dx, 4 + h, b); for (let i = 0; i < 4; i++) p.ell(7.5 + dx * (1 - i * .16) + (i % 2 ? 1 : -1), 3 + h + i * 1.8, .9, .9, a); } p.rect(6, 11, 4, 1, 'c55'); },
  pineapple(p, a, b) { p.ell(7.5, 10, 3.8, 4.2, a); for (let y = 6; y < 14; y++) for (let x = 4; x < 12; x++) if (p.get(x, y) !== -1 && (x + y) % 3 === 0) p.set(x, y, tone(a, -2)); leafAt(p, 7, 6, -.6, -.8, 5, b, 1.2); leafAt(p, 8, 6, .6, -.8, 5, b, 1.2); leafAt(p, 7.5, 6, 0, -1, 5, b, 1.2); },
  melon(p, a, b) { p.ell(7.5, 8.5, 6, 5.2, a); for (const x of [4, 7, 10]) for (let y = 4; y < 14; y++) if (p.get(x, y) !== -1) p.set(x + (y % 3 === 0 ? 1 : 0), y, b); p.set(4, 6, 'fff'); p.line(8, 3, 9, 1, '583'); },
  strawberry(p, a, b) { p.poly([[2.5, 5], [12.5, 5], [11, 10], [7.5, 14], [4, 10]], a, (x, y) => tone(a, x < 6 ? 1 : x > 9 ? -1 : 0)); seeds(p, [[5, 7], [8, 8], [10, 7], [6, 10], [9, 11]], 'fe9'); p.rect(4, 4, 7, 1, b).set(3, 5, b).set(7, 5, b).set(11, 5, b).line(7, 3, 8, 1, b); },
  dragon(p, a, b) { p.ell(7.5, 8.5, 4.6, 5, a); [[2, 6], [13, 7], [3, 11], [12, 12], [5, 3], [10, 2], [7, 1]].forEach(([x, y]) => p.line(x, y, lerp(x, 7.5, .35), lerp(y, 9, .35), b, 2)); },
  banana(p, a, b) { for (let n = 0; n < 3; n++) for (let i = 0; i <= 9; i++) { const an = 2.7 - i * .2, r = 7 - n * 1.8; p.ell(9 + Math.cos(an) * r, 4 + Math.sin(an) * r, 1, 1, tone(a, n ? -n * .5 : 0)); } p.rect(2, 3, 2, 3, b).set(11, 10, '642'); },
  papaya(p, a, b) { p.ell(7.5, 8.5, 4.4, 5.6, b).ell(7.5, 9, 3, 4.4, a, 1); p.ell(7.5, 9.5, 1.3, 2.5, tone(a, 1), 1); seeds(p, [[7, 8], [8, 9], [7, 10], [8, 11]], '222'); },
  flower_bud(p, a, b) { p.ell(7.5, 7, 3.5, 4.4, a); p.line(5, 9, 6, 3, b).line(10, 9, 9, 3, b).line(7, 10, 7, 3, tone(a, 1)); p.line(7, 11, 7, 14, '583'); leafAt(p, 7, 14, .8, -.4, 4, LEAF, 1); },
  grape(p, a, b) { [[5, 6], [8, 6], [11, 6], [6, 8.5], [9.5, 8.5], [8, 11]].forEach(([x, y]) => p.ell(x, y, 1.7, 1.7, a)); p.line(8, 4, 8, 2, '753'); leafAt(p, 8, 3, -.9, -.1, 5, b, 1.5); },
  spiky(p, a, b) { p.ell(7.5, 8, 4.6, 5, a); [[2, 5], [13, 6], [2, 10], [13, 11], [5, 1], [10, 2], [7, 14]].forEach(([x, y]) => p.line(x, y, lerp(x, 7.5, .3), lerp(y, 8, .3), b)); seeds(p, [[6, 6], [9, 8], [6, 10]], b); },
  scaly(p, a, b) { p.poly([[7.5, 1.5], [13, 8], [10, 14], [5, 14], [2, 8]], a, (x, y) => tone(a, (x + (y >> 1) * 1) % 3 === 0 ? -2 : (y % 2 ? 0 : 1))); p.set(7, 2, b).set(6, 6, b).set(9, 9, b).set(6, 11, b); },
  pod(p, a, b) { p.poly([[3, 12], [4, 7], [9, 2.5], [13, 3], [12, 8], [7, 13]], a, (x, y) => tone(a, (x + y) % 4 === 0 ? -1 : x + y < 14 ? 1 : 0)); p.line(5, 11, 11, 5, b).line(12, 3, 14, 1, '583'); },
  ginger(p, a, b) { p.ell(6, 10, 4, 2.6, a).ell(10, 7, 2.6, 2.4, a).ell(5, 6, 2, 2.6, a).ell(12, 11, 1.8, 1.8, a); seeds(p, [[4, 9], [7, 11], [10, 6], [5, 5]], b); p.line(8, 9, 9, 8, b); },
  spikyleaf(p, a, b) { [[-.75, -.65], [.75, -.65], [-.35, -.95], [.35, -.95], [0, -1]].forEach(([x, y]) => leafAt(p, 7.5, 13, x, y, 10, a, 1.4)); p.line(7, 13, 7, 6, b); },
  hibiscus(p, a, b) { stemLeaf(p); flowerRing(p, 7.5, 6.5, 5, 3, 2.3, a, -1.57); p.ell(7.5, 6.5, 1.4, 1.4, tone(a, -2), 1); p.line(8, 6, 11, 3, b).set(11, 2, 'fff').set(12, 3, b); },
  daisy(p, a, b) { stemLeaf(p); flowerRing(p, 7.5, 6, 6, 3.2, 1.6, a); p.ell(7.5, 6, 1.6, 1.6, b); },
  puff(p, a, b) { stemLeaf(p); p.ell(7.5, 6, 4.6, 4, a); for (let i = 0; i < 14; i++) p.set(4 + hash2(i, 1) * 8, 3 + hash2(i, 2) * 6, i % 2 ? b : tone(a, 1)); },
  orchid(p, a, b) { p.line(4, 14, 6, 6, '583').line(6, 6, 11, 2, '583'); [[5, 9], [8, 6], [11, 4]].forEach(([x, y]) => { p.ell(x - 1.5, y, 1.5, 1.2, a).ell(x + 1.5, y, 1.5, 1.2, a).ell(x, y - 1.5, 1.2, 1.4, a).set(x, y, b).set(x, y + 1, 'e4a'); }); leafAt(p, 4, 14, .9, -.2, 6, LEAF, 1.2); },
  heliconia(p, a, b) { p.line(7, 14, 7, 3, '583'); [[12, 4, 5], [11, 7, 8], [3, 6, 7], [3, 9, 10]].forEach(([x, y, by], i) => p.poly([[7, by - 2], [x, y - 1], [7, by + 1.5]], i % 2 ? a : tone(a, 1)).set(x, y - 1, b).set((x + 7) >> 1, y, b)); p.line(7, 3, 9, 1, b); },
  lotus(p, a, b) { p.ell(7.5, 12.5, 6, 1.6, LEAF); [[-1, -.35], [1, -.35], [-.65, -.75], [.65, -.75], [0, -1]].forEach(([x, y]) => leafAt(p, 7.5, 11.5, x, y, 7, a, 1.7)); p.rect(6, 9, 4, 2, b); },
  torch(p, a, b) { p.line(7, 14, 7, 10, '583', 2); p.poly([[3, 9], [7.5, 1], [12, 9], [9, 12], [6, 12]], a, (x, y) => tone(a, (x + y) % 3 === 0 ? -1 : 0)); p.line(4, 8, 7, 11, b).line(11, 8, 8, 11, b).set(7, 2, 'fdd'); },
  anthurium(p, a, b) { p.line(8, 14, 8, 9, '583'); p.poly([[2, 5], [5, 2], [8, 4], [11, 2], [14, 5], [8, 12]], a, (x, y) => tone(a, x < 6 ? 1 : x > 10 ? -1 : 0)); p.line(8, 7, 11, 3, b, 2); },
  sunflower(p, a, b) { p.line(8, 10, 8, 14, '583'); flowerRing(p, 7.5, 6, 10, 4, 1.4, a); p.ell(7.5, 6, 2.6, 2.6, b); leafAt(p, 8, 14, .8, -.4, 5, LEAF, 1); },
  spike(p, a, b) { p.line(7, 14, 7, 2, '583'); for (let y = 2; y < 10; y += 2) p.ell(5.5, y + 1, 1.3, 1, a).ell(9.5, y, 1.3, 1, a).set(6, y, b); leafAt(p, 7, 14, -.8, -.5, 5, LEAF, 1); },
  cotton(p, a, b) { p.ell(5, 7, 3, 2.8, a).ell(10, 7, 3, 2.8, a).ell(7.5, 5, 3, 2.8, a).ell(7.5, 9, 3, 2.6, a); p.line(5, 11, 7, 13, b).line(10, 11, 8, 13, b).line(7, 12, 7, 14, b); },
  rafflesia(p, a, b) { flowerRing(p, 7.5, 8, 5, 3.8, 2.8, a, -1.57); for (let i = 0; i < 14; i++) { const x = 2 + hash2(i, 5) * 12 | 0, y = 2 + hash2(i, 6) * 12 | 0; if (p.get(x, y) !== -1) p.set(x, y, b); } p.ell(7.5, 8, 2.4, 2, '611').ell(7.5, 8.5, 1.3, 1, '300', 1); },
  star(p, a, b) { const pts = []; for (let i = 0; i < 10; i++) { const an = -1.57 + i * TAU / 10, r = i % 2 ? 3 : 6.6; pts.push([7.6 + Math.cos(an) * r, 7.8 + Math.sin(an) * r]); } p.poly(pts, a, (x, y) => tone(a, x + y < 13 ? 1 : x + y > 18 ? -1 : 0)); p.ell(7.5, 8, 1.4, 1.4, b, 1); },
  coconut(p, a, b) { p.ell(7.5, 8.5, 5.4, 5, a); p.ell(8.5, 7, 3.2, 2.4, b, 1).ell(8.5, 7, 2, 1.3, tone(b, -1), 1); for (let i = 0; i < 7; i++) p.set(4 + i, 11 + (i % 3), tone(a, -2)); },
  mango(p, a, b) { p.ell(7.5, 9, 5, 4.2, a).ell(5, 7.5, 2.5, 2.4, b); p.set(9, 7, 'ffc').line(9, 5, 10, 2, '753'); leafAt(p, 10, 3, .9, .2, 4, LEAF, 1); },
  durian(p, a, b) { p.ell(7.5, 8.5, 5.4, 5, a); for (let y = 3; y < 14; y += 2) for (let x = 2 + (y >> 1) % 2 * 1; x < 14; x += 2) if (p.get(x, y) !== -1) p.set(x, y, b).set(x, y - 1, tone(a, 1)); [[1, 8], [14, 8], [4, 3], [11, 3], [7, 14]].forEach(([x, y]) => p.set(x, y, b)); p.line(8, 3, 8, 1, '753'); },
  hairy(p, a, b) { p.ell(7.5, 8.5, 4, 4, a); for (let i = 0; i < 16; i++) { const an = i / 16 * TAU; p.line(7.5 + Math.cos(an) * 4, 8.5 + Math.sin(an) * 4, 7.5 + Math.cos(an) * 5.6, 8.5 + Math.sin(an) * 5.4, i % 2 ? b : a); } p.line(8, 4, 9, 1, '583'); },
  mangosteen(p, a, b) { p.ell(7.5, 9, 5, 4.4, a); p.ell(8.5, 9.5, 2.4, 2, b, 1); p.line(8, 8, 8, 11, tone(b, -1)); p.rect(4, 4, 7, 2, '6a4').rect(7, 2, 1, 2, '583'); },
  citrus(p, a, b) { p.ell(6, 7, 4, 4, a); p.ell(10, 10, 3.8, 3.8, a).ell(10, 10, 2.8, 2.8, b, 1); p.line(10, 8, 10, 12, tone(b, 1)).line(8, 10, 12, 10, tone(b, 1)); p.set(4, 5, 'fff'); },
  avocado(p, a, b) { p.ell(7.5, 9.5, 4.6, 4.4, a).ell(7.5, 5, 2.8, 3.4, a); p.ell(7.5, 9.5, 3.3, 3.2, b, 1).ell(7.5, 5.5, 1.6, 2.4, b, 1); p.ell(7.5, 10, 1.8, 1.8, '853'); },
  pear(p, a, b) { p.ell(7.5, 10, 5, 3.8, a).ell(7.5, 5.5, 2.6, 3, a); p.line(4, 13, 11, 13, b).set(5, 8, 'fff').line(8, 3, 8, 1, '583'); },
  cashew(p, a, b) { p.ell(7.5, 6, 4, 4.4, a); for (let i = 0; i < 8; i++) { const an = i * .4; p.ell(8 + Math.cos(an) * 2.6, 11.5 + Math.sin(an) * 1.6, 1, 1, b); } p.line(8, 2, 9, 1, '583'); },
  sprig(p, a, b) { p.line(4, 14, 11, 2, b); [[6, 10, -1], [7, 8, 1], [8, 6, -1], [9, 4, 1]].forEach(([x, y, s]) => p.line(x, y, x + s * 3, y - 2, a, 2).set(x + s * 4, y - 3, tone(a, 2))); },
  bark(p, a, b) { p.poly([[2, 11], [10, 2], [13, 4], [6, 14]], a, (x, y) => tone(a, (x * 2 + y) % 5 === 0 ? -2 : (x + y) % 4 ? 0 : 1)); p.line(3, 11, 10, 3, b); },
  mushroom(p, a, b) { p.rect(6, 8, 4, 6, 'edc').rect(6, 8, 1, 6, 'fff').rect(9, 8, 1, 6, 'cba'); p.ell(7.5, 6.5, 5.6, 3.8, a); p.rect(3, 9, 10, 1, tone(a, -2)); p.ell(5, 5, 1, 1, b, 1).ell(10, 6, 1, 1, b, 1).set(8, 4, b); },
  honeycomb(p, a, b) { p.ell(7.5, 8, 5.6, 5, a); for (let y = 4; y < 13; y += 3) for (let x = 4 + (y % 2) * 2; x < 13; x += 3) if (p.get(x, y) !== -1) p.rect(x, y, 2, 2, b); p.line(11, 12, 11, 14, a); },
  vine(p, a, b) { for (let i = 0; i < 40; i++) { const an = i * .45, r = 5.4 - (i % 13) * .14; p.set(7.5 + Math.cos(an) * r, 8 + Math.sin(an) * r * .8, i % 4 ? a : b).set(7.5 + Math.cos(an) * (r - 2), 8 + Math.sin(an) * (r - 2) * .8, tone(a, -1)); } p.ell(12, 4, 1.5, 1.2, b); },
  pitcher(p, a, b) { p.poly([[4, 5], [11, 5], [11, 10], [8, 14], [6, 14], [4, 10]], a, (x) => tone(a, x < 6 ? 1 : x > 9 ? -1 : 0)); p.ell(7.5, 5, 4, 1.6, b).ell(7.5, 5, 2.4, .8, '310', 1); p.poly([[8, 3], [13, 0], [12, 4]], a); seeds(p, [[6, 8], [9, 9], [7, 11]], b); },
  goo(p, a, b) { p.ell(7.5, 10, 5.4, 3.4, a).ell(6.5, 7, 3, 3, a); p.ell(5.5, 6.5, 1, 1, b, 1).set(10, 9, b).set(4, 10, tone(a, 2)); },
  coral(p, a, b) { p.line(7, 14, 7, 8, a, 2).line(7, 10, 3, 5, a, 2).line(7, 9, 12, 4, a, 2).line(7, 8, 8, 2, a, 2).line(4, 7, 2, 8, a).line(11, 6, 13, 8, a); [[3, 4], [12, 3], [8, 1], [2, 8], [13, 8]].forEach(([x, y]) => p.set(x, y, b)); },
  crystal(p, a, b) { [[7.5, 1, 3, 13], [3.5, 6, 2, 13], [11.5, 5, 2.2, 13]].forEach(([x, y, w, y1]) => p.poly([[x, y], [x + w, y + 3], [x + w * .7, y1 + 1], [x - w * .7, y1 + 1], [x - w, y + 3]], a, (q) => tone(q < x ? b : a, q < x ? 1 : q > x + 1 ? -1 : 0))); },
  shell(p, a, b) { p.ell(7.5, 8, 4.4, 5.6, a); p.line(7, 4, 7, 12, b).line(8, 4, 8, 12, tone(b, -1)); for (let y = 5; y < 12; y += 2) p.set(6, y, 'fff').set(9, y, 'fff'); },
  conch(p, a, b) { p.poly([[2, 4], [9, 2], [13, 7], [8, 14], [5, 10]], a, (x, y) => tone(a, y % 3 === 0 ? -1 : x < 6 ? 1 : 0)); p.poly([[8, 6], [12, 7], [8, 13]], b); p.set(1, 3, a).set(3, 3, tone(a, 1)); },
  scallop(p, a, b) { p.poly([[7.5, 14], [1.5, 6], [4, 3], [7.5, 2], [11, 3], [13.5, 6]], a, (x, y) => tone(a, x % 2 ? 0 : 1)); p.line(7, 13, 3, 5, b).line(7, 13, 7, 3, b).line(8, 13, 12, 5, b).rect(6, 13, 4, 2, a); },
  spiral(p, a, b) { p.ell(7.5, 8, 5.8, 5.4, a); for (let i = 0; i < 40; i++) { const an = i * .28, r = 5.2 - i * .125; p.set(8 + Math.cos(an) * r, 8 + Math.sin(an) * r, b); } },
  disc(p, a, b) { p.ell(7.5, 8, 5.6, 5.4, a); flowerRing(p, 7.5, 8, 5, 2.6, .8, b, -1.57); p.set(7, 8, b); },
  starfish(p, a, b) { for (let i = 0; i < 5; i++) { const an = -1.57 + i * TAU / 5; for (let k = 0; k < 7; k++) p.ell(7.5 + Math.cos(an) * k, 8 + Math.sin(an) * k, 1.8 - k * .2, 1.8 - k * .2, a); p.set(7.5 + Math.cos(an) * 3, 8 + Math.sin(an) * 3, b); } p.set(7, 8, b); },
  log(p, a, b) { p.poly([[2, 9], [10, 3], [14, 6], [6, 13]], a, (x, y) => tone(a, (x + y * 2) % 5 === 0 ? -2 : x + y < 13 ? 1 : 0)); p.ell(4, 11, 2.6, 2.6, b, 1).ell(4, 11, 1.2, 1.2, a, 1); },
  rock(p, a, b) { p.poly([[2, 11], [3, 6], [7, 3], [12, 5], [14, 10], [11, 13], [4, 13]], a, (x, y) => tone(a, x + y < 13 ? 1 : x + y > 19 ? -1 : 0)); p.line(6, 5, 9, 5, b).line(8, 8, 10, 11, tone(a, -2)).set(5, 7, b); },
  ore(p, a, b) { ICON.rock(p, b, tone(b, 1)); [[5, 7], [9, 6], [7, 10], [11, 10]].forEach(([x, y]) => p.rect(x, y, 2, 2, a).set(x, y, tone(a, 2))); },
  bar(p, a, b) { p.poly([[1, 11], [4, 5], [12, 5], [15, 11], [13, 13], [3, 13]], a); p.poly([[4, 5], [12, 5], [13, 8], [3, 8]], tone(b, 0)); p.rect(3, 12, 11, 1, tone(a, -1)).line(5, 6, 8, 6, 'fff'); },
  gem1(p, a, b) { gemPoly(p, [[7.5, 14.5], [1.5, 7], [4, 3], [11, 3], [13.5, 7]], a, b); p.line(2, 7, 13, 7, tone(a, -1)); },
  gem2(p, a, b) { gemPoly(p, [[5, 2], [10, 2], [13.5, 5], [13.5, 11], [10, 14], [5, 14], [1.5, 11], [1.5, 5]], a, b); p.rect(5, 6, 6, 5, tone(a, 1)).rect(6, 7, 4, 3, a).set(5, 5, 'fff'); },
  gem3(p, a, b) { p.ell(7.5, 8, 5.6, 4.8, a); p.ell(5.5, 6, 1.4, 1, tone(b, 1), 1); p.line(8, 11, 11, 9, b).line(6, 9, 9, 8, tone(b, -1)); },
  pearl(p, a, b) { p.ell(7.5, 8, 5, 5, a); p.ell(5.6, 6, 1.4, 1.2, 'fff', 1); p.line(8, 12, 11, 10, b).set(12, 8, b); },
  vase(p, a, b) { p.ell(7.5, 9.5, 4.8, 4.2, a); p.rect(6, 3, 4, 4, a).rect(5, 2, 6, 1, tone(a, 1)); p.line(3, 9, 12, 9, b).line(4, 11, 11, 11, b); seeds(p, [[5, 10], [7, 10], [9, 10]], tone(a, 2)); },
  blade(p, a, b) { p.poly([[2, 13], [3, 9], [11, 1.5], [14, 3], [12, 7], [5, 14]], a, (x, y) => tone(a, x + y < 14 ? 1 : 0)); p.set(6, 9, b).set(9, 6, b).set(11, 4, b).set(5, 12, b); },
  animal(p, a, b) { p.ell(7, 9, 4.6, 3, a).ell(11.5, 6.5, 2.4, 2.2, a); p.rect(3, 11, 2, 3, a).rect(9, 11, 2, 3, a); p.line(12, 4, 14, 2, b).line(10, 4, 9, 2, b).set(12, 6, '222').line(2, 7, 1, 9, b); },
  coin(p, a, b) { p.ell(7.5, 8, 5.4, 5.4, a).ell(7.5, 8, 3.6, 3.6, b, 1).ell(7.5, 8, 2.8, 2.8, a, 1); p.rect(6, 6, 3, 4, b).set(4, 5, 'fff'); },
  beads(p, a, b) { for (let i = 0; i < 12; i++) { const an = i / 12 * TAU; p.ell(7.5 + Math.cos(an) * 5, 7.5 + Math.sin(an) * 5, 1.2, 1.2, i % 2 ? a : b); } p.ell(7.5, 13, 1.6, 1.6, a); },
  box(p, a, b) { p.box(2, 6, 12, 8, a); p.poly([[2, 6], [4, 3], [12, 3], [14, 6]], tone(a, 1)); p.rect(6, 7, 4, 3, b).set(8, 8, '222'); },
  paper(p, a, b) { p.rect(3, 2, 10, 12, b).rect(3, 2, 10, 2, a); for (let y = 6; y < 13; y += 2) p.rect(4, y, 8 - (y % 3), 1, tone(b, -2)); p.rect(9, 9, 3, 3, a); },
  puppet(p, a, b) { p.line(7, 15, 7, 2, 'ca7'); p.ell(6, 4, 2.2, 2.2, a).poly([[3, 14], [5, 6], [9, 6], [12, 14]], a); p.line(9, 7, 14, 10, a).line(5, 7, 1, 11, a).line(2, 4, 4, 4, a); seeds(p, [[6, 9], [8, 11], [5, 12], [6, 3], [10, 12]], b); },
  bowlart(p, a, b) { p.poly([[1.5, 6], [14, 6], [11, 13], [4, 13]], a, (x) => tone(a, x < 5 ? 1 : x > 10 ? -1 : 0)); p.ell(7.5, 6, 6, 1.8, b).ell(7.5, 6, 4.6, 1, tone(b, 1), 1); },
  shard(p, a, b) { p.poly([[2, 4], [9, 2], [14, 8], [9, 14], [4, 11]], b); p.line(4, 6, 10, 5, a).line(5, 9, 11, 9, a).line(8, 5, 8, 9, a).set(6, 11, a); },
  bell(p, a, b) { p.poly([[5, 3], [10, 3], [11, 9], [13, 12], [2, 12], [4, 9]], a, (x) => tone(a, x < 6 ? 1 : x > 9 ? -1 : 0)); p.rect(2, 11, 12, 1, b).ell(7.5, 13, 1.4, 1.2, b).rect(7, 1, 2, 2, b); },
  compass(p, a, b) { p.ell(7.5, 8, 5.8, 5.8, a).ell(7.5, 8, 4, 4, 'fed', 1); p.line(8, 8, 10, 5, 'd33').line(7, 8, 5, 11, '346').set(7, 8, b).rect(6, 1, 3, 2, a); },
  anchor(p, a, b) { p.line(7, 3, 7, 13, a, 2).line(4, 5, 11, 5, a).ell(7.5, 2.5, 1.6, 1.4, b).line(2, 9, 4, 12, a, 2).line(13, 9, 11, 12, a, 2).line(4, 13, 11, 13, a, 2); },
  spyglass(p, a, b) { p.line(2, 13, 6, 9, b, 3).line(6, 9, 9, 6, a, 4).line(10, 5, 12, 3, b, 5).set(13, 2, 'bef').set(12, 2, 'bef'); },
  tooth(p, a, b) { p.poly([[2, 3], [13, 3], [11, 8], [8, 14.5], [5, 9]], a, (x) => tone(a, x < 6 ? 1 : x > 9 ? -1 : 0)); p.rect(2, 2, 12, 2, b); },
  mask(p, a, b) { p.ell(7.5, 8, 5.4, 6, a); p.rect(4, 6, 3, 2, '211').rect(9, 6, 3, 2, '211').rect(5, 11, 6, 1, b).line(7, 7, 7, 10, tone(a, 1)).line(3, 4, 6, 5, b).line(12, 4, 9, 5, b).set(7, 3, b).set(5, 12, 'fff').set(9, 12, 'fff'); },
  scroll(p, a, b) { p.rect(3, 4, 10, 8, a).rect(2, 2, 12, 3, tone(a, 1)).rect(2, 11, 12, 3, tone(a, -1)); p.line(5, 7, 10, 6, b).line(5, 9, 9, 9, b).rect(1, 2, 1, 3, b).rect(14, 11, 1, 3, b); },
  flute(p, a, b) { p.line(2, 13, 13, 2, a, 3); p.line(2, 12, 12, 2, tone(a, 1)); [[5, 10], [7, 8], [9, 6], [11, 4]].forEach(([x, y]) => p.set(x, y, '321')); p.line(3, 13, 4, 12, b, 3); },
  idol(p, a, b) { p.ell(7.5, 5, 3.6, 3.6, a).box(4, 8, 7, 6, a); p.set(6, 5, '211').set(9, 5, '211').poly([[7, 6], [12, 7], [7, 8]], b).rect(3, 13, 9, 1, b).line(5, 10, 9, 10, b).set(7, 1, b); },
  claw(p, a, b) { for (let i = 0; i <= 11; i++) { const an = 3.4 + i * .19, w = 2.4 * (1 - i / 12); p.ell(8 + Math.cos(an) * 6, 10 + Math.sin(an) * 7, w, w, i < 2 ? b : a); } },
  fossil(p, a, b) { ICON.rock(p, a, tone(a, 1)); for (let i = 0; i < 22; i++) { const an = i * .4, r = 3.6 - i * .15; p.set(8 + Math.cos(an) * r, 9 + Math.sin(an) * r * .9, b); } },
  lamp(p, a, b) { p.rect(4, 12, 8, 2, a).rect(4, 4, 8, 1, a).rect(4, 4, 1, 9, a).rect(11, 4, 1, 9, a); p.rect(5, 5, 6, 7, b).ell(7.5, 9, 1.6, 2, 'fff', 1); p.line(5, 3, 7, 1, a).line(10, 3, 8, 1, a); },
  drum(p, a, b) { p.ell(7.5, 12, 5, 2, a); p.rect(3, 5, 10, 7, a).rect(3, 5, 2, 7, tone(a, 1)).rect(11, 5, 2, 7, tone(a, -1)); p.ell(7.5, 4.5, 5.4, 2, b); p.line(3, 8, 12, 8, b).set(7, 4, a).set(2, 3, b).set(13, 3, b); },
  skull(p, a, b) { p.ell(7.5, 6.5, 5.2, 4.8, a); p.rect(5, 10, 6, 3, a); p.ell(5.2, 7, 1.4, 1.5, '322', 1).ell(9.8, 7, 1.4, 1.5, '322', 1).set(7, 9, b).set(6, 12, b).set(8, 12, b).set(10, 12, b); },
  kris(p, a, b) { for (let i = 0; i <= 10; i++) { const x = 4.5 + i * .85 + Math.sin(i * 1.5) * .9, y = 11.5 - i, w = i > 8 ? .5 : 1; for (let k = -w; k <= w; k++) p.set(x + k, y, tone(a, k < 0 ? 1 : -1)); } p.line(2, 10, 7, 13, b, 2).line(4, 12, 2, 14, '743', 2); },
  comb(p, a, b) { p.rect(2, 3, 12, 4, a).rect(2, 3, 12, 1, tone(a, 1)); for (let x = 2; x < 14; x += 2) p.rect(x, 7, 1, 6, b); p.set(5, 4, b).set(8, 5, b).set(11, 4, b); },
  helm(p, a, b) { p.ell(7.5, 7.5, 5.6, 5.6, a); p.ell(7.5, 7.5, 3, 3, tone(a, -2), 1).ell(7.5, 7.5, 2.2, 2.2, b, 1).set(6, 6, 'fff'); p.rect(3, 12, 10, 2, a).set(3, 13, tone(a, -2)).set(7, 13, tone(a, -2)).set(11, 13, tone(a, -2)); },
  tablet(p, a, b) { p.box(3, 2, 10, 12, a); for (let y = 4; y < 13; y += 2) for (let x = 5; x < 11; x += 2) if (hash2(x, y, a.length) > .25) p.set(x, y, b).set(x + (y & 1), y, b); p.set(3, 2, -1).set(12, 13, -1); },
  feather(p, a, b) { leafAt(p, 3, 13, .7, -.72, 14, a, 2.6); p.line(2, 14, 12, 4, 'fed').ell(11, 4, 1.6, 1.6, b, 1).set(11, 4, a); },
  crown(p, a, b) { p.poly([[2, 13], [1.5, 4], [5, 8], [7.5, 2], [10, 8], [13.5, 4], [13, 13]], a, (x, y) => tone(a, x < 6 ? 1 : x > 10 ? -1 : 0)); p.rect(2, 11, 11, 2, tone(a, -1)).set(7, 9, b).set(8, 9, b).set(4, 11, b).set(7, 11, b).set(10, 11, b); },
  book(p, a, b) { p.box(3, 2, 10, 12, a); p.rect(4, 12, 9, 2, 'fed').rect(3, 2, 2, 12, tone(a, -1)); p.rect(7, 5, 4, 1, b).rect(7, 7, 4, 1, b).set(12, 3, b).set(12, 11, b); },
  bone(p, a, b) { p.line(4, 11, 11, 4, a, 3); [[3, 10], [5, 13], [10, 3], [12, 5]].forEach(([x, y]) => p.ell(x, y, 1.6, 1.6, a)); p.line(5, 11, 11, 5, b); },
  egg(p, a, b) { p.ell(7.5, 9, 4.6, 4.8, a).ell(7.5, 6.5, 3.4, 4.2, a); seeds(p, [[5, 10], [9, 8], [8, 12], [10, 11], [7, 5]], b); p.set(6, 5, 'fff'); },
  wing(p, a, b) { p.poly([[2, 3], [8, 4], [14, 9], [11, 9], [10, 13], [7, 10], [5, 13], [4, 8]], a); p.line(2, 3, 13, 9, b).line(5, 4, 10, 12, b).line(4, 4, 5, 12, b); },
  dust(p, a, b) { p.poly([[2, 13], [7.5, 5], [13, 13]], a, (x, y) => tone(a, hash2(x, y) > .6 ? 1 : 0)); seeds(p, [[4, 5], [11, 4], [8, 2], [12, 8], [3, 8]], b); },
  thread(p, a, b) { p.ell(7.5, 8, 5, 4.6, a); for (let i = -4; i < 5; i += 2) p.line(4 + i / 2, 5 - i / 3, 11 + i / 2, 11 - i / 3, b); p.line(12, 11, 14, 14, a); },
  wisp(p, a, b) { p.ell(7.5, 9.5, 4, 4, a); p.poly([[4, 8], [6, 1], [8, 5], [11, 2], [11, 9]], a); p.ell(7.5, 10, 2, 2, b, 1).set(6, 9, '335').set(9, 9, '335'); },
  flame(p, a, b) { p.ell(7.5, 10, 4.4, 4, a); p.poly([[3.5, 9], [6, 4], [7.5, 0.5], [10, 5], [12, 9]], a); p.ell(7.5, 11, 2.4, 2.6, b, 1).ell(7.5, 12, 1.2, 1.2, 'fff', 1); },
  sock(p, a, b) { p.rect(5, 2, 5, 8, a).ell(8.5, 11, 4.4, 2.4, a); p.rect(5, 2, 5, 2, b).rect(5, 6, 5, 1, b).set(11, 11, b); },
  milk(p, a, b) { p.rect(5, 5, 6, 9, a).rect(5, 5, 1, 9, 'fff').rect(10, 5, 1, 9, tone(a, -1)).rect(6, 2, 4, 3, vesselGlass).rect(6, 1, 4, 1, b).rect(5, 8, 6, 3, b).set(7, 9, 'fff'); },
  cheese(p, a, b) { p.poly([[1, 8], [10, 4], [14, 8], [14, 13], [1, 13]], a); p.poly([[1, 8], [10, 4], [14, 8]], tone(a, 1)); p.ell(5, 11, 1.2, 1.2, b, 1).ell(10, 10, 1.4, 1.2, b, 1).set(8, 12, b); },
  cloth(p, a, b) { p.box(2, 5, 12, 9, a).rect(2, 3, 12, 3, tone(a, 1)); for (let y = 7; y < 13; y += 3) for (let x = 4; x < 13; x += 3) p.set(x, y, b).set(x + 1, y + 1, b).set(x - 1, y + 1, b).set(x, y + 2, b); },
  plate(p, a, b) { p.ell(7.5, 10, 6.4, 3.4, 'edc').ell(7.5, 9.5, 4.6, 2.2, 'fff', 1); p.ell(7.5, 8, 4, 2, a); p.poly([[10, 8], [14, 5], [14, 10]], a).set(5, 8, '222').line(6, 9, 10, 9, b); },
  sack(p, a, b) { p.ell(7.5, 10, 5.2, 4.2, a).poly([[4, 8], [5, 3], [10, 3], [11, 8]], a); p.rect(5, 5, 6, 1, 'b74').rect(5, 8, 5, 4, b).set(5, 2, a).set(9, 2, a); },
  noodle(p, a, b) { p.ell(7.5, 9, 5.6, 4.4, a); for (let y = 6; y < 13; y += 2) for (let x = 3; x < 13; x++) if (p.get(x, y) !== -1) p.set(x, y + (x % 4 < 2 ? 1 : 0), b); p.rect(6, 5, 3, 8, 'c44'); },
  can(p, a, b) { p.rect(4, 4, 8, 9, a).rect(4, 6, 8, 5, b).rect(4, 4, 1, 9, tone(a, 1)).rect(11, 4, 1, 9, tone(a, -1)).ell(7.5, 4, 4, 1.3, tone(a, 1)).line(10, 3, 13, 1, a); },
  jar(p, a, b) { p.ell(7.5, 9.5, 5, 4.6, a).rect(3, 8, 9, 4, a); for (let y = 6; y < 14; y++) for (let x = 2; x < 14; x++) if (p.get(x, y) !== -1) p.set(x, y, tone(a, x < 5 ? 1.2 : x < 6 ? .4 : x > 10 ? -1.4 : x > 9 ? -.6 : y > 12 ? -.8 : 0)); p.rect(4, 4, 7, 2, 'bcd').rect(4, 4, 2, 2, 'eff'); p.rect(3, 2, 9, 2, b).rect(3, 2, 9, 1, tone(b, 1.3)).set(11, 3, tone(b, -1.2)).set(10, 3, tone(b, -1.2)); p.poly([[5, 8], [10, 8], [10, 12], [5, 12]], 'fbe9c0').rect(6, 9, 3, 2, a).set(7, 8, LEAF); p.set(4, 7, 'fff').set(4, 8, 'fff').set(3, 9, tone(a, 2)); },
  bottle(p, a, b) { p.ell(7.5, 11, 3.6, 3.4, a).rect(5, 6, 6, 6, a); for (let y = 5; y < 15; y++) for (let x = 3; x < 13; x++) if (p.get(x, y) !== -1) p.set(x, y, tone(a, x < 6 ? 1.2 : x > 9 ? -1.4 : x > 8 ? -.5 : y > 12 ? -.8 : 0)); p.rect(6, 3, 3, 3, tone(a, .6)).set(6, 3, 'fff').rect(6, 1, 3, 2, 'b0703a').set(6, 1, 'dfa060'); p.rect(4, 9, 7, 3, 'fbe9c0').rect(6, 9, 3, 3, b).set(5, 7, 'fff').set(5, 8, 'fff'); },
  bag(p, a, b) { p.rect(3, 3, 10, 11, a).rect(3, 3, 2, 11, tone(a, 1)).rect(11, 3, 2, 11, tone(a, -1)); for (let x = 3; x < 13; x += 2) p.set(x, 2, a).set(x, 14, a); p.ell(7.5, 8.5, 3, 2.6, 'fed', 1).ell(7.5, 8.5, 1.6, 1.4, b, 1); },
  perfume(p, a, b) { p.ell(7.5, 10, 4.8, 4, a); p.rect(6, 4, 4, 2, vesselGlass).rect(6, 2, 4, 2, 'fc4').ell(7.5, 1.8, 1.4, 1, b); p.ell(5.5, 9, 1, 1.4, 'fff', 1).line(6, 12, 10, 12, b); },
  garland(p, a, b) { for (let i = 0; i < 14; i++) { const an = i / 14 * TAU; p.ell(7.5 + Math.cos(an) * 5, 7 + Math.sin(an) * 5, 1.4, 1.4, i % 3 ? a : b); } p.rect(7, 12, 2, 3, b); },
  seed(p, a, b, art) { p.poly([[3, 3], [12, 3], [13, 14], [2, 14]], 'eca', (x) => tone('eca', x < 4 ? 1 : x > 10 ? -1 : 0)); p.rect(3, 2, 10, 2, 'b63').rect(3, 4, 10, 1, 'fed'); const q = new Px(16, 16); (ICON[art[3]] || ICON.round)(q, a, b, art); for (let y = 0; y < 8; y++) for (let x = 0; x < 8; x++) { const c = q.get(x * 2, y * 2) !== -1 ? q.get(x * 2, y * 2) : q.get(x * 2 + 1, y * 2 + 1); if (c !== -1) p.set(4 + x, 6 + y, c); } },
  sapling(p, a, b) { p.rect(4, 11, 8, 3, 'b64').rect(3, 10, 10, 1, 'd86'); p.line(7, 10, 7, 5, '753'); leafAt(p, 7, 7, -.8, -.6, 5, LEAF, 1.5); leafAt(p, 7, 7, .8, -.6, 5, LEAF, 1.5); leafAt(p, 7, 5, 0, -1, 4, '6c5', 1.4); p.ell(12, 7, 1.4, 1.4, a).set(3, 8, a); },
  // dishes
  dish_plate(p, a, b) { p.ell(7.5, 10, 6.6, 3.6, 'dcc').ell(7.5, 9.6, 5, 2.4, 'fff', 1); p.ell(7, 8, 4, 2.6, a).ell(9.5, 7, 2, 1.6, b); seeds(p, [[5, 7], [7, 9], [4, 9]], b).set(8, 5, '5a4').set(6, 6, '5a4'); },
  dish_bowl(p, a, b) { p.poly([[1.5, 7], [14, 7], [11, 13.5], [4, 13.5]], '47a', (x) => tone('47a', x < 5 ? 1 : x > 10 ? -1 : 0)); p.ell(7.5, 6.5, 5.6, 3, a); seeds(p, [[4, 6], [7, 5], [10, 6], [8, 7], [6, 8]], b); p.line(3, 10, 12, 10, 'fff'); },
  dish_soup(p, a, b) { p.poly([[1, 7], [14.5, 7], [12, 13.5], [4, 13.5]], 'c54', (x) => tone('c54', x < 5 ? 1 : x > 10 ? -1 : 0)); p.ell(7.5, 7, 6.2, 2.6, 'edc').ell(7.5, 7, 5, 1.9, a, 1); p.ell(5, 6.6, 1.4, .8, b, 1).ell(9.5, 7, 1.2, .8, tone(b, -1), 1).set(7, 6, '5a4').set(8, 8, '5a4').line(12, 6, 15, 1, 'ca7'); },
  dish_skewer(p, a, b) { [[2, 13, 11, 4], [5, 14, 14, 5]].forEach(([x, y, x2, y2]) => { p.line(x, y, x2, y2, 'db8'); for (let i = 2; i < 5; i++) p.ell(lerp(x, x2, i / 5 + .1), lerp(y, y2, i / 5 + .1), 1.7, 1.7, i % 2 ? a : b); }); },
  dish_glass(p, a, b) { p.poly([[3, 3], [12, 3], [11, 14], [4, 14]], a, (x) => tone(a, x < 5 ? 1 : x > 9 ? -1 : 0)); p.rect(3, 3, 10, 2, b).rect(4, 13, 7, 1, vesselGlass).set(5, 7, 'fff').set(5, 8, 'fff').rect(7, 7, 2, 2, tone(a, 2)).line(10, 5, 12, 0, 'e55'); },
  dish_cake(p, a, b) { p.poly([[2, 8], [9, 4], [14, 7], [14, 12], [7, 14], [2, 13]], a); p.poly([[2, 8], [9, 4], [14, 7], [7, 10]], b); p.line(3, 11, 7, 12, b).line(7, 12, 13, 9, b).ell(8, 5, 1.4, 1.4, 'e34'); },
  dish_leafwrap(p, a, b) { p.poly([[1, 9], [7.5, 5], [14.5, 9], [7.5, 14]], '3a4', (x, y) => tone('3a4', (x + y) % 4 === 0 ? -1 : 0)); p.ell(7, 8, 3.6, 2.6, a).ell(10, 9, 1.6, 1.2, b).set(5, 9, b).set(7, 6, 'fff'); },
  dish_roll(p, a, b) { [[3, 11], [5, 8], [7, 5]].forEach(([x, y]) => { p.line(x, y, x + 6, y + 1, a, 3); p.set(x + 6, y + 1, b).set(x + 7, y + 1, b); }); },
  dish_bag(p, a, b) { ICON.bag(p, a, b); },
  // tools
  tool_hoe(p, a, b) { p.line(3, 13, 11, 4, b, 2); p.line(8, 2, 13, 6, a, 2).line(13, 6, 12, 9, a, 2); },
  tool_can(p, a, b) { p.box(4, 6, 7, 8, a); p.line(11, 10, 14, 6, a, 2).rect(13, 4, 2, 3, tone(a, 1)).line(4, 7, 2, 9, b).line(2, 9, 4, 12, b).line(5, 5, 7, 3, b).line(7, 3, 10, 5, b).rect(5, 6, 5, 1, '6cf'); },
  tool_axe(p, a, b) { p.line(3, 14, 10, 4, b, 2); p.poly([[7, 3], [12, 1], [14, 7], [11, 9], [9, 6]], a, (x, y) => tone(a, x > 11 ? 1 : 0)); },
  tool_pick(p, a, b) { p.line(3, 13, 10, 6, b, 2); for (let i = 0; i <= 12; i++) { const an = -2.3 + i * .25; p.ell(6 + Math.cos(an) * 7, 9.5 + Math.sin(an) * 7.2, 1, 1, a); } },
  tool_sickle(p, a, b) { for (let i = 0; i <= 14; i++) { const an = 3 + i * .24, w = 1.5 - i * .06; p.ell(8.5 + Math.cos(an) * 4.8, 6.5 + Math.sin(an) * 4.8, w, w, a); } p.line(4, 9, 3, 14, b, 2); },
  tool_rod(p, a, b) { p.line(2, 14, 12, 2, b).line(3, 14, 6, 10, a, 2).line(12, 2, 14, 9, 'eee').ell(14, 10, .8, 1, 'e44').ell(5, 10, 1.4, 1.4, 'ccc'); },
  tool_net(p, a, b) { p.line(2, 14, 8, 8, b, 2); p.ell(10.5, 5, 4, 4, a, 1).ell(10.5, 5, 2.8, 2.8, 'eef', 1); for (let i = 8; i < 14; i += 2) p.line(i, 3, i, 7, 'abc'); },
  weapon_sword(p, a, b) { p.poly([[5, 10], [11, 2], [14, 1], [13, 5], [7, 12]], a, (x, y) => tone(a, x + y < 14 ? 2 : -1)); p.line(3, 9, 8, 13, 'fc4', 2).line(2, 14, 4, 12, b, 2); },
  weapon_dagger(p, a, b) { p.poly([[6, 9], [10, 3], [13, 2], [12, 6], [8, 11]], a, (x, y) => tone(a, x + y < 14 ? 2 : -1)); p.line(5, 9, 8, 12, 'ca5', 2).line(3, 13, 5, 11, b, 2); },
  weapon_spear(p, a, b) { p.line(1, 14, 10, 5, b, 2); p.poly([[9, 6], [10, 3], [15, 0], [12, 6]], a, (x, y) => tone(a, x + y < 15 ? 1 : -1)); p.line(8, 5, 11, 8, 'e54', 1); },
  weapon_sling(p, a, b) { p.line(7, 14, 7, 8, a, 2).line(7, 8, 3, 3, a, 2).line(8, 8, 12, 3, a, 2); p.line(3, 3, 12, 3, b).ell(7.5, 4, 1.4, 1.4, 'ddd'); p.rect(6, 11, 3, 2, b); },
  weapon_hammer(p, a, b) { p.line(3, 14, 9, 7, b, 2); p.poly([[6, 5], [10, 1], [14.5, 6], [10, 10]], a, (x, y) => tone(a, x + y < 14 ? 1 : x + y > 17 ? -2 : 0)); p.line(8, 6, 11, 3, b); },
  // hats
  hat_cone(p, a, b) { p.poly([[7.5, 2], [15, 12], [0, 12]], a, (x, y) => tone(a, y % 3 === 0 ? -1 : x < 7 ? 1 : 0)); p.rect(1, 12, 14, 1, b); },
  hat_cap(p, a, b) { p.ell(7, 9, 5, 5, a).rect(2, 10, 14, 4, -1).rect(2, 10, 11, 1, b).rect(9, 11, 6, 2, tone(a, -1)); },
  hat_fez(p, a, b) { p.poly([[3, 13], [4, 4], [12, 4], [13, 13]], a, (x) => tone(a, x < 5 ? 1 : x > 10 ? -1 : 0)); p.ell(7.5, 4, 4, 1.2, b); },
  hat_band(p, a, b) { p.ell(7.5, 8, 5.6, 4, a).rect(2, 11, 12, 3, -1).rect(2, 9, 12, 2, tone(a, -1)); seeds(p, [[4, 7], [7, 6], [10, 7], [6, 9], [9, 9]], b); p.line(13, 9, 15, 13, a, 2); },
  hat_bucket(p, a, b) { p.poly([[4, 3], [11, 3], [12, 9], [3, 9]], a, (x) => tone(a, x < 5 ? 1 : x > 10 ? -1 : 0)); p.rect(3, 8, 10, 1, b).ell(7.5, 11, 7, 2, a); },
  hat_flowers(p, a, b) { for (let i = 0; i < 7; i++) p.ell(1.5 + i * 2, 9 - Math.sin(i / 6 * 3.1) * 4, 1.5, 1.5, i % 2 ? a : tone(a, 1)).set(1.5 + i * 2, 11 - Math.sin(i / 6 * 3.1) * 4, b); },
  hat_helm(p, a, b) { p.ell(7.5, 9, 6, 6, a).rect(1, 11, 14, 5, -1).rect(1, 10, 13, 2, tone(a, -1)).ell(7.5, 6, 1.5, 1.5, b); },
  hat_turban(p, a, b) { p.ell(7.5, 8, 6, 4.6, a); p.line(2, 9, 11, 4, tone(a, 1)).line(4, 11, 13, 7, tone(a, -1)).line(4, 5, 12, 10, tone(a, -1)); p.ell(7.5, 7, 1.4, 1.6, b).line(7, 5, 8, 1, b); },
  hat_feather(p, a, b) { for (let i = -2; i < 3; i++) leafAt(p, 7.5 + i * 1.5, 11, i * .28, -.95, 9 - Math.abs(i), i % 2 ? b : a, 1.3); p.rect(2, 11, 12, 2, b); },
  hat_ears(p, a, b) { p.poly([[2, 11], [2, 2], [7, 8]], a).poly([[13, 11], [13, 2], [8, 8]], a).poly([[3, 9], [3, 5], [5, 8]], b).poly([[12, 9], [12, 5], [10, 8]], b); p.rect(2, 10, 12, 2, a); },
  hat_tri(p, a, b) { p.poly([[0, 11], [3, 5], [7.5, 3], [12, 5], [15, 11], [7.5, 8]], a); p.line(1, 11, 7, 8, b).line(8, 8, 14, 11, b).ell(7.5, 6, 1.4, 1.2, 'fff'); },
  hat_chef(p, a, b) { p.ell(4.5, 6, 3, 3, a).ell(10.5, 6, 3, 3, a).ell(7.5, 4.5, 3, 3, a).rect(4, 8, 7, 5, a).rect(4, 11, 7, 2, b); },
  hat_hood(p, a, b) { p.ell(7.5, 8, 5.6, 6.4, a).ell(7.5, 9.5, 3.4, 4, '213', 1); p.line(4, 13, 11, 13, b).set(7, 3, b).set(6, 9, b).set(9, 9, b); },
  hat_crown(p, a, b) { ICON.crown(p, a, b); },
  necklace(p, a, b) { for (let i = 0; i < 20; i++) { const an = i / 19 * 3.4 - .15; p.set(7.5 + Math.cos(an) * 5.4, 3 + Math.sin(an) * 6.5, 'ca6'); } p.ell(7.5, 11, 2.8, 3, a).ell(7.5, 11, 1.3, 1.4, b, 1).set(6, 9, 'fff'); },
  ring(p, a, b) { p.ell(7.5, 9.5, 4.8, 4.6, a).ell(7.5, 9.5, 2.8, 2.6, -1, 1); for (let y = 0; y < 16; y++) for (let x = 0; x < 16; x++) if (((x - 7.5) / 2.9) ** 2 + ((y - 9.5) / 2.8) ** 2 <= 1) p.set(x, y, -1); p.ell(7.5, 3.5, 2.2, 2, b).set(7, 2, 'fff'); },
  pouch(p, a, b) { ICON.sack(p, a, b); }, hook(p, a, b) { for (let i = 0; i < 12; i++) { const an = i * .3; p.set(7 + Math.cos(an) * 4, 9 + Math.sin(an) * 4, a).set(7 + Math.cos(an) * 3.3, 9 + Math.sin(an) * 3.3, a); } p.line(11, 9, 11, 2, a, 2).ell(11, 2, 1.4, 1.4, b).line(3, 9, 5, 7, a); },
  boots(p, a, b) { [[1, 0], [7, 1]].forEach(([x, y]) => { p.rect(x + 1, 3 + y, 4, 8, a).ell(x + 4, 11 + y, 3.4, 2, a).rect(x + 1, 3 + y, 4, 2, b).rect(x + 1, 12 + y, 7, 1, tone(b, -1)); }); },
  // small craftables
  fert(p, a, b) { ICON.sack(p, a, b); }, bait(p, a, b) { p.rect(4, 6, 8, 8, '9ab').rect(4, 5, 8, 1, 'cde'); for (let i = 0; i < 4; i++) p.line(4 + i * 2, 5, 5 + i * 2, 1 + i % 2, i % 2 ? a : b, 1); p.rect(5, 9, 6, 3, a); },
  tackle(p, a, b) { p.ell(7.5, 7, 4, 4.4, a); p.rect(3, 7, 10, 1, 'fff'); p.ell(7.5, 9.5, 3, 2, b); p.line(7, 2, 7, 0, 'ccc').line(8, 12, 10, 14, 'aaa'); },
  bomb(p, a, b) { p.ell(7, 9.5, 5, 4.8, a); p.line(10, 5, 12, 3, 'ca7').set(13, 2, b).set(12, 1, 'fe5').set(14, 3, 'fe5').set(5, 7, 'fff'); },
  potion(p, a, b) { p.ell(7.5, 10.5, 4.6, 3.8, a).rect(6, 4, 4, 4, vesselGlass).rect(6, 2, 4, 2, 'a63').ell(6, 9.5, 1.2, 1, b, 1).set(9, 12, b).set(8, 8, b); },
  totem(p, a, b) { p.box(5, 2, 6, 12, a).rect(3, 3, 10, 2, a); p.set(6, 5, 'fff').set(9, 5, 'fff').rect(6, 7, 4, 1, b).rect(6, 10, 4, 2, b).set(7, 10, a); },
  mapscroll(p, a, b) { p.poly([[2, 3], [13, 2], [14, 12], [3, 14]], a, (x, y) => tone(a, hash2(x >> 1, y >> 1, 4) > .75 ? -1 : 0)); p.line(4, 11, 6, 8, b).line(7, 8, 9, 9, b); p.line(10, 4, 12, 7, 'd22').line(12, 4, 10, 7, 'd22'); },
};
// fish icon with parametric bodies
ICON.fish = function (p, a, b, art) {
  const body = art[3], eye = (x, y) => p.set(x, y, '112').set(x - 1, y - 1, 'fff');
  const F = (rx, ry, tail, cy = 8) => { p.ell(7, cy, rx, ry, a); for (let x = 1; x < 13; x++) for (let y = cy; y < cy + ry + 1; y++) if (p.get(x, y) !== -1 && y > cy + ry * .25) p.set(x, y, tone(b, y > cy + ry * .7 ? -1 : 0)); p.poly([[7 + rx - 1.5, cy], [14.5, cy - tail], [13, cy], [14.5, cy + tail]], a); eye(7 - rx + 2, cy - 1); };
  switch (body) {
    case 'std': F(5, 3.4, 3.5); p.poly([[5, 5], [8, 2.5], [10, 5]], tone(a, -1)).line(6, 9, 8, 10, tone(a, -1)); break;
    case 'mini': F(4, 2.2, 2.4); p.line(4, 8, 10, 8, b); break;
    case 'tall': F(4.6, 5, 4); p.poly([[4, 4], [9, 1], [10, 5]], tone(a, -1)); p.poly([[5, 12], [9, 15], [9, 11]], tone(a, -1)); break;
    case 'long': F(6, 2.4, 3); p.rect(5, 5, 6, 1, tone(a, -1)); for (let x = 3; x < 11; x += 2) p.set(x, 8, b); break;
    case 'stripe': F(5, 3.8, 3.5); for (const x of [5, 8, 11]) for (let y = 3; y < 14; y++) if (p.get(x, y) !== -1) p.set(x, y, b); p.poly([[5, 5], [8, 2], [10, 5]], tone(a, -1)); eye(4, 7); break;
    case 'spot': F(5, 3.6, 3.5); for (let i = 0; i < 9; i++) { const x = 4 + hash2(i, 3) * 7 | 0, y = 5 + hash2(i, 4) * 5 | 0; if (p.get(x, y) !== -1) p.set(x, y, b); } p.poly([[5, 5], [8, 2.5], [10, 5]], tone(a, -1)); break;
    case 'round': F(4.6, 4.4, 3.5); p.ell(8, 8, 1.6, 1.6, b, 1); break;
    case 'puff': F(4.8, 4.8, 2.5); [[4, 2], [8, 2], [12, 4], [3, 13], [8, 14], [1, 6]].forEach(([x, y]) => p.line(x, y, lerp(x, 7, .3), lerp(y, 8, .3), tone(a, -1))); break;
    case 'cat': F(5.6, 3, 3); p.line(2, 9, 0, 12, tone(a, -1)).line(3, 10, 3, 13, tone(a, -1)).line(2, 7, 0, 5, tone(a, -1)); break;
    case 'fancy': p.poly([[8, 8], [14, 1], [15, 8], [14, 15]], b, (x, y) => tone(b, (x + y) % 3 === 0 ? 1 : 0)); p.poly([[4, 6], [8, 1], [11, 6]], b).poly([[5, 10], [8, 15], [11, 10]], tone(b, -1)); p.ell(6, 8, 4.4, 2.6, a); eye(3, 7); break;
    case 'eel': for (let i = 0; i <= 26; i++) { const x = 1.5 + i * .46, y = 8 + Math.sin(i * .42) * 3.4, w = i < 4 ? 1.7 : 1.5 - i * .03; p.ell(x, y, w, w, i % 5 === 0 ? b : a); } p.set(2, 7, '112'); break;
    case 'ray': p.poly([[1, 8], [7, 2], [13, 7], [7, 13]], a, (x, y) => tone(a, x + y < 12 ? 1 : x + y > 18 ? -1 : 0)); p.line(11, 9, 15, 14, tone(a, -1)); seeds(p, [[6, 5], [9, 7], [7, 10], [5, 8]], b).set(3, 7, '112').set(4, 9, '112'); break;
    case 'shark': F(6, 2.8, 4.4); p.poly([[5, 6], [8, 1], [9, 6]], a).poly([[5, 10], [8, 14], [9, 10]], tone(a, -1)); p.line(1, 9, 3, 10, 'fff'); break;
    case 'sail': F(5, 2.4, 4.4, 9); p.poly([[3, 7], [5, 1], [11, 2], [11, 8]], b, (x) => tone(b, x % 2 ? 0 : -1)); p.line(0, 9, 3, 9, a); break;
    case 'squid': p.poly([[5, 8], [7.5, 0.5], [10, 8]], a).ell(7.5, 7, 3, 2.6, a); for (let i = 0; i < 5; i++) p.line(5 + i * 1.3, 9, 3.5 + i * 2, 14, i % 2 ? b : a); eye(6, 8); eye(10, 8); break;
    case 'octo': p.ell(7.5, 5.5, 4.4, 4, a); for (let i = 0; i < 6; i++) p.line(4 + i * 1.4, 9, 1.5 + i * 2.4, 13, a, 2).set(2 + i * 2.4, 12, b); eye(6, 6); eye(10, 6); p.set(7, 3, b).set(9, 2, b); break;
    case 'jelly': p.ell(7.5, 5.5, 5, 3.8, a); p.rect(3, 8, 10, 1, b); for (let i = 0; i < 5; i++) for (let y = 9; y < 14; y++) p.set(4 + i * 1.8 + (y % 3 === 0 ? 1 : 0), y, i % 2 ? a : b); break;
    case 'crab': p.ell(7.5, 9, 4.6, 3.2, a); p.ell(2.5, 5, 2, 2, a).ell(12.5, 5, 2, 2, a).set(2, 4, -1).set(13, 4, -1); for (let i = 0; i < 3; i++) p.line(4, 10 + i, 1, 10 + i * 1.6, tone(a, -1)).line(11, 10 + i, 14, 10 + i * 1.6, tone(a, -1)); p.set(6, 5, b).set(9, 5, b).set(6, 4, '112').set(9, 4, '112').line(6, 10, 9, 10, b); break;
    case 'shrimp': for (let i = 0; i <= 12; i++) { const an = 3.6 + i * .3; p.ell(8 + Math.cos(an) * 4.4, 8.5 + Math.sin(an) * 4.2, 1.9 - i * .06, 1.9 - i * .06, i % 3 ? a : b); } p.line(4, 6, 1, 2, b).line(5, 5, 4, 1, b).set(4, 7, '112'); break;
    case 'clam': p.ell(7.5, 10, 6, 3.6, a).ell(7.5, 6.5, 5.6, 3.2, a); for (let x = 3; x < 13; x += 2) p.line(x, 4, x, 7, tone(a, 1)); p.rect(2, 8, 12, 2, b).ell(7.5, 9, 1.2, 1.2, 'fff'); break;
    case 'snail': p.ell(8.5, 7, 4.4, 4.4, a); for (let i = 0; i < 18; i++) { const an = i * .4, r = 3.6 - i * .2; p.set(8.5 + Math.cos(an) * r, 7 + Math.sin(an) * r, tone(a, -2)); } p.rect(2, 11, 11, 2, b).line(2, 11, 1, 7, b).line(4, 11, 3, 8, b); break;
    case 'slug': p.ell(7.5, 9, 6, 3, a); for (let i = 2; i < 14; i += 2) p.set(i, 7 + (i % 4 ? 0 : 1), b).set(i, 10, b); break;
    case 'horse': p.ell(6.5, 8, 5, 4.6, a).rect(1, 11, 12, 4, -1).ell(6.5, 10, 4, 1.4, tone(a, -1)).line(11, 10, 15, 11, b).set(4, 6, b).set(9, 6, b); break;
    case 'seahorse': for (let i = 0; i <= 14; i++) { const x = 8 + Math.sin(i * .5) * 1.8, y = 4 + i * .72; p.ell(x, y, 1.9 - i * .09, 1.6 - i * .06, i % 3 ? a : b); } p.line(7, 4, 3, 5, a, 2).set(7, 3, '112').line(8, 1, 9, 2, b).poly([[10, 5], [13, 7], [10, 9]], b); break;
    case 'angler': p.ell(7, 9, 5, 4.4, a); p.poly([[11, 9], [15, 6], [15, 12]], a); p.line(5, 5, 3, 1, a).ell(2.5, 2.5, 1.4, 1.4, b).rect(2, 10, 5, 2, '200'); seeds(p, [[2, 10], [4, 10], [6, 10]], 'fff'); eye(5, 8); break;
    case 'turtle': p.ell(7.5, 8, 4.8, 3.8, b).ell(2, 7, 1.6, 1.4, a); p.line(4, 11, 2, 14, a, 2).line(10, 11, 13, 13, a, 2).line(10, 5, 13, 3, a, 2); seeds(p, [[6, 7], [9, 7], [7, 9], [8, 6]], tone(b, -2)).set(1, 6, '112'); break;
    default: F(5, 3.4, 3.5);
  }
};
ICON.bug = function (p, a, b, art) {
  const t = art[3];
  switch (t) {
    case 'butterfly': case 'moth': { const w = t === 'moth' ? 1 : 0; for (const s of [-1, 1]) { p.ell(7.5 + s * 3.6, 5.2 + w, 3.2, 3.4 - w * .6, a).ell(7.5 + s * 2.8, 10.6, 2.4, 2.6, tone(a, -1)); p.ell(7.5 + s * 4, 5 + w, 1.2, 1.2, b, 1).set(7.5 + s * 3, 11, b); } p.rect(7, 4, 2, 9, '321').line(7, 3, 5, 1, '321').line(8, 3, 10, 1, '321'); break; }
    case 'beetle': case 'firefly': case 'horn': p.ell(7.5, 9, 4, 4.8, a).ell(7.5, 4.5, 2.4, 1.8, tone(a, -1)); p.line(7, 5, 7, 13, tone(a, -2)); seeds(p, [[5, 8], [10, 8], [6, 11], [9, 11]], b); for (let i = 0; i < 3; i++) p.line(4, 7 + i * 2, 2, 6 + i * 3, '321').line(11, 7 + i * 2, 13, 6 + i * 3, '321'); if (t === 'horn') p.line(7, 4, 7, 0, a, 2).line(7, 1, 10, 0, b); if (t === 'firefly') p.rect(5, 11, 5, 3, b); break;
    case 'dragonfly': p.line(8, 14, 8, 5, a, 2).ell(7.5, 3.5, 2, 1.6, a); p.ell(4, 6, 3.4, 1, b).ell(11.5, 6, 3.4, 1, b).ell(4.4, 8.4, 3, .9, b).ell(11, 8.4, 3, .9, b); break;
    case 'mantis': p.line(4, 13, 9, 6, a, 2).ell(10, 4, 2, 1.6, a).line(9, 7, 13, 8, b).line(13, 8, 12, 5, b).line(6, 11, 9, 14, a).line(5, 12, 3, 15, a).set(9, 3, '112').set(11, 3, '112').ell(5, 10, 2, 1.4, b); break;
    case 'stick': p.line(2, 13, 13, 2, a, 1).line(5, 10, 3, 7, b).line(5, 10, 8, 13, b).line(9, 6, 7, 3, b).line(9, 6, 12, 9, b).line(13, 2, 15, 1, b); break;
    case 'cricket': p.ell(7, 9, 5, 2.4, a).ell(2.8, 8, 1.8, 1.8, a); p.line(8, 9, 11, 3, b).line(11, 3, 13, 12, b).line(5, 11, 4, 14, b).line(2, 6, 5, 1, b).set(2, 8, '112'); break;
    case 'ant': p.ell(3.5, 7, 2, 1.8, a).ell(7, 8, 1.6, 1.4, a).ell(11.5, 8, 2.8, 2.2, b); for (let i = 0; i < 3; i++) p.line(7, 9, 5 + i * 2, 13, a); p.line(3, 5, 1, 3, a); break;
    case 'bee': p.ell(8, 9, 4.6, 3.4, a); for (const x of [6, 9]) p.rect(x, 6, 2, 7, b); p.ell(6, 4, 2.4, 2, 'def').ell(10, 4, 2.4, 2, 'def').set(4, 8, '112').line(13, 9, 14, 9, b); break;
    case 'hermit': p.ell(9.5, 6.5, 4, 4, b); for (let i = 0; i < 16; i++) { const an = i * .4, r = 3 - i * .18; p.set(9.5 + Math.cos(an) * r, 6.5 + Math.sin(an) * r, tone(b, -2)); } p.ell(5, 11, 3, 2, a).ell(2.5, 9, 1.6, 1.4, a).line(7, 12, 8, 14, a).line(5, 12, 5, 14, a).set(4, 8, '112').set(6, 8, '112'); break;
    case 'spider': p.ell(7.5, 9.5, 3.4, 3.4, a).ell(7.5, 5.5, 2, 1.8, a); for (const s of [-1, 1]) for (let i = 0; i < 4; i++) { p.line(7.5 + s * 2, 6 + i, 7.5 + s * 5, 3 + i * 2.4, b).line(7.5 + s * 5, 3 + i * 2.4, 7.5 + s * 6, 6 + i * 2.6, b); } seeds(p, [[7, 8], [8, 11], [6, 10]], b); break;
    case 'snailbug': ICON.fish(p, a, b, [0, a, b, 'snail']); break;
    case 'pede': for (let i = 0; i <= 16; i++) { const x = 2 + i * .7, y = 8 + Math.sin(i * .6) * 3; p.ell(x, y, 1.2, 1.2, a); if (i % 2) p.set(x, y - 2, b).set(x, y + 2, b); } break;
  }
};
// furniture icons are half-size views of the placed sprite; machines reuse world sprites too
const iconCache = {};
// crops, seed packets and dishes have their own 24 by 24 picture; the world shows a smaller drawing of it, not a shrunk copy
function picOf(it) {
  if (it.art && it.art.rows) return null;
  if (DISHART[it.id]) return DISHART[it.id];
  const of = id => { const c = CROPS[id], f = c && CROPART[CROPART[id] ? id : c.like]; return f && (a => f(a, hx(c.c1), hx(c.c2))); };
  if (it.grows && it.art && it.art[0] === 'seed') { const f = of(it.grows); return f && ((a, q) => { const k = a.k; a.p([3, 2, 21, 2, 22, 23, 2, 23], 'f0d8a0').p([3, 1, 21, 1, 21, 5, 3, 5], CROPS[it.grows].kind === 'W' ? '4a6ac8' : 'b8643a').l(3, 6, 21, 6, 'fff4d4', 1); const p2 = new Px(q.w, q.h); f(new Pen(p2, a.x + 4.6 * k, a.y + 6.8 * k, k * .62)); q.blit(p2.out(-2.4), 0, 0); }); }
  return it.cat !== 'dish' && !it.place ? of(it.id) : null;
}
// its new picture, if it has one: it is never pressed smaller or pulled larger, in a box of any size it sits in the middle at its own size
function ownIcon(id) { if (!twoOn || !ITEMS[id] || ITEMS[id].fix || hasTwo('i/' + id + '_s')) return null; const c = two('i/' + id); return c && c.width <= 16 ? c : null; }
function iconIn(g, id, x, y, w, h = w) { const c = ownIcon(id); if (c) g.drawImage(c, Math.round(x + (w - c.width) / 2), Math.round(y + (h - c.height) / 2)); else g.drawImage(icon(id, 1), x, y, w, h); }
function icon(id, small) {
  const key = small ? id + '/s' : id; if (iconCache[key]) return iconCache[key]; { const f = fishIcon(id); if (f) return iconCache[key] = f; }
  const it = ITEMS[id]; if (it && it.fix) { const c = fixCv(id, 1), z = Math.min(1, 40 / Math.max(c.width, c.height)), k = document.createElement('canvas'); k.width = k.height = Math.min(40, Math.max(c.width, c.height)); const g = k.getContext('2d'); g.imageSmoothingEnabled = false; g.drawImage(c, (k.width - c.width * z) / 2, k.height - c.height * z, c.width * z, c.height * z); return iconCache[key] = k; } const p = new Px(16, 16), art = it ? it.art : ['rock', '888', 'aaa'];
  if (Array.isArray(art.rows)) { art.rows.forEach((r, y) => [...r].forEach((ch, x) => { const c = art.palette[ch]; if (c) p.set(x, y, c.replace('#', '')); })); return iconCache[key] = p.canvas(); }
  { const w = it && !small && twoRaw('i/' + id); if (w) return iconCache[key] = w; } // drawn by hand
  { const w = it && wartIcon(id, small); if (w) return iconCache[key] = w; }
  const pic = it && (picOf(it) || !small && !art.rows && bagPic(it));
  if (pic) { const N = small ? 16 : 26, q = new Px(N, N); pic(new Pen(q, small ? .6 : 1, small ? .6 : 1, small ? .62 : 1), q); return iconCache[key] = q.out(-2.8).canvas(); }
  if (id === 'drone_station' && !small) { const c = droneIcon(); if (c) return iconCache[key] = c; }
  const big = it && it.place && typeof placedSprite === 'function' ? placedSprite(it) : null;
  if (big) { const c = document.createElement('canvas'); c.width = c.height = 32; const g = c.getContext('2d'); g.imageSmoothingEnabled = false; const s = Math.min(1, 32 / Math.max(big.w, big.h)); g.drawImage(big.canvas(), (32 - big.w * s) / 2, (32 - big.h * s) / 2, big.w * s, big.h * s); return iconCache[key] = c; }
  (ICON[art[0]] || ICON.rock)(p, art[1], art[2], art, id); p.out();
  if (it && it.id && it.cat === 'tool' && it.tier >= 4) p.set(12, 1, 'fff');
  return iconCache[key] = p.canvas();
}
