// ---------- the new pictures: twice the detail. Every canvas keeps its old size and carries the fine picture in .hi ----------
// TWO_ART comes from art/two/: p the sheets, m where each picture is [sheet, x, y, w, h, foot x, foot y] in fine dots
const TWOA = typeof TWO_ART === 'undefined' ? { p: [], m: {}, lamp: {}, smoke: {} } : TWO_ART, twoImg = [], twoCut = {}; let twoOn = false;
if (typeof Image !== 'undefined' && TWOA.p.length) { let left = TWOA.p.length; TWOA.p.forEach((b, i) => { const im = new Image(); im.onload = () => { twoImg[i] = im; if (!--left) { twoOn = true; for (const f of twoReady) f(); } }; im.src = 'data:image/png;base64,' + b; }); }
const twoReady = [], hasTwo = k => twoOn && k in TWOA.m;
if (typeof CanvasRenderingContext2D !== 'undefined') { const draw = CanvasRenderingContext2D.prototype.drawImage; CanvasRenderingContext2D.prototype.drawImage = function (c, ...a) {
  const h = c && c.hi; if (!h) return draw.call(this, c, ...a); const n = a.length, s = c.nudge, sx = s ? s[0] : 0, sy = s ? s[1] : 0; if (n === 2) return draw.call(this, h, a[0] + sx, a[1] + sy, c.width, c.height);
  if (n === 4) return draw.call(this, h, a[0] + sx * a[2] / c.width, a[1] + sy * a[3] / c.height, a[2], a[3]); const kx = a[6] / a[2], ky = a[7] / a[3];
  return draw.call(this, h, a[0] * 2, a[1] * 2, a[2] * 2, a[3] * 2, a[4] + sx * kx, a[5] + sy * ky, a[6], a[7]); }; }
// nudge: how far a picture has to move from where the old one was drawn, so that its feet stay on the same spot
// a fine canvas in, an old-size canvas out
function fine(hi, ax, ay) { const c = document.createElement('canvas'); c.width = Math.ceil(hi.width / 2); c.height = Math.ceil(hi.height / 2); const g = c.getContext('2d'); g.imageSmoothingEnabled = false; if (hi.width & 1 || hi.height & 1) { const q = document.createElement('canvas'); q.width = c.width * 2; q.height = c.height * 2; q.getContext('2d').drawImage(hi, 0, 0); hi = q; } g.drawImage(hi, 0, 0, c.width, c.height); c.hi = hi; c.ax = ax === undefined ? c.width >> 1 : ax; c.ay = ay === undefined ? c.height : ay; return c; }
const PAINTED = /^([acd]\/|p\/(candy|coral|daisy|dande|lilac|marig|rosy|sunny|tulip|violet|clover|lily|fern|spiral|thistle|aroid|penny|palmlet|moth|bee|blue|brown|ball|drone|dstation))/; // small painted things: the light of the world only touches their edge (see shapeOf in 10j-light.js)
function two(k) { if (twoCut[k]) return twoCut[k]; if (!hasTwo(k)) return null; const [s, x, y, w, h, ax, ay] = TWOA.m[k], q = document.createElement('canvas'); q.width = w + (w & 1); q.height = h + (h & 1); q.getContext('2d').drawImage(twoImg[s], x, y, w, h, 0, 0, w, h); const c = fine(q, ax / 2, ay / 2); c.two = k; if (PAINTED.test(k)) c.body = 1; return twoCut[k] = c; }

// the same picture, standing on a given spot: dx, dy say where the old code draws the corner, seen from the spot
const twoMade = {}; function twoAt(k, key, dx, dy) { const q = k + '|' + key; if (twoMade[q]) return twoMade[q]; const c = two(k); if (!c) return null; const o = document.createElement('canvas'); o.width = c.width; o.height = c.height; o.getContext('2d').drawImage(c.hi, 0, 0, c.width, c.height); Object.assign(o, { hi: c.hi, ax: c.ax, ay: c.ay, two: k, body: c.body, nudge: [dx - c.ax, dy(c.height) - c.ay] }); return twoMade[q] = o; }
const twoFoot = (k, lift = 0) => { const c = two(k); return c && twoAt(k, 'f' + lift, c.width / 2, h => h - 1 - lift); }; // drawn by the middle of its feet
// which tile of a house has the door, where it is not the fourth
// how wide each building really is, in tiles, and which tile its door is on. A map keeps its doors where they were: the walls move, not the way in
const WIDE2 = { store: [9, 4], clinic: [9, 3], museum: [9, 4], cafe: [9, 3], smith: [9, 5], carpenter: [9, 2], bakery: [9, 4], dewi: [9, 4], hall: [9, 4], fishshop: [9, 5], home: [9, 5], cabin: [9, 4], home1: [9, 4], home2: [9, 1], home3: [9, 2], home4: [9, 4], home5: [9, 4], home6: [9, 6], home7: [9, 4], home9: [9, 4], oldhouse: [9, 5], hut: [7, 3], container: [10, 7], boathouse: [10, 5], glass: [9, 4], boat: [8, 0], rowboat: [4, 0], pen: [6, 0] };
const wide2 = o => { const k = o.k === 'home' && !(S && S.houseLv > 1) ? 'cabin' : String(o.k).replace(/^pen\d$/, 'pen'), w = twoOn && WIDE2[k]; return !w || o.w >= w[0] ? o : o.door === undefined ? { ...o, x: o.x - (w[0] - o.w >> 1), w: w[0] } : { ...o, x: o.x + o.door - w[1], w: w[0], door: w[1] }; };
const DOOR2 = { clinic: 2, cafe: 2, smith: 4, carpenter: 2, home2: 1, home3: 1, home6: 4, oldhouse: 4, fishshop: 4, boathouse: 3 };
