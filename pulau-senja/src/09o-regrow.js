// ---------- the farm grows back where you leave it alone: grass first, saplings a week later ----------
const LEFTALONE = { grass: 5, tree: 12 }, REGROW = { grass: [8, 160], tree: [2, 110] }; // nights a square must be left alone; how many a night and how many there may be
const NATURE = new Set(['tree', 'sap', 'stump', 'bush', 'weed', 'twig', 'rock', 'dead', 'scrap', 'big', 'bigp', 'forage', 'dig', 'spark']);
// Work on one square wakes the whole patch of four by four around it, so land you have just cleared stays clear between the old stumps too.
const patchOf = k => { const [x, y] = unK(k); return (y >> 2) * 64 + (x >> 2); }, restFrom = k => { (S.bare = S.bare || {})[patchOf(k)] = S.days; }, rested = (k, n) => { const d = S.bare && S.bare[patchOf(k)]; return d === undefined || !S.bare || S.days - d >= n; };
{ const plain = hitObj; hitObj = (x, y, tool, pow) => { const F = MAP.id === 'farm' && S.maps.farm.objs, k = K(x, y), was = F && F[k], r = plain(x, y, tool, pow); if (was && F[k] !== was) restFrom(k); return r; }; }
// how far every square is from the nearest thing that is yours: a crop, tilled soil, a building, a fence, a path, anything you put down. 0 to 3, 9 is further
function farmReach(m) {
  const W = m.w, D = new Uint8Array(W * m.h).fill(9), mark = (x, y) => { for (let b = -3; b <= 3; b++) for (let a = -3; a <= 3; a++) { const X = x + a, Y = y + b; if (X < 0 || Y < 0 || X >= W || Y >= m.h) continue; const d = Math.max(Math.abs(a), Math.abs(b)), i = Y * W + X; if (d < D[i]) D[i] = d; } }, F = S.maps.farm;
  for (const k in F.soil) mark(...unK(k)); for (const k in F.objs) if (!NATURE.has(F.objs[k].t)) mark(...unK(k)); const box = (x, y, w, d) => { for (let i = 0; i < w; i++) for (let j = 0; j < d + 2; j++) mark(x + i, y - d + 1 + j); };
  for (const b of S.blds) box(b.x, b.y, BUILDS[b.k].w, BUILDS[b.k].d); for (const b of m.blds) box(b.x, b.y, b.w, b.d); return D;
}
const farmRoad = (m, x, y) => m.at(x, y) === G.DIRT && (Math.abs(x - 35) < 2 || y > 23 && y < 27 && x > 35), farmYard = (x, y) => x > 7 && x < 34 && y > 11 && y < 19 || dist(x, y, 12, 13) < 6;
function regrowFarm() {
  const m = getMap('farm'), O = objsOf('farm'), D = farmReach(m), n = t => Object.values(O).filter(o => o.t === t).length, wet = S.weather === 'rain' || S.weather === 'storm' ? 1.5 : 1, open = (x, y) => TILLABLE.has(m.at(x, y)) && !farmRoad(m, x, y), out = { grass: 0, tree: 0 };
  for (const k in S.bare || {}) if (S.days - S.bare[k] >= LEFTALONE.tree) delete S.bare[k];
  if (n('weed') < REGROW.grass[1]) out.grass = scatter('farm', Math.round(REGROW.grass[0] * wet), (x, y) => open(x, y) && D[y * m.w + x] > 1 && rested(K(x, y), LEFTALONE.grass) ? { t: 'weed', v: ri(0, 5) } : null);
  if (n('tree') + n('sap') < REGROW.tree[1]) out.tree = scatter('farm', Math.round(REGROW.tree[0] * wet), (x, y) => { if (!open(x, y) || farmYard(x, y) || D[y * m.w + x] < 9 || !rested(K(x, y), LEFTALONE.tree) || nearDoor(m, x, y) || inYard(m, x, y)) return null; for (let a = -1; a < 2; a++) for (let b = -1; b < 2; b++) if (['tree', 'sap', 'stump'].includes((O[K(x + a, y + b)] || {}).t)) return null; return { t: 'sap', k: pick(TREEK.farm), g: 0 }; });
  return out;
}
{ const plain = dailySpawn; dailySpawn = (id, mul = 1) => { plain(id, mul); if (id === 'farm' && mul === 1) grewLast = regrowFarm(); }; }
let grewLast = null;
