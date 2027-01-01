// ---------- two moments that stop the clock: a fish on the line, and a bag with no room ----------
// Both can open while the player is still holding the action button, so their buttons sleep for a blink
function calmPanel(o) { const w = panel(o), b = [...w.querySelectorAll('button')]; b.forEach(x => { x.disabled = true; }); w.tabIndex = -1; w.focus({ preventScroll: true }); setTimeout(() => { if (!w.isConnected) return; b.forEach(x => { x.disabled = false; }); const m = w.querySelector('footer .main'); if (m) m.focus({ preventScroll: true }); }, 650); return w; }
function showCatch(id, n, q, first, more = []) {
  const it = ITEMS[id], all = Object.keys(FISH), had = all.filter(f => S.found[f]).length, times = S.stats['got_' + id] || n, leg = FISH[id].legend;
  later(() => { sfx(first || leg ? 'secret' : 'catch'); calmPanel({ title: leg ? 'A legend, landed!' : first ? 'A new fish!' : 'You caught it!', cls: 'small catch' + (leg ? ' leg' : ''), body: [
    h('div', { class: 'prize' }, ico(id, 168)), h('h3', null, it.n + (n > 1 ? ` x${n}` : '')), q ? h('p', { class: 'grade' }, `${QN[q]} quality`) : null, h('p', null, it.d),
    h('p', { class: 'mut' }, first ? `Your first one. ${had} of ${all.length} fish found.` : `Caught ${times === 1 ? 'once' : times + ' times'}. ${had} of ${all.length} fish found.`), ...more.map(t => h('p', { class: 'grade' }, t)),
  ], foot: btn('Wonderful', () => closeUI(), 'main') }); });
}
// ---- no room: the player says what stays behind. Nothing is ever lost by closing the window
const dear = it => !!(it.noSell || it.cat === 'fixture'); // there is only one of these, and a cave keeps nothing
const leaveDay = {}, OFTEN = new Set(['crop', 'forage', 'flower', 'fruit', 'material', 'bug']);
function spill(id, n, q = 0) {
  if (OFTEN.has(ITEMS[id].cat) && leaveDay[id] === S.days) { layDown(id, n, q); return; }
  const L = S.over = S.over || [], o = L.find(o => o.id === id && o.q === q); if (o) o.n += n; else L.push({ id, n, q }); if (L.length === 1 && !o) later(openSpill);
}
function layDown(id, n, q) { const a = drops.length; dropItem(P.x, P.y, id, n, q); for (const d of drops.slice(a)) d.shy = 1; }
function openSpill() {
  const L = S.over || [], o = L[0]; if (!o) return; const left = addTo(S.inv, o.id, o.n, o.q); hudDirty = 1; if (!left) { L.shift(); if (L.length) later(openSpill); return; } o.n = left;
  let done = 0; const next = () => { L.shift(); hudDirty = 1; closeUI(1); if (L.length) later(openSpill); }, leave = () => { if (done) return; done = 1; if (OFTEN.has(ITEMS[o.id].cat)) leaveDay[o.id] = S.days; layDown(o.id, o.n, o.q); sfx('place_soft'); next(); };
  const swap = i => { const s = S.inv[i]; if (done || !s) return; done = 1; S.inv[i] = null; const r = addTo(S.inv, o.id, o.n, o.q); layDown(s.id, s.n, s.q || 0); if (r) layDown(o.id, r, o.q); sfx('place_soft'); next(); };
  const w = calmPanel({ title: 'Your bag is full', cls: 'spill', onclose: leave, body: [
    h('div', { class: 'gotrow' }, ico(o.id, 64), h('div', null, h('h3', null, `${ITEMS[o.id].n}${o.n > 1 ? ` x${o.n}` : ''}`), h('p', null, 'There is no room for this. Tap something in your bag to put it down instead.'))),
    h('div', { class: 'grid' }, S.inv.map((s, i) => slotBtn(s, { k: 'sp' + i, dim: s && ITEMS[s.id].cat === 'tool', on: () => { if (!S.inv[i]) return; if (ITEMS[S.inv[i].id].cat === 'tool') { toast('You need your tools.', S.inv[i].id); return; } if (MAP.dun && dear(ITEMS[S.inv[i].id])) { toast('Too precious to leave in a cave.', S.inv[i].id); sfx('no'); return; } swap(i); } }))),
    h('p', { class: 'mut' }, MAP.dun ? 'What you leave in a cave is gone when you go to another floor.' : 'What you put down stays there until the next morning.'),
  ], foot: btn(`Leave the ${ITEMS[o.id].n}`, leave, 'main') }); return w;
}
