// ---------- what you did today: a quiet notebook that is read back to you at night ----------
const DAYSUM = ['planted', 'harvest', 'fish', 'bugs', 'forage', 'rocks', 'cleared', 'got_wood', 'kills', 'treasure', 'asks', 'board', 'earned', 'spent', 'bigs'];
function dayStart() { const st = {}; for (const k of DAYSUM) st[k] = S.stats[k] || 0; S.today = { st, lv: Object.fromEntries(Object.keys(SKILLS).map(k => [k, lvl(k)])), found: Object.keys(S.found), at: [], made: {}, gifts: 0 }; }
function dayRecap() {
  if (!S.today) dayStart(); const D = S.today, got = k => (S.stats[k] || 0) - (D.st[k] || 0), L = [], add = (ic, t) => L.push([ic, t]), many = (n, a, b = a + 's') => `${fmt(n)} ${n === 1 ? a : b}`; let n;
  if (n = got('planted')) add('hoe_0', `Planted ${many(n, 'seed')}`); if (n = got('harvest')) add('sickle_0', `Harvested ${many(n, 'crop')}`); if (n = got('fish')) add('rod_0', `Caught ${fmt(n)} fish`); if (n = got('bugs')) add('net_0', `Caught ${many(n, 'bug')}`); if (n = got('forage')) add('coconut', `Picked ${many(n, 'wild thing')}`);
  if (n = got('got_wood')) add('wood', `Brought in ${fmt(n)} wood`); if (n = got('rocks')) add('pick_0', `Broke ${many(n, 'rock')}`); if (n = got('bigs')) add('axe_0', `Cleared ${many(n, 'big obstacle')}`); if (n = got('kills')) add('farm_parang', `Beat ${many(n, 'monster')}`); if (n = got('treasure')) add('scrap_map', `Dug up ${many(n, 'treasure')}`);
  for (const [k, w, ic] of [['craft', 'Made', 'hammer'], ['cook', 'Cooked', 'nasi_lemak']]) { const M = Object.entries(D.made).filter(q => q[0].startsWith(k + ':')); if (M.length) add(M.length === 1 ? M[0][0].slice(k.length + 1) : ic, M.length < 3 ? `${w} ${M.map(([i, c]) => `${c > 1 ? c + ' ' : ''}${ITEMS[i.slice(k.length + 1)].n}`).join(' and ')}` : `${w} ${M.length} different things`); }
  if (n = got('asks') + got('board')) add('royal_seal', `Did ${many(n, 'favour')} for people`); if (n = Object.values(S.npc).filter(q => q.talk).length) add('jamu_tonic', `Talked to ${many(n, 'person', 'people')}`); if (D.gifts) add('shell_pendant', `Gave ${many(D.gifts, 'present')}`);
  const nw = Object.keys(S.found).filter(k => !D.found.includes(k) && ITEMS[k]); if (nw.length) add(nw[0], nw.length === 1 ? `Found something new: ${ITEMS[nw[0]].n}` : `Found ${nw.length} things for the first time`); for (const k in D.lv) if (lvl(k) > D.lv[k]) add('book_' + k, `${SKILLS[k]} is now level ${lvl(k)}`);
  if (n = got('spent')) add('lucky_coin', `Spent ${many(n, 'coin')}`); if (n = got('earned')) add('lucky_coin', `Earned ${many(n, 'coin')} by hand`);
  return { list: L, at: D.at.filter(id => MAPNAMES[id]), title: `${weekDay()}, ${SEASONS[S.season]} ${S.day}` };
}
// what was sold, in the same few heaps every night
const HEAPS = { 'Farming': ['veg', 'fruit', 'flower', 'grain', 'spice', 'special', 'seed'], 'Animals and goods': ['animal', 'artisan'], 'Cooking': ['dish'], 'Fishing': ['fish', 'bug'], 'Foraging': ['forage'], 'Mining and materials': ['gem', 'material', 'artifact'] };
const heapsOf = lines => { const R = {}; for (const l of lines) { const c = ITEMS[l[0]].cat, k = Object.keys(HEAPS).find(k => HEAPS[k].includes(c)) || 'Everything else', r = R[k] = R[k] || { sum: 0, L: [] }; r.sum += l[3]; r.L.push(l); } return Object.entries(R).sort((a, b) => b[1].sum - a[1].sum); };
{ const plain = tell; tell = (ev, key, n = 1) => { const r = plain(ev, key, n); if (S && S.today && playing) { const D = S.today; if (ev === 'gift') D.gifts++; if ((ev === 'craft' || ev === 'cook') && ITEMS[key]) D.made[ev + ':' + key] = (D.made[ev + ':' + key] || 0) + 1; } return r; }; }
{ const plain = update; update = dt => { plain(dt); if (!playing || !S) return; if (!S.today) dayStart(); if (S.today.last !== MAP.id && !uiOpen && !warping) { S.today.last = MAP.id; if (foggy() && !S.today.at.includes(MAP.id)) S.today.at.push(MAP.id); } }; }

// ---- Jasmine writes at the start of spring, early enough to grow something for the Flower Parade. Once per farm
const JASMINE = 'Hello, neighbour. I am Jasmine. I grow flowers, and I would like to see new faces at the Flower Parade.\nHere are two anthurium seeds. Plant them in the next day or two and water them every day. They open in nine days.\nOn day 13 take your best flower to the notice board in the village, before 10 at night. The village gives a prize to the finest one.';
// ---- a cross on a treasure map must stay a place that can be reached, whatever has been built since
const huntLost = H => { const m = getMap(H.map); for (let a = -1; a <= 1; a++) for (let b = -1; b <= 1; b++) { const x = H.x + a, y = H.y + b; if (!SOLIDG.has(m.at(x, y)) && !m.solidSet.has(K(x, y)) && !(H.map === 'farm' && farmBld(x, y))) return false; } return true; };
{ const plain = newDay; newDay = frac => {
  const rep = plain(frac); if (S.season === 0 && S.day >= 2 && S.day <= 4 && !S.flags.jasmine) { S.flags.jasmine = 1; S.mail.push({ t: 'Jasmine', x: JASMINE, i: [['anthurium_seeds', 2]] }); }
  if (S.hunt && huntLost(S.hunt)) { const H = S.hunt; S.hunt = null; if (startHunt(H.tier)) (rep.moved = rep.moved || []).push('Something stands on the cross of your treasure map now. Look at the map again: there is another cross on the back.'); else S.hunt = H; }
  for (const r of S.tale ? S.tale.on : []) { const s = r.on && r.sp && TALES[r.id] && stepOf(r); if (s && s.at && huntLost({ map: r.sp[0], x: r.sp[1], y: r.sp[2] })) r.sp = openSpot(placeOf(s.at)); }
  return rep;
}; }
