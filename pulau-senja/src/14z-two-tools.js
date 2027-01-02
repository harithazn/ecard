// ---------- Banana Creek 2: what the tools have learned. The words are in 03z-two-tools.js ----------
const lvOf = it => it && it.tool ? it.tier : 0, TOOLRUN = [0, 2, 5, 11, 24], toolLater = [], treeFalls = []; let furrowAt = -9, furrowKey = '', furrowIt = null, rockRings = [], ringAt = -99, treesLeft = 0, rodOut = null, fedAt = -9, sownAt = -9;
const soonDo = (t, fn, m = MAP) => toolLater.push({ t, fn, m });
// ---- hold it down and walk: the hoe pulls a furrow, the sickle cuts
const WALKS = { hoe: 1, sickle: 2 }, sideTiles = (tx, ty) => { const [dx, dy] = DV[P.dir]; return [[tx, ty], [tx + (dy ? 1 : 0), ty + (dx ? 1 : 0)], [tx - (dy ? 1 : 0), ty - (dx ? 1 : 0)]]; };
function furrow(it) {
  if (S.energy <= -20 && !S.cheat.energy) return; const [tx, ty] = target(), k = K(tx, ty) + MAP.id; furrowIt = it; if (k === furrowKey && clock - furrowAt < .6) return;
  const L = it.tool === 'sickle' || lvOf(it) > 2 ? sideTiles(tx, ty) : [[tx, ty]]; furrowKey = k; hitTier = lvOf(it);
  if (it.tool === 'sickle') { if (reap(it, L)) { furrowAt = clock; sfx('cut'); } return; } const W = L.filter(([x, y]) => canTill(x, y) && !soil()[K(x, y)] || (objs()[K(x, y)] || {}).t === 'weed' && lvOf(it) > 1); if (!W.length) return; furrowAt = clock; doHoe(it, W);
}
{ const plain = primary; primary = first => {
  const it = heldItem(); if (S && S.two && it && it.tool && !uiOpen && !warping && !fishing && !(P.swing > 0) && !P.ride) {
    if (WALKS[it.tool] <= lvOf(it) && (input.mx || input.my) && MAP.id && (it.tool === 'sickle' || MAP.farm || MAP.id === 'farm')) { if (!first || !wrongTool(...target())) { furrow(it); return; } }
    if (it.tool === 'sickle' && !(actCd > 0) && isRipe(soil()[K(...target())])) { const [x, y] = target(); swingBlow(it, () => useTool(it, x, y, first)); return; }
  } return plain(first); }; }
{ const plain = wrongTool; wrongTool = (x, y) => { const it = heldItem(); if (it && it.tool === 'hoe' && lvOf(it) > 1 && (MAP.farm || MAP.id === 'farm') && (objs()[K(x, y)] || {}).t === 'weed') return null; return plain(x, y); }; }
{ const plain = tapWork; tapWork = (x, y) => { const it = heldItem(), o = objs()[K(x, y)] || {}; if (it && it.tool === 'hoe' && lvOf(it) > 1 && MAP.id === 'farm' && o.t === 'weed') return {}; if (it && it.tool === 'can' && lvOf(it) > 2 && o.t === 'ftree' && !(o.fr > 0) && o.drank !== S.days) return {}; return plain(x, y); }; }
// ---- the hoe
{ const plain = doHoe; doHoe = (it, tiles) => {
  const lv = lvOf(it), O = objs(), So = soil(), farm = MAP.farm || MAP.id === 'farm', green = [], bare = tiles.filter(([x, y]) => !So[K(x, y)]);
  if (lv > 1 && farm) for (const [x, y] of tiles) { const k = K(x, y); if ((O[k] || {}).t === 'weed' && TILLABLE.has(MAP.at(x, y))) { delete O[k]; green.push(k); fx.burst(x * T + 8, y * T + 8, ['#6b4', '#8d6', '#4a7a30'], 6); } }
  const r = plain(it, tiles); for (const k of green) if (So[k] && !So[k].f) { So[k].f = 'basic_fertilizer'; const [x, y] = unK(k); if (clock - fedAt > 2.5 || clock < fedAt) { fedAt = clock; fx.text(x * T + 8, y * T - 8, 'The soil is fed', '#b8e07a'); } }
  if (lv > 3 && farm) { const at = S.inv.findIndex(s => s && s.id === it.id), s = at >= 0 && at < 11 && S.inv[at + 1], q = s && ITEMS[s.id]; if (q && q.grows) { const was = S.sel; S.sel = at + 1; try { for (const [x, y] of bare) { const h = S.inv[at + 1]; if (!h || h.id !== q.id || !So[K(x, y)] || So[K(x, y)].c || !inSeason(CROPS[q.grows])) break; plant(x, y, 1); } } finally { S.sel = was; } } }
  return r; }; }
// ---- the can: the water finds its own way
function runOn(it, x, y, n) {
  const So = soil(), seen = new Set([K(x, y)]), Q = [[x, y, 0]], got = []; while (Q.length && got.length < n) { const [a, b, d] = Q.shift(); for (const [p, q] of DV) { const X = a + p, Y = b + q, k = K(X, Y), s = So[k]; if (!s || seen.has(k) || d > 13) continue; seen.add(k); Q.push([X, Y, d + 1]); if (!s.w && got.length < n) got.push([X, Y, d + 1, s]); } }
  for (const [X, Y, d, s] of got) { if (S.water <= 0) break; S.water--; soonDo(d * .07, on => { s.w = 1; if (on) { fx.water(X * T + 8, Y * T + 8); moonDrop(it, s, X, Y); } }); } return got.length;
}
function moonDrop(it, s, x, y) { if (lvOf(it) < 4 || !(S.time >= 1110) || !s.c || isRipe(s) || s.mn === S.days) return; const M = S.two.moonW || (S.two.moonW = { d: 0, n: 0 }); if (M.d !== S.days) { M.d = S.days; M.n = 0; } if (M.n >= 12) return; M.n++; s.mn = S.days; s.g = Math.min(CROPS[s.c].days, s.g + 1); fx.burst(x * T + 8, y * T + 4, ['#dff0ff', '#9ac8ff', '#fff'], 7); if (M.n === 1) sfx('wild_chime'); }
{ const plain = doCan; doCan = (it, tiles) => {
  const lv = lvOf(it), [x, y] = tiles[0], o = objs()[K(x, y)], s = soil()[K(x, y)];
  if (o && o.t === 'ftree' && lv > 2) { if (S.water <= 0) return plain(it, tiles); fx.water(x * T + 8, y * T + 8); sfx('water'); if (o.drank === S.days) { toast('It has had enough for today.', it.id); return 1; } o.drank = S.days; S.water--; hudDirty = 1; useEnergy(1); const t = TREES[o.id]; if (o.g < 20) { o.g++; fx.text(x * T + 8, y * T - 20, 'It grows', '#b8e07a'); } else if (t && t.seas.includes(SCODE[S.season]) && (o.fr || 0) < 3) { o.fr = (o.fr || 0) + 1; fx.text(x * T + 8, y * T - 20, '+1 fruit', '#ffd75a'); } return 1; }
  const r = plain(it, tiles); if (r && s) { moonDrop(it, s, x, y); if (lv && S.water > 0) runOn(it, x, y, TOOLRUN[lv] || 0); } return r; }; }
TWOTICKS.push(() => { const c = bestTool('can'); if (c && c.tier > 1 && outdoor() && /rain|storm/.test(S.weather) && S.water < canMax(c.tier)) { S.water = Math.min(canMax(c.tier), S.water + 2); hudDirty = 1; } return false; });
TWODAWN.push(() => { const c = bestTool('can'); if (c && c.tier > 1 && /rain|storm/.test(S.weather)) S.water = canMax(c.tier); });
// ---- the axe and the pickaxe: what happens after the blow
{ const plain = hitObj; hitObj = (x, y, tool, pow) => {
  const O = objs(), k = K(x, y), o = O[k], was = o && o.t, lv = hitTier; if (!S || !S.two || was !== 'tree' && was !== 'rock') return plain(x, y, tool, pow);
  const r = plain(x, y, tool, pow); if (was === 'rock' && tool === 'pick' && lv > 1) knock(); if (!r || O[k] === o) return r;
  if (was === 'tree' && tool === 'axe') felled(x, y, o, lv); if (was === 'rock' && tool === 'pick' && !bounced) cracked(x, y, o, lv); return r; }; }
function felled(x, y, o, lv) {
  const O = objs(), k = K(x, y), [dx, dy] = DV[P.dir], left = treesLeft || (lv > 2 ? 4 : 0); treeFalls.push({ x, y, o: { ...o }, dir: P.dir, t: 0, m: MAP });
  if (lv > 1 && O[k] && O[k].t === 'stump') hitObj(x, y, 'axe', 99);
  if (lv > 3) (S.two.again = S.two.again || []).push({ m: MAP.id, k, d: S.days + 3, o: { t: 'tree', k: o.k, v: o.v, hard: o.hard, hp: o.k === 'jungle' ? 16 : 10 } });
  if (left > 1 || lv > 2 && !treesLeft) { let b = null, bd = 99; for (let f = 1; f <= 4; f++) for (const s of [0, 1, -1]) { const X = x + dx * f + (dy ? s : 0), Y = y + dy * f + (dx ? s : 0), q = O[K(X, Y)]; if (q && q.t === 'tree' && f + Math.abs(s) * .5 < bd) { b = [X, Y]; bd = f + Math.abs(s) * .5; } } if (b) soonDo(.42, on => { if (!on || (objs()[K(...b)] || {}).t !== 'tree') return; const h = hitTier; hitTier = Math.max(lv, 1); treesLeft = left - 1; try { hitObj(...b, 'axe', 999); } finally { treesLeft = 0; hitTier = h; } }); }
}
TWODAWN.push(() => { const A = S.two.again; if (!A || !A.length) return; S.two.again = A.filter(q => { if (S.days < q.d) return true; const m = S.maps[q.m], t = m && m.objs[q.k]; if (m && (!t || ['sap', 'stump', 'weed', 'twig'].includes(t.t)) && !(m.soil || {})[q.k] && !(q.m === 'farm' && farmBld(...unK(q.k)))) m.objs[q.k] = q.o; return false; }); });
const goodRock = (o, k) => o && o.t === 'rock' && (o.ore || o.gem || MAP.dun && k === MAP.ladderRock);
function knock() { if (clock - ringAt < 3.4 && clock >= ringAt) return; ringAt = clock; const [px, py] = tileP(), O = objs(); rockRings = []; for (let a = -9; a <= 9; a++) for (let b = -7; b <= 7; b++) { const k = K(px + a, py + b); if (goodRock(O[k], k) && Math.hypot(a, b) < 9) rockRings.push({ x: px + a, y: py + b, k, d: Math.hypot(a, b) * .06, way: MAP.dun && k === MAP.ladderRock ? 1 : 0, m: MAP }); } if (rockRings.length) soonDo(.15, () => sfx(rockRings.some(r => r.way) ? 'wild_chime' : 'wild_crystal')); }
function cracked(x, y, o, lv) {
  const O = objs(), [dx, dy] = DV[P.dir], brk = (a, b, t) => soonDo(t, on => { const q = objs()[K(a, b)]; if (on && q && q.t === 'rock') { fx.burst(a * T + 8, b * T + 8, ['#fff', '#ddd'], 3); breakRock(a, b, q); } }), fit = q => q && q.t === 'rock' && needTier(q) <= lv;
  if (lv > 3 && o.ore) { const seen = new Set([K(x, y)]), Q = [[x, y, 0]]; let n = 0; while (Q.length && n < 14) { const [a, b, d] = Q.shift(); for (let p = -1; p < 2; p++) for (let q = -1; q < 2; q++) { const X = a + p, Y = b + q, k = K(X, Y), r = O[k]; if (seen.has(k) || !r || r.t !== 'rock' || r.ore !== o.ore) continue; seen.add(k); n++; Q.push([X, Y, d + 1]); brk(X, Y, .09 * (d + 1)); } } }
  if (lv > 2) for (let i = 1; i <= 3; i++) { const X = x + dx * i, Y = y + dy * i; if (!fit(O[K(X, Y)])) break; brk(X, Y, .1 * i); }
}
// ---- the sickle
function reap(it, L) {
  const lv = lvOf(it), So = soil(); let n = 0, w = 0; const cut = (x, y) => { const s = So[K(x, y)], id = s && s.c; if (!harvest(x, y)) return 0; const c = CROPS[id]; if (lv > 2 && c && !s.c && countInv(c.seed) && (inSeason(c) || domed(S.maps[MAP.id], x, y))) { takeFrom(S.inv, c.seed, 1); s.c = id; s.g = 0; if (clock - sownAt > 2.5 || clock < sownAt) { sownAt = clock; fx.text(x * T + 8, y * T - 8, 'Planted again', '#b8e07a'); } } return 1; };
  for (const [x, y] of L) { if ((objs()[K(x, y)] || {}).t === 'weed') { hitObj(x, y, 'sickle', 1); w++; n++; } const s = So[K(x, y)]; if (!isRipe(s)) continue; const near = lv > 3 ? ripeRound(x, y) : []; n += cut(x, y); near.forEach(([a, b, d]) => soonDo(d * .05, on => { if (on && isRipe(soil()[K(a, b)])) cut(a, b); })); }
  if (w && lv) { const H = S.two.hay = (S.two.hay || 0) + w; if (H >= 4) { S.two.hay = H % 4; const f = H / 4 | 0; S.feed = (S.feed || 0) + f; fx.text(P.x, P.y - 34, `+${f} feed`, '#e8d070'); } } return n;
}
function ripeRound(x, y) { const So = soil(), seen = new Set([K(x, y)]), Q = [[x, y, 0]], out = []; while (Q.length && out.length < 60) { const [a, b, d] = Q.shift(); for (const [p, q] of DV) { const X = a + p, Y = b + q, k = K(X, Y); if (seen.has(k) || !isRipe(So[k])) continue; seen.add(k); out.push([X, Y, d + 1]); Q.push([X, Y, d + 1]); } } return out; }
{ const plain = useTool; useTool = (tool, tx, ty, first) => { if (tool.tool !== 'sickle' || !S.two) return plain(tool, tx, ty, first); if (S.energy <= -20 && !S.cheat.energy) return; hitTier = lvOf(tool); if (!landing) swing(tool, .3); const L = []; for (let a = -1; a <= 1; a++) for (let b = -1; b <= 1; b++) L.push([tx + a, ty + b]); if (!reap(tool, L)) sfx('swish'); }; }
// ---- the rod
{ const plain = castRod; castRod = (tool, pull) => { rodOut = tool; return plain(tool, pull); }; }
{ const plain = pickFish; pickFish = bub => { let id = plain(bub); if (lvOf(rodOut) > 3) for (let i = 0; i < 9 && (!FISH[id] || S.found[id]); i++) { const q = plain(bub); if (FISH[q] && !S.found[q]) id = q; else if (!FISH[id]) id = q; } return id; }; }
{ const plain = caughtFish; caughtFish = (id, perfect, treasure) => { const tool = fishing && fishing.tool || rodOut; plain(id, perfect, treasure); if (lvOf(tool) > 2 && chance(.34)) { let q = null; for (let i = 0; i < 6 && !q; i++) { const p = pickFish(0); if (FISH[p] && !FISH[p].legend && p !== id) q = p; } if (q) { const over = give(q, 1, 0, 1); if (over > 0) spill(q, over, 0); toast(`Somebody was on the second hook too: ${ITEMS[q].n}.`, q); } } }; }
// ---- the first time that a better tool is in your hand, it says what is new about it
TWOTICKS.push(() => { const it = heldItem(); if (!it || !it.tool || !it.tier || uiOpen) return false; const K_ = S.two.knew = S.two.knew || {}; if (K_[it.id] || !TRICKS[it.tool] || !TRICKS[it.tool][it.tier]) return false; K_[it.id] = 1; toast(`New: ${TRICKS[it.tool][it.tier]}`, it.id); return false; });
{ const plain = waysOut; waysOut = id => { const W = plain(id), it = ITEMS[id]; if (!it.tool || !TRICKS[it.tool] || TRICKS[it.tool].length < 2) return W; const L = TRICKS[it.tool], i = W.findIndex(w => w[0] === 'Use it'), row = ['What it can do', L.slice(0, it.tier + 1), []]; if (i >= 0) W.splice(i, 1, row); else W.unshift(row); if (it.tier < 4) W.splice(1, 0, [`Next: ${METALS[it.tier + 1].toLowerCase()}`, L[it.tier + 1], [`${it.tool}_${it.tier + 1}`]]); return W; }; }
// ---- every frame: what is still running, falling or ringing
{ const plain = update; update = dt => { plain(dt); if (!toolLater.length || uiOpen || warping) return; const now = []; for (let i = toolLater.length - 1; i >= 0; i--) if ((toolLater[i].t -= dt) <= 0) now.unshift(toolLater.splice(i, 1)[0]); for (const q of now) q.fn(q.m === MAP); if (now.length) hudDirty = 1; }; }
festDraw.push((put, g) => {
  for (let i = treeFalls.length - 1; i >= 0; i--) { const f = treeFalls[i]; if (!f.at) f.at = clock; f.t = clock - f.at; if (f.m !== MAP || f.t > .62 || f.t < 0) { treeFalls.splice(i, 1); continue; }
    const c = standingPic(f.o), u = Math.min(1, f.t / .5), e = u * u, X = f.x * T + 8 - camX, Y = f.y * T + 14 - camY; put(f.y * T + 15, () => { g.save(); g.translate(X, Y); if (f.dir === 1 || f.dir === 2) g.rotate((f.dir === 2 ? 1 : -1) * e * 1.5); else g.scale(1, f.dir === 3 ? 1 - e * .8 : 1 - e * 1.7 || .01); g.globalAlpha = f.t > .5 ? 1 - (f.t - .5) / .12 : 1; g.drawImage(c, -treeX(c), -treeY(c)); g.restore(); g.globalAlpha = 1; }); }
  if (furrowIt && clock - furrowAt < .42 && (P.mv || clock - furrowAt < .12)) { const [dx, dy] = DV[P.dir], it = furrowIt, up = P.dir === 3; put(P.y + (up ? 3 : -1), () => { const c = ownIcon(it.id) || icon(it.id, 1), b = Math.sin(clock * 18) * .12; g.save(); g.translate(P.x - camX + dx * 11 + (dy ? 5 : 0), P.y - 9 - camY + dy * 7); g.rotate((P.dir === 1 ? -1 : 1) * (.9 + b)); if (P.dir === 1) g.scale(-1, 1); g.drawImage(c, -8, -8, 16, 16); g.restore(); }); }
});
// the rocks that answer are drawn after the dark, or nobody would see them in a cave
{ const plain = motionTop; motionTop = (g, dt) => { plain(g, dt); if (!rockRings.length) return; const u = clock - ringAt; if (u > 3 || u < 0) { rockRings = []; return; }
  for (const r of rockRings) { if (r.m !== MAP || u < r.d || !goodRock(objs()[r.k], r.k)) continue; const p = (u - r.d) % 1, x = r.x * T + 8 - camX, y = r.y * T + 5 - camY, q = r.way ? 3 : 2, R = 3 + p * 8; g.globalAlpha = Math.min(1, (1 - p) * 1.5); g.fillStyle = r.way ? '#ffd84a' : '#dff6ff'; for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1], [.7, .7], [-.7, .7], [.7, -.7], [-.7, -.7]]) g.fillRect(Math.round(x + a * R - q / 2), Math.round(y + b * R - q / 2), q, q); if (p < .4) { g.fillStyle = '#fff'; g.fillRect(Math.round(x) - 1, Math.round(y) - 3, 2, 6); g.fillRect(Math.round(x) - 3, Math.round(y) - 1, 6, 2); } g.globalAlpha = 1; } }; }
// ---- the Grafting Knife in the hand cuts a ripe plant. Without this the button would pick it, and there would be no way to get a cutting
{ const plain = interactInfo; interactInfo = () => { const it = heldItem(); if (!uiOpen && it && it.id === 'grafting_knife' && !S.cut) { const s = soil()[K(...target())], c = s && s.c && CROPS[s.c]; if (c && isRipe(s) && !c.req && c.kind !== 'X') return { label: 'Snip', p: 1, fn: () => useGadget(it) }; } return plain(); }; }
