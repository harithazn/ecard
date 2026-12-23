// ---------- the black on the maps: a place stays dark until somebody has walked there, and then only a comfortable circle around the path clears ----------
// Kept in the save as one short string for each place: one bit for every square of 2 by 2 tiles
const FOGR = 7.5, FOG64 = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_';
let fogOwner = null, fogBits = {}, fogV = 0, fogAt = '';
const fogSize = m => [Math.ceil(m.w / 2), Math.ceil(m.h / 2)], foggy = () => MAP && !MAP.indoor && !MAP.room && !MAP.dun && !MAP.dev && !!MAPNAMES[MAP.id] && !['house', 'greenhouse'].includes(MAP.id);
function fogOf(id) {
  if (fogOwner !== S) { fogOwner = S; fogBits = {}; fogAt = ''; fogV++; } if (fogBits[id]) return fogBits[id]; S.fog = S.fog || {}; const m = getMap(id), [w, h] = fogSize(m), n = w * h, b = fogBits[id] = new Uint8Array(n), s = S.fog[id];
  if (s) for (let i = 0; i < n; i++) b[i] = FOG64.indexOf(s[i / 6 | 0] || 'A') >> i % 6 & 1;
  else if (id === 'farm') { for (const q of S.blds) fogClear(id, q.x + 2, q.y); const M = S.maps.farm || { objs: {}, soil: {} }; for (const k in M.soil) fogClear(id, ...unK(k)); for (const k in M.objs) if (M.objs[k].t === 'p') fogClear(id, ...unK(k)); } // whoever built it has been there
  return b;
}
function fogClear(id, x, y, r = FOGR) {
  const b = fogOf(id), [w, h] = fogSize(getMap(id)); let hit = 0; for (let j = (y - r - 1) >> 1; j <= (y + r + 1) >> 1; j++) for (let i = (x - r - 1) >> 1; i <= (x + r + 1) >> 1; i++) if (i >= 0 && j >= 0 && i < w && j < h && !b[j * w + i] && dist(i * 2 + 1, j * 2 + 1, x + .5, y + .5) < r + (hash2(i, j, 17) - .5) * 1.6) { b[j * w + i] = 1; hit = 1; }
  if (hit) { fogV++; let s = ''; for (let i = 0; i < b.length; i += 6) { let v = 0; for (let k = 0; k < 6; k++) if (b[i + k]) v |= 1 << k; s += FOG64[v]; } S.fog[id] = s; } return hit;
}
const walked = (id, x, y) => { const m = getMap(id), [w, h] = fogSize(m); return !!fogOf(id)[clamp(y >> 1, 0, h - 1) * w + clamp(x >> 1, 0, w - 1)]; };
function fogShare(id) { const m = getMap(id), b = fogOf(id), [w, h] = fogSize(m); let n = 0, a = 0; for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { if (SOLIDG.has(m.at(Math.min(m.w - 1, i * 2 + 1), Math.min(m.h - 1, j * 2 + 1)))) continue; n++; a += b[j * w + i]; } return a === n ? 100 : Math.min(99, Math.floor(a / n * 100)); }
function fogWalk() { if (!playing || !S || !foggy()) return; const x = P.x / T | 0, y = (P.y - 2) / T | 0, k = MAP.id + (x >> 1) + ',' + (y >> 1); if (k === fogAt && fogOwner === S) return; fogClear(MAP.id, x, y); fogAt = k; }
{ const plain = update; update = dt => { plain(dt); fogWalk(); }; }
// paints the black over a picture of one place, z pixels to a tile, with a torn edge of uneven squares
function fogPaint(g, id, z) { const m = getMap(id), q = 2; for (let y = 0; y < m.h * z; y += q) for (let x = 0; x < m.w * z; x += q) { const X = x / z + (vnoise(x * .16, y * .16, 31) - .5) * 3, Y = y / z + (vnoise(x * .16, y * .16, 32) - .5) * 3; if (walked(id, X, Y)) continue; const rim = walked(id, X + 1.6, Y) || walked(id, X - 1.6, Y) || walked(id, X, Y + 1.6) || walked(id, X, Y - 1.6); g.fillStyle = rim && hash2(x, y, 5) > .45 ? '#33222c' : '#120c12'; g.fillRect(x, y, q, q); } }
