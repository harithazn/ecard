// ---------- turns the villager records into people with homes, days, scenes and favours ----------
const SPOTS = {
  bandar: { office: [8, 14], library: [18, 14], gym: [30, 14], clock: [40, 14], lab: [56, 14], jewel: [66, 14], market: [8, 28], noodle: [18, 28], bakery: [31, 28], barber: [40, 28], plaza: [49, 30], sushi: [62, 28], perfume: [70, 28], stage: [12, 45], dock: [30, 47], pier: [49, 53], gate: [4, 31] },
  stilt: { deck: [40, 26], jetty: [14, 27], floatshop: [26, 18] }, highland: { teahouse: [24, 20], terrace: [44, 28], woods: [66, 14], mill: [60, 32], meadow: [30, 44], quarry2: [12, 34] }, padang: { camp: [44, 26], track: [66, 42], ruins: [20, 14], meadow2: [30, 42] },
  village: { plaza: [40, 28], pond: [24, 33], hill: [40, 9] }, jungle: { glade: [52, 42], river: [30, 34] },
};
const HOMES = { bandar: [[78, 13], [87, 13], [78, 27], [87, 27], [55, 43], [65, 43], [78, 43]], stilt: [[40, 14], [54, 14], [54, 38], [28, 38]], highland: [[36, 19], [54, 19], [18, 44], [42, 45]], padang: [[36, 24], [52, 24], [40, 34], [54, 34]], village: [[17, 40], [46, 40], [56, 40], [66, 40]], jungle: [[50, 15]] };
{
  const lookOf = s => { const o = {}; s.trim().split(/\s+/).forEach(t => { const i = t.indexOf(':'), k = t.slice(0, i), v = t.slice(i + 1); o[k] = k === 'ex' ? v.replace(/\+/g, ' ') : /^(f|kid|age|beauty|glasses|marry|dress)$/.test(k) ? +v : v; }); if (o.pat === '1') delete o.pat; return o; };
  let map = 'bandar', cur = null, n = 0; const firstOf = { laut: 'stilt', seri: 'highland', nomad: 'padang', nila: 'village' }, seat = {};
  for (const raw of PEOPLE.split('\n')) {
    const l = raw.trim(); if (!l || l.startsWith('//')) continue;
    if (/^[a-z0-9]+\|/.test(l)) {
      const [id, name, role, b, love, like, dis, day, look] = l.split('|'); if (firstOf[id]) { map = firstOf[id]; n = 0; } const L = lookOf(look), slots = day.split(',').map(s => s.split(' ')); let base = map; if (slots[0][1].startsWith('j:')) base = 'jungle';
      const s = slots.map(([h, w], i) => { if (w === 'home' || w === 'cafe') return [+h, w]; const [m, k] = w.includes(':') ? [{ v: 'village', j: 'jungle' }[w[0]], w.slice(2)] : [map, w], c = SPOTS[m] && SPOTS[m][k]; if (!c) { console.error('no spot', id, w); return [+h, 'home']; } const q = seat[m + k] = (seat[m + k] || 0) + 1; return [+h, m, c[0] + [0, 2, -2, 1, -1, 3, -3][q % 7], c[1] + (q % 3)]; });
      const hs = HOMES[base], h = hs[n++ % hs.length]; NPCS[id] = { n: name, role, look: L, b: b.split(',').map(Number), love: love.split(','), like: like.split(','), dis: dis.split(','), home: [h[0], h[1] + 1, base], s, l: ['', '', ''], marry: L.marry ? 1 : 0 }; cur = id;
    } else if (l[0] === '>') NPCS[cur].l[0] = l.slice(1).trim(); else if (l[0] === '+') NPCS[cur].l[1] = l.slice(1).trim(); else if (l[0] === '*') NPCS[cur].l[2] = l.slice(1).trim();
    else if (/^[48] /.test(l)) SCENES[cur + l[0]] = l.slice(2).trim(); else if (l[0] === '?') FAVOURS[cur] = l.slice(1).split('~').map(s => s.trim());
  }
  for (const id in NPCS) { const q = NPCS[id], bad = q.love.filter(i => !ITEMS[i]); if (bad.length) console.error('unknown gift', id, bad); q.love = q.love.filter(i => ITEMS[i]); if (!FAVOURS[id] || !ITEMS[parseB(FAVOURS[id][0])[0]]) console.error('favour', id, FAVOURS[id] && FAVOURS[id][0]); if (!SCENES[id + '4'] || !SCENES[id + '8']) console.error('scene missing', id); }
}
const NPCN = Object.keys(NPCS).length;
lad('Hundred Friends', 'Reach 8 hearts with # villagers', () => heartsN(8), [40, 70, NPCN], ['The Whole Street', 'Three Towns Over', 'A Hundred Doors Open']); lad('Favours', 'Finish # personal favours', () => S.favs ? Object.values(S.favs).filter(f => f === 2).length : 0, [5, 25, 60, NPCN], ['Helping Hand', 'Good Neighbour', 'Pillar of the Island', 'Nobody Left Waiting']);
lad('Artisan Maker', 'Make # different workshop goods', () => Object.keys(S.made || {}).length, [10, 40, 100, new Set(CHAINS.map(c => c.out)).size], ['First Workshop', 'Journeyman', 'Master Maker', 'The Whole Chain']); lad('Century', 'Bring New Sundown to year #', () => cityYear(), [1, 10, 25, 50, 75, 100], ['The First Stone', 'Green Again', 'Kampung', 'Halfway to Forever', 'Skyline', 'The Hundredth Year']);
