// ---------- roads that the great wind closed, and the days that shops keep. A farm from before the wind has every road open ----------
// Two kinds of closed road: one that opens when something has been done, and one that you mend with your own hands and materials
const ROADS = {
  mountain: { look: 'rocks', name: 'The mountain road', shut: 'Half the hillside is lying in the road. Miles will bring the crew to move it, once they have finished a first roof and remembered how.', want: 'Rebuild one place in the village', ok: () => rebuiltCount() >= 1, open: 'Miles\'s crew puts its shoulder to the biggest rock. It does not move. Benny leans on it to have a think, and off it goes down the hill.' },
  jungle: { look: 'tree', name: 'The forest path', shut: 'A great old tree has come down right across the path. It would take an axe and a whole morning. You have an axe. You will have a morning.', mats: 'wood*20,stone*10', open: 'You put a step on this side and a step on that side, so that people can climb over it. Old Moss has been sitting on it the whole time. "Very good," he says. "I would have gone round."' },
  mangrove: { look: 'boards', name: 'The boardwalk to the mangrove', shut: 'The boardwalk is gone for a good ten paces. The mud below is deep, warm and interested in your boots.', mats: 'wood*60,stone*20,plant_fiber*30', open: 'The new boards creak in all the right places. A small crab is the first across. It does not say thank you.' },
};
for (const k in ROADS) { const r = ROADS[k]; r.k = k; r.need = r.mats ? r.mats.split(',').map(q => { const [i, n] = q.split('*'); return [i, +n]; }) : []; }
const roads = () => S.town.roads || (S.town.roads = {}), roadGot = k => { const R = roads(); return R[k + '_got'] || (R[k + '_got'] = {}); };
const mapOpen = id => !ROADS[id] || !!S.town.old || !!roads()[id];
const roadLeft = k => ROADS[k].need.map(([i, n]) => [i, n - (roadGot(k)[i] || 0)]).filter(q => q[1] > 0), roadReady = k => { const r = ROADS[k]; return (!r.ok || r.ok()) && !roadLeft(k).length; };
function roadGive(k) { let n = 0; for (const [i, w] of roadLeft(k)) { const c = Math.min(w, countInv(i)); if (c) { takeFrom(S.inv, i, c); roadGot(k)[i] = (roadGot(k)[i] || 0) + c; n += c; } } hudDirty = 1; return n; }
function roadOpen(k) { if (!roadReady(k)) return false; const w = ROADS[k].wage; if (w && !pay(w)) return false; roads()[k] = S.days; S.stats.roads = (S.stats.roads || 0) + 1; for (const m in MAPS) MAPS[m].block = null; hudDirty = 1; return true; }
// ---- which tiles are closed: a line two steps in from the edge of the map, as wide as the road
function blockOf(m) { if (m.block) return m.block; const b = m.block = new Map(); if (m.room || m.dun || S.town.old) return b; for (const e of m.exits) { if (mapOpen(e.to)) continue; const flat = e.w > e.h, inn = flat ? (e.y < 2 ? 2 : -2) : (e.x < 2 ? 2 : -2); for (let i = -1; i <= (flat ? e.w : e.h); i++) b.set(flat ? K(e.x + i, e.y + inn) : K(e.x + inn, e.y + i), e.to); } return b; }
{ const plain = solid; solid = (x, y) => plain(x, y) || !!MAP && !S.town.old && blockOf(MAP).has(K(x, y)); }
// ---- shop days. Every shop keeps one day for itself, and all of them are open together on Monday, Wednesday and Saturday only
const SHUTDAY = { store: 4, smith: 5, carpenter: 2, dewi: 0, cafe: 2, fishshop: 0, lodge: 2, museum: 4, oldhouse: 0, market: 0, garage: 5, jewel: 2, bakery: 4, sushi: 0, noodle: 5, perfume: 2, library: 0, lab: 4, floatshop: 5, teahouse: 4, camp: 2, gym: 0, mill: 5, barber: 4 }, DAYNAMES = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
const shutToday = a => SHUTDAY[a] === S.days % 7 && !(S.cheat && S.cheat.shops), shutLine = a => `Closed on ${DAYNAMES[SHUTDAY[a]]}s. Open tomorrow from 8 am.`;
{ const plain = buildingAct; buildingAct = a => { if (SHOPHOURS.includes(a) && shutToday(a) && !(typeof ruined === 'function' && ruined(a))) { toast(shutLine(a), 'lucky_coin'); sfx('no'); return; } if (shopAway(a)) { toast(shopAway(a), 'lucky_coin'); sfx('no'); return; } return plain(a); }; }
// ---- a home with nobody in it is still somebody's home
const TRUST = 3, someoneIn = id => residents(id).some(n => { const p = npcPlan(n); return p && p[0] === id; }), trusted = id => { const L = residents(id); return !L.length || S.cheat.shops || L.some(n => hearts(n) >= TRUST || S.spouse === n); };
function doorTalk(b) { // a line when the door stays shut, or nothing
  const id = roomId(b); if (SHOPHOURS.includes(b.act) && shutToday(b.act)) return shutLine(b.act); if (shopAway(b.act)) return shopAway(b.act); if (!/^home\d?$/.test(b.act) || !homeOpen() || someoneIn(id) || trusted(id)) return ''; const n = NPCS[pick(residents(id))].n; return `Nobody is home. When ${n} knows you better (${TRUST} hearts), you may let yourself in.`;
}
// ---- nothing is asked for that lives behind a closed road
{ const plain = canStart, where = t => t.maps || (t.maps = [...new Set(t.steps.flatMap(s => [s.at && s.at.split('.')[0], s.map, s.who && NPCS[s.who] && (NPCS[s.who].home[2] || 'village')]).filter(m => m && ROADS[m]))]); canStart = t => plain(t) && where(t).every(mapOpen); }
lad('Roads', 'Open # closed roads', () => S.stats.roads || 0, [1, 3], ['A Way Through', 'Nowhere Is Far']);
