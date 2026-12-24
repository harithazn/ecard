// ---------- small things people give, and small things people ask ----------
// Most days most people have nothing for you. What they do have is settled at dawn by that person and that day, so closing the game changes nothing
const GIFTJUNK = ['plant_fiber', 'plant_fiber', 'plant_fiber', 'stone', 'wood', 'clay', 'soggy_newspaper', 'cloth_scrap', 'driftwood', 'cracked_bottle', 'old_sandal'].filter(i => ITEMS[i]), GIFTLINES = [
  ['I found this in my pocket. Now it is in yours.', 'It is not much. It is honestly not anything.', 'You like odds and ends, yes? This is an end.', 'The wind brought it to me. I am passing it on.', 'Do not say I never gave you anything.', 'I was going to throw it away, and then I thought of you. In a nice way.'],
  ['Here, I have more than I can use.', 'Take this with you. You work too hard to go home with nothing.', 'I saw this and thought that the mayor could use it.', 'My cousin sent me two. Two is one too many.'],
  ['I have been keeping this for somebody who would look after it.', 'Do not make a fuss. Just take it.', 'You were kind to me, and I do not forget things like that.', 'This was a good week. Let us make yours good too.'],
  ['I have had this for a very long time. I think that I was only minding it for you.', 'Close your eyes. Hold out both hands. Now, do not drop it.', 'My grandmother said: give it away on a day that feels right. Today feels right.']];
const topDishes = () => Object.keys(DISHES).filter(i => ITEMS[i]).sort((a, b) => ITEMS[b].p - ITEMS[a].p).slice(0, 14);
function luckGift(id) { // null on most days, else { id, n, tier 0 to 3 }
  if (!S.npc[id] || S.npc[id].lg === S.days) return null; const r = mulberry(strSeed(id) * 31 + S.days * 977 + (S.shopSeed || 1)), H = hearts(id), one = L => L[Math.floor(r() * L.length)], n = (a, b) => a + Math.floor(r() * (b - a + 1)); if (r() > clamp(.1 + H * .009 + luck() * .012, .06, .24)) return null;
  const t = r(), top = clamp(.009 + H * .0006 + luck() * .0012, .005, .019), good = clamp(.1 + luck() * .008, .07, .16), use = .28;
  if (t < top) { const k = r(); return k < .3 ? { id: one(Object.keys(FISH).filter(f => FISH[f].legend)), n: 1, tier: 3 } : k < .6 ? { id: one(topDishes()), n: 1, tier: 3 } : k < .8 ? { id: 'volcano_bomb', n: 6, tier: 3 } : { id: 'moonglass_keris', n: 1, tier: 3 }; }
  if (t < top + good) { const k = r(); return k < .3 ? { id: one(Object.keys(DISHES).filter(i => ITEMS[i] && ITEMS[i].p > 90 && ITEMS[i].p < 420)), n: 1, tier: 2 } : k < .5 ? { id: one(Object.values(ITEMS).filter(i => i.cat === 'gem' && !i.modded && i.p < 260).map(i => i.id)), n: 1, tier: 2 } : k < .65 ? { id: 'iron_bar', n: 2, tier: 2 } : k < .8 ? { id: 'palm_bomb', n: 3, tier: 2 } : { id: 'scrap_map', n: 1, tier: 2 }; }
  if (t < top + good + use) { const k = r(), sd = Object.values(CROPS).filter(c => c.src === 's' && inSeason(c) && c.cost < 90); return k < .35 && sd.length ? { id: one(sd).seed, n: n(2, 5), tier: 1 } : (([id, n]) => ({ id, n, tier: 1 }))(one([['coal', 3], ['copper_ore', 4], ['basic_fertilizer', 5], ['worm_bait', 8], ['jamu_tonic', 1], ['egg', 2], ['hardwood', 3], ['banana', 2], ['clay', 6]])); }
  return { id: one(GIFTJUNK), n: n(1, 3), tier: 0 };
}
function takeLuck(id) { const g = luckGift(id); S.npc[id].lg = S.days; if (!g) return null; S.stats.luckgifts = (S.stats.luckgifts || 0) + 1; return { ...g, line: GIFTLINES[g.tier][strSeed(id + S.days) % GIFTLINES[g.tier].length] }; }
// ---- favours: bring me this, or carry this to somebody. They wait a few days and then the person sorts it out alone
const ASKMAX = 6, askPlaces = id => livesIn().work[id] ? livesIn().work[id][0].split(':')[1] : NPCS[id].home[2] || 'village', askNear = id => id !== 'teo' && S.seen[askPlaces(id)] && S.spouse !== id;
const PARCELS = ['a jar wrapped in newspaper', 'a letter with too many stamps', 'a very small, very heavy box', 'a tin of biscuits, sealed twice', 'a borrowed umbrella', 'a book with a flower pressed in it', 'a bundle that smells of cloves', 'a clock that is only right in the rain', 'a pair of mended sandals', 'a basket with a lid that moves'];
const askMine = () => (S.asks || []).filter(a => a.on), askFrom = id => (S.asks || []).find(a => a.who === id && !a.on), askReady = id => (S.asks || []).find(a => a.on && (a.to ? a.to === id : a.who === id && countInv(a.id) >= a.n));
function dawnAsks() {
  S.asks = (S.asks || []).filter(a => a.exp >= S.days); if (S.days < 2) return; const who = Object.keys(NPCS).filter(i => askNear(i) && !S.asks.some(a => a.who === i || a.to === i)); let k = S.days % 7 === 6 ? 1 : ri(1, 3); // a quiet day now and then
  while (k-- > 0 && S.asks.length - askMine().length < ASKMAX && who.length) {
    const fresh = who.filter(i => !(S.helped || {})[i]), id = pick(fresh.length && chance(.75) ? fresh : who); who.splice(who.indexOf(id), 1); const others = who.filter(i => S.npc[i].met), far = chance(.5) ? others.filter(i => askPlaces(i) !== askPlaces(id)) : others.filter(i => askPlaces(i) === askPlaces(id));
    if (chance(.4) && far.length) { const to = pick(far), away = askPlaces(to) !== askPlaces(id); S.asks.push({ who: id, to, p: ri(0, PARCELS.length - 1), g: Math.round((away ? 190 : 80) * (1 + Math.min(3, S.year - 1) * .5) * (ef('haggle') ? 1.25 : 1) / 10) * 10, exp: S.days + (away ? 4 : 2) }); }
    else { const it = ITEMS[wanted()], n = it.p < 10 ? ri(8, 20) : it.p < 60 ? ri(1, 4) : 1; S.asks.push({ who: id, id: it.id, n, g: Math.round((it.p * n * 1.4 + 55) * (ef('haggle') ? 1.25 : 1) / 10) * 10, exp: S.days + ri(3, 6) }); }
  }
}
function askDone(a) { if (a.id) { if (countInv(a.id) < a.n) return false; takeFrom(S.inv, a.id, a.n); } S.asks = S.asks.filter(q => q !== a); earn(a.g); S.helped = S.helped || {}; S.helped[a.who] = (S.helped[a.who] || 0) + 1; befriend(a.who, 35); if (a.to) befriend(a.to, 15); S.stats.asks = (S.stats.asks || 0) + 1; hudDirty = 1; return true; }
const askLine = a => a.to ? `Carry ${PARCELS[a.p]} to ${NPCS[a.to].n}` : `Bring ${a.n} ${ITEMS[a.id].n} to ${NPCS[a.who].n}`, daysLeft = e => { const d = e - S.days; return d < 1 ? 'today is the last day' : d === 1 ? '1 day left' : `${d} days left`; };
lad('Errands', 'Finish # favours for people', () => S.stats.asks || 0, [5, 30, 120], ['Good Neighbour', 'Everybody\'s Legs', 'The Village Runs on You']);
// ---- everything worth doing, in the order that matters today
function todoList() {
  const L = [], q = STORY[S.story], f = festToday(); if (f && S.festDone !== S.days && S.time < 1320) L.push({ k: 'fest', t: f.n, s: 'Notice board, village square', hot: 1 }); if (q) L.push({ k: 'story', t: q[0], s: q[2], main: 1 });
  for (const a of askMine()) L.push({ k: 'ask', t: askLine(a), s: daysLeft(a.exp), hot: a.exp - S.days < 1, ok: a.to || countInv(a.id) >= a.n }); for (const b of S.board.filter(b => b.on && !b.done)) L.push({ k: 'board', t: `${b.n} ${ITEMS[b.id].n} for ${NPCS[b.who].n}`, s: daysLeft(b.exp), ok: countInv(b.id) >= b.n });
  for (const r of livingTales().filter(r => !tale(r).rumour).slice(0, 2)) L.push({ k: 'tale', t: tale(r).title, s: stepOf(r).goal });
  if (!S.town.old) { const W_ = crewsOut(), here = MAP && REGIONS[MAP.id] && sitesIn(MAP.id).some(ruined) ? MAP.id : rebuiltCount() < SITEN ? 'village' : Object.keys(REGIONS).find(r => regionSeen(r) && sitesIn(r).some(ruined)), P_ = here ? sitesIn(here).filter(k => ruined(k) && !W_.includes(k)) : [], best = P_.sort((a, b) => siteShare(b) - siteShare(a) || SITES[a].wage - SITES[b].wage)[0]; for (const c of W_) L.push({ k: 'site', t: SITES[c].name, s: `${crewName(c)} finishes ${inDays(S.town.sites[c].due)}` }); if (best) { const left = siteLeft(best); L.push({ k: 'site', t: `Rebuild ${SITES[best].name.replace(/^The /, 'the ')}`, s: left.length ? left.slice(0, 3).map(([i, n]) => `${n} ${ITEMS[i].n}`).join(', ') + (left.length > 3 ? ' and more' : '') : `Pay the crew ${fmt(SITES[best].wage)} coins`, ok: !left.length }); } }
  if (!S.town.old) for (const k in ROADS) if (!mapOpen(k) && ROADS[k].ok && !ROADS[k].mats && ROADS[k].ok()) L.push({ k: 'road', t: ROADS[k].name, s: 'Can be opened now', ok: 1 });
  if (S.upReady) L.push({ k: 'up', t: `Collect your ${ITEMS[S.upReady.id].n}`, s: 'At the forge', ok: 1 }); return L;
}
