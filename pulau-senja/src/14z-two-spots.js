// ---------- Banana Creek 2: three things that stand there for a reason. The old rain tree, the tide pole and the small boat ----------
// A real rain tree folds its leaves before the rain comes. This one is the weather forecast of the village, and a place to sit down once a day.
const TREESAYS = {
  sun: ['Its leaves are wide open, right up to the top. It will be dry tomorrow.', 'You can water in peace. No rain is coming.'],
  rain: ['Its leaves are folded, like hands. It rains tomorrow.', 'Leave the watering can at home in the morning.'],
  storm: ['Its leaves are shut tight, and the birds have left it. A storm comes tomorrow.', 'The rods on your roof will like it. The boats will not.'],
  wind: ['All its leaves point the same way. It will be windy tomorrow.', 'Mills turn, hats fly.'],
  snow: ['It has no leaves to fold, but the bark is cold and very still. Snow tomorrow.', 'Boots.'],
};
const SITSAY = ['An old man you do not know nods at you. You nod back. That was the whole conversation, and it was a good one.', 'A leaf lands on your knee. You let it stay.', 'Two birds are having an argument about a branch. You are on the side of the smaller one.', 'Somebody has carved a very small fish into the bench. It looks pleased.', 'You can hear Ravi drop a pan, say sorry to it, and pick it up again.', 'For a while there is nothing to do, and nobody minds.'];
function openRainTree() {
  const w = S.tomorrow, k = FESTS.some(f => f.s === (S.day === DAYS ? (S.season + 1) % 4 : S.season) && f.d === S.day % DAYS + 1) ? 'sun' : TREESAYS[w] ? w : 'sun', sat = S.two.sat === S.days, wet = ['rain', 'storm'].includes(S.weather);
  scene({ title: 'The old rain tree', text: [wet ? 'It is raining, and under here it is almost dry.' : 'It was here before the village, and it has not been in a hurry since.', ...TREESAYS[k]].join('\n'), opts: [sat ? null : { t: 'Sit down for a while', fn: () => { S.two.sat = S.days; S.time += 30; S.energy = Math.min(maxEN(), S.energy + 40); S.hp = Math.min(maxHP(), S.hp + 20); sfx('ui'); scene({ title: 'Half an hour', text: SITSAY[S.days % SITSAY.length] + '\nYou feel better. 40 energy, 20 health.' }); } }, { t: 'Go on' }].filter(Boolean) });
}
const clockSay = m => `${(Math.floor(m / 60) + 11) % 12 + 1} ${m % 1440 >= 720 ? 'pm' : 'am'}`;
function openTidePole() {
  const low = tideLow(), hi = [...new Set(TIDEHIGHS[S.season])], sh = [...new Set(TIDELOWS)], left = (low ? TIDEAT[1] : TIDEAT[0] + (S.time >= TIDEAT[1] ? 1440 : 0)) - S.time, h1 = Math.floor(left / 60), O = objsOf('mangrove'), shells = Object.values(low ? O : S.two.under || {}).filter(o => o.shell).length, high = Object.values(O).filter(o => o.hi).length;
  const row = (t, n, L) => h('article', null, h('div', null, h('b', null, t), h('p', null, n)), h('div', { class: 'buy' }, L.map(i => ico(i, 24))));
  panel({ title: 'The tide pole', cls: 'small', body: [facts([fact('drop', low ? 'Low water' : 'High water'), fact('clock', `${low ? 'High' : 'Low'} at ${clockSay(low ? TIDEAT[1] : TIDEAT[0])}`)]), h('div', { class: 'stock' }, row('On the mud', shells ? `${shells} left` : 'None left', sh.slice(0, 5)), row('In the trees', high ? `${high} left` : 'None left', hi))] });
}
function smallBoat() {
  if (tideLow()) { toast(`On the mud until ${clockSay(TIDEAT[1])}.`, 'driftwood'); return; }
  const b = MAP.blds.find(q => q.k === 'rowboat'); let best = null; for (let y = b.y - 6; y < b.y + 9; y++) for (let x = b.x - 6; x < b.x + 10; x++) if (MAP.at(x, y) === G.WATER && [[1, 0], [-1, 0], [0, 1], [0, -1]].filter(([p, q]) => MAP.at(x + p, y + q) === G.WATER).length > 2) { const d = dist(x, y, b.x + 1, b.y + 1); if (!best || d < best[0]) best = [d, x, y]; }
  if (!best) { toast('Step into the water next to it.', 'driftwood'); return; } P.x = best[1] * T + 8; P.y = best[2] * T + 8; P.row = 1; sfx('splash');
}
{ const plain = buildingAct; buildingAct = a => { if (a === 'greattree') return openRainTree(); if (a === 'tidepole') return openTidePole(); if (a === 'rowboat' && MAP.id === 'mangrove') return smallBoat(); return plain(a); }; }
// a thing that only has something to say, says it
{ const plain = useDoor; useDoor = b => { if (b && !b.act && b.look && b.k !== 'folk' && b.k !== 'fit') { sfx('ui'); toast(b.look, null); return; } return plain(b); }; }
// a picture or a shelf on the wall behind a counter: you look at it across the counter
{ const plain = interactInfo; interactInfo = () => { const r = plain(); if (r || uiOpen || !playing || !MAP || !MAP.room) return r; const [tx, ty] = target(), [dx, dy] = DV[P.dir]; if (!solid(tx, ty)) return r;
  for (let i = 1; i < 3; i++) { const x = tx + dx * i, y = ty + dy * i, b = MAP.blds.find(q => (q.look || q.lab) && q.k === 'fit' && (!q.cond || q.cond()) && x >= q.x && x < q.x + (q.w || 1) && y <= q.y && y > q.y - (q.d || 1)); if (b) return { label: b.lab || 'Look', p: 1, fn: () => useDoor(b) }; } return r; }; }
// the mangrove is full on the very first visit too, not only from the second morning on
{ const plain = tideDay; tideDay = () => { S.two.tided = S.days; plain(); }; }
{ const plain = enterMap; enterMap = function (id, ...a) { if (id === 'mangrove' && S && S.two && S.two.tided !== S.days) tideDay(); return plain.call(this, id, ...a); }; }
// the golden statue belongs to the first game: nobody here can build it
delete BUILDS.statuegold;
delete DEVHALLS.city; // the developer room has no hall for a city that is not here
