// ---------- when the ground changes under your things: a new street, a new house or a new version of a map. What you put down is carried to the nearest open spot, with everything in it ----------
const YOURS = new Set(['p', 'px', 'd', 'ftree']);
function settle(id) { // returns how many things were carried
  const Q = S.maps[id]; if (!Q || !MAPDEFS[id]) return 0; const m = getMap(id); if (m.indoor || m.room || m.dun) return 0; const O = Q.objs, So = Q.soil || {}, farm = id === 'farm'; let n = 0;
  const shut = (x, y) => m.solidSet.has(K(x, y)) || SOLIDG.has(m.at(x, y)) || farm && !!farmBld(x, y);
  const free = (x, y) => x > 1 && y > 1 && x < m.w - 2 && y < m.h - 2 && !O[K(x, y)] && !So[K(x, y)] && !shut(x, y) && TILLABLE.has(m.at(x, y)) && !(farm && (lotAt(x, y) || mystTile(x, y))) && !m.exits.some(e => x >= e.x - 1 && x <= e.x + e.w && y >= e.y - 1 && y <= e.y + e.h);
  const near = (x, y, sz) => { for (let r = 1; r < 60; r++) for (let b = -r; b <= r; b++) for (let a = -r; a <= r; a++) if (Math.max(Math.abs(a), Math.abs(b)) === r && tilesOf(x + a, y + b, sz).every(q => free(...q)) && reachable(m, x + a, y + b)) return [x + a, y + b]; return null; };
  for (const k of Object.keys(O)) {
    const o = O[k]; if (!o || o.t === 'px' || !YOURS.has(o.t) || o.t === 'p' && !ITEMS[o.id] || o.t === 'd' && !WARES[o.id]) continue; const [x, y] = unK(k), sz = o.t === 'ftree' ? [1, 1] : spanOf(o); if (!tilesOf(x, y, sz).some(q => shut(...q))) continue;
    if (o.t === 'ftree') delete O[k]; else clearSpan(O, x, y); const at = near(x, y, sz) || [x, y]; if (o.t === 'ftree') O[K(...at)] = o; else setSpan(O, ...at, o); if (at[0] !== x || at[1] !== y) n++;
  }
  for (const k of Object.keys(So)) { const [x, y] = unK(k), q = So[k]; if (!shut(x, y) && TILLABLE.has(m.at(x, y))) continue; if (!q.c) { delete So[k]; continue; } const at = near(x, y, [1, 1]); if (at) { delete So[k]; So[K(...at)] = q; n++; } }
  return n;
}
{ const plain = enterMap; enterMap = function (id, x, y, d) { const n = settle(id); plain(id, x, y, d); if (n) toast('Some of your things stood in the way here. They were carried to open ground close by.', 'wood'); }; }
