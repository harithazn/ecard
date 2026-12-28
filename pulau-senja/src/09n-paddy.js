// ---- Paddy planting. Rice, taro, lotus and water chestnut like to stand in water.
// Water comes out of open water (or a working fish pond) only into soil that holds such a plant, and from there into the next one beside it, however long
// the row is. Empty soil and other crops stop it, so a pond keeps its shape until the right seeds are in the ground. A plant in water needs no watering
// and is ripe sooner. On dry ground it still grows, watered by hand, in the days its packet says.
const WETCROP = new Set(['rice', 'black_rice', 'red_rice', 'taro', 'lotus_root', 'pink_lotus', 'water_chestnut']), WETGROW = .34;
const wetDays = c => Math.ceil(c.days / (1 + WETGROW));
function pondTiles(id) { const R = new Set(); if (id === 'farm') for (const b of S.blds) if (b.k === 'pond') { const B = BUILDS.pond; for (let y = b.y; y > b.y - B.d; y--) for (let x = b.x; x < b.x + B.w; x++) R.add(K(x, y)); } return R; }
// wet: the water plants that stand in water. next: empty squares where one would stand in water if it were planted now
function paddyOf(id, all) {
  const So = S.maps[id].soil, wet = new Set(), next = new Set(), keys = Object.keys(So), out = { wet, next, open: null }, thirsty = k => So[k] && WETCROP.has(So[k].c);
  if (underRoof(id) || !all && !keys.some(thirsty)) return out;
  const m = getMap(id), pond = pondTiles(id), open = out.open = (x, y) => m.at(x, y) === G.WATER || pond.has(K(x, y)), L = [], meet = k => { if (thirsty(k)) { if (!wet.has(k)) { wet.add(k); L.push(k); } } else if (!So[k].c) next.add(k); };
  for (const k of keys) { const [x, y] = unK(k); if (DV.some(([a, b]) => open(x + a, y + b))) meet(k); }
  while (L.length) { const [x, y] = unK(L.pop()); for (const [a, b] of DV) { const q = K(x + a, y + b); if (So[q]) meet(q); } }
  return out;
}
// what the player sees on this map: worked out again a few times a second, so that a new plant stands in water at once
let padMap = null, padT = 0, padHere = null; const wetSeed = () => { const it = heldItem(); return it && it.grows && WETCROP.has(it.grows) ? it.grows : ''; };
function paddyHere() {
  if (padMap === MAP.id && padHere && Math.abs(clock - padT) < .3) return padHere; padMap = MAP.id; padT = clock; const So = soil(); padHere = paddyOf(MAP.id, !!wetSeed()); for (const k of padHere.wet) if (!So[k].w) So[k].w = 1; return padHere;
}
{ const plain = plant; plant = (x, y, sown) => { const ok = plain(x, y, sown), s = ok && soil()[K(x, y)]; if (s && WETCROP.has(s.c)) { padHere = null; const c = CROPS[s.c], inIt = paddyHere().wet.has(K(x, y)), bit = inIt ? 1 : 2; if (!((S.padSaid || 0) & bit)) { S.padSaid = (S.padSaid || 0) | bit; toast(inIt ? `${c.n} stands in water here: no watering, ripe in ${wetDays(c)} days.` : `${c.n} on dry ground: ${c.days} days, water it daily. Beside a pond, or beside plants that stand in water: ${wetDays(c)} days, no watering.`, c.id); } } return ok; }; }
// ---- the picture: shallow water over mud, inside a low rim of earth. mask: which of the eight squares round it hold water too, in the order of soilMask
const PADNEAR = [[0, -1], [1, 0], [0, 1], [-1, 0], [1, -1], [1, 1], [-1, 1], [-1, -1]];
const padSprite = (mask, v, n) => spr('paddy' + mask + '/' + v + '/' + n, () => {
  const p = new Px(16, 16), up = mask & 1, rt = mask & 2, dn = mask & 4, lf = mask & 8, RIM = 2.2, RAD = 6, wob = (t, k) => Math.sin(clamp(t, 0, 16) / 16 * Math.PI) * (Math.sin(t * .8 + v * 2.3 + k * 1.9) * .9 + (hash2(t / 2 | 0, v + k * 5, 9) - .5) * 1.2);
  const depth = (x, y) => { const X = x + .5, Y = y + .5, L = X - RIM + wob(Y, 1), Q = 16 - X - RIM + wob(Y, 2), U = Y - RIM + wob(X, 3), D = 16 - Y - RIM + wob(X, 4), round = (a, b) => a < RAD && b < RAD ? RAD - Math.hypot(RAD - a, RAD - b) : Math.min(a, b); let d = 9; if (!lf) d = Math.min(d, L); if (!rt) d = Math.min(d, Q); if (!up) d = Math.min(d, U); if (!dn) d = Math.min(d, D);
    if (!lf && !up) d = Math.min(d, round(L, U)); if (!rt && !up) d = Math.min(d, round(Q, U)); if (!lf && !dn) d = Math.min(d, round(L, D)); if (!rt && !dn) d = Math.min(d, round(Q, D)); for (const [a, b, m, X0, Y0] of [[up, rt, 16, 16, 0], [dn, rt, 32, 16, 16], [dn, lf, 64, 0, 16], [up, lf, 128, 0, 0]]) if (a && b && !(mask & m)) d = Math.min(d, Math.hypot(X - X0, Y - Y0) - RIM); return d; };
  for (let y = 0; y < 16; y++) for (let x = 0; x < 16; x++) { const d = depth(x, y); if (d <= -1.2) continue; if (d <= 0) { p.set(x, y, tone('8a5632', depth(x, y + 1) > 0 ? .9 : depth(x, y - 1) > 0 ? -.4 : .3)); continue; } const n2 = vnoise(x / 4 + v * 3, y / 3, 12); p.set(x, y, d < 1.1 && depth(x, y - 1) <= 0 ? '2f6474' : d < 1.1 ? '3f8796' : n2 > .66 ? '5fb2bc' : n2 < .3 ? '45909c' : '52a2ae'); }
  const R = mulberry(v * 7 + 3); for (let i = 0; i < 3; i++) { const x = 2 + R() * 11 | 0, y = 3 + i * 4 + R() * 2 | 0, w = [3, 4, 3, 1][(n + i) % 4]; for (let k = 0; k < w; k++) if (depth(x + k, y) > 1.2) p.set(x + k, y, k === 1 ? 'd8f6f4' : 'a4dfe2'); }
  return p.canvas();
});
function drawPaddy(g, x, y, px, py, h) {
  const A = paddyHere(), k = K(x, y); if (!A.open) return; const n = stillLife() ? 1 : (clock * 1.6 + h * 4 | 0) % 4;
  if (A.wet.has(k)) { const mask = PADNEAR.reduce((m, [a, b], i) => m | (A.wet.has(K(x + a, y + b)) || A.open(x + a, y + b) ? 1 << i : 0), 0); g.drawImage(padSprite(mask, h * 5 | 0, n), px, py); return; }
  if (A.next.has(k) && wetSeed()) { g.fillStyle = '#9fe0ea'; for (let i = 0; i < 3; i++) { const w = [2, 4, 5, 3][(n + i) % 4]; g.fillRect(px + 3 + (i * 5 + (h * 7 | 0)) % 7, py + 3 + i * 4, w, 1); } } // seeds in hand: the ripples show where they would stand in water
}
// one sentence for the item page and the wiki
const wetText = c => WETCROP.has(c.id) ? `Likes to stand in water. Beside a pond, or in a row of water plants that starts at the pond: ripe in ${wetDays(c)} days, no watering. On dry ground: ${c.days} days, water it daily.` : '';
