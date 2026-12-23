// ---------- painting the next place before you get there. The first painting of a place takes a phone over a second, so it is done in slices of a few thousandths of a second: mostly while you sleep or sail, a little while you walk ----------
const warmQ = []; let warmJob = null, warmed = 0;
function warm(id) { if (!MAPDEFS[id] || warmQ.includes(id) || warmJob && warmJob.id === id) return; warmQ.push(id); }
const warmRound = id => { const m = getMap(id); for (const e of m.exits) if (e.to && MAPDEFS[e.to] && mapOpen(e.to)) warm(e.to); };
function warmTick(ms) {
  const end = performance.now() + ms; while (performance.now() < end) {
    if (!warmJob) { const id = warmQ.shift(); if (!id) return; const m = getMap(id), key = groundKey(m); if (!key || gcache[key]) continue; warmJob = { id, key, go: groundSteps(m) }; return; } // building the map itself was enough for one frame
    if (gcache[warmJob.key]) { warmJob = null; continue; } if (warmJob.go.next().done) { warmJob = null; warmed++; } }
}
{ const plain = cutTick; cutTick = dt => { plain(dt); if (!S || !MAP) return; try { warmTick(nightfall && nightfall.page ? 12 : voyage ? 7 : uiOpen ? 5 : dt > .024 ? 0 : 2); } catch (e) { warmJob = null; warmQ.length = 0; console.warn('warm', e); } }; }
{ const plain = enterMap; enterMap = (...a) => { plain(...a); warmQ.length = 0; if (!MAP.dun && !MAP.room && !MAP.dev && MAPDEFS[MAP.id]) warmRound(MAP.id); }; }
{ const plain = setSail; setSail = to => { warmQ.length = 0; const id = Array.isArray(to) ? to[0] : to; warm(id); return plain(to); }; }
{ const plain = nightShow; nightShow = (...a) => { warmQ.length = 0; if (warmJob && !warmJob.key.includes(SEASONS[S.season])) warmJob = null; warm('farm'); warmRound('farm'); return plain(...a); }; } // a new season means new grass everywhere, painted overnight
