// The wiki is written by the game itself. These files run INSIDE the running game (see tools/wiki-build.js), so every number is the real one.
// A page is { i: id, t: title, g: group, s: one line, p: [picture, zoom], f: facts [[label, text]], b: blocks }.
// Text may hold [[page-id|label]] for a link and {{picture-key}} for a small picture. Blocks: 'a paragraph', or [kind, ...]:
//   h, h3 heading | ul, ol list | t table (heads, rows, {sort, filter}) | c chips [[page, count]] | pics [[key, caption, page]], zoom | sp hidden answer (label, blocks) | q spoken (text, who) | map id | go [[page, label]]
const PG = [], BY = {}, PICS = {}, MAPSHOT = {}, GROUPSW = {};
const hy = s => String(s).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const tidyW = s => String(s).replace(/ {2,}/g, ' ').trim(), num = n => fmt(Math.round(n)), list = L => L.filter(Boolean), one = (n, w, many) => `${num(n)} ${n === 1 ? w : many || w + 's'}`;
const page = (i, g, t, o) => { if (BY[i]) throw Error('two pages called ' + i); const p = { i, t, g, s: '', f: [], b: [], ...o }; p.f = p.f.filter(r => r && r[1] !== null && r[1] !== undefined && r[1] !== ''); p.b = p.b.filter(Boolean); PG.push(p); return BY[i] = p; };
const pic = (key, c) => { if (!PICS[key]) { const v = typeof c === 'function' ? c() : c; if (!v || !v.width) throw Error('no picture for ' + key); PICS[key] = v; } return key; };
// cut away the empty rim, so that everything sits in the middle of its frame
// a picture in the fine style (twice the dots) is used as it is, and remembers that it is twice as big
const trimC = c0 => { const c = c0.hi || c0, two2 = c0.hi || c0.fine2 ? 1 : 0, w = c.width, h0 = c.height, d = c.getContext('2d').getImageData(0, 0, w, h0).data; let a = w, b = h0, e = -1, f = -1; for (let y = 0; y < h0; y++) for (let x = 0; x < w; x++) if (d[(y * w + x) * 4 + 3]) { if (x < a) a = x; if (x > e) e = x; if (y < b) b = y; if (y > f) f = y; } if (e < 0) return c; const o = mk(e - a + 1, f - b + 1); o.getContext('2d').drawImage(c, -a, -b); if (two2) o.fine2 = 1; return o; };
const LK = (i, l) => `[[${i}${l ? '|' + l : ''}]]`, iP = id => 'i-' + hy(standIn(id)), IT = (id, l) => LK(iP(id), l), nP = id => 'p-' + hy(id), WHO = (id, l) => NPCS[id] ? LK(nP(id), l) : cap(id), iPic = id => pic('i/' + id, () => trimC(icon(id))), IP = (id, i = standIn(id)) => `{{i/${iPic(i).slice(2)}}} ${IT(i)}`;
const mP = id => 'm-' + hy(id), PL = (id, l) => LK(mP(id), l || cap(MAPNAMES[id].replace('your farm', 'the farm').replace(/^the (?!farm)/, ''))), dP = id => 'd-' + hy(id), DU = (id, l) => LK(dP(id), l), sP = k => 's-' + hy(k), gP = g => 'any-' + hy(g), wP = k => 'w-' + hy(k);
const chipOf = q => { const [i, n] = Array.isArray(q) ? q : [q, 0]; return String(i).startsWith('w:') ? [wP(i.slice(2)), n] : i[0] === '@' ? [gP(i), n] : ITEMS[i] ? [iP(i), n] : null; };
const chips = L => { const r = L.map(chipOf).filter(Boolean); return r.length ? ['c', r] : null; };
const matText = L => L.map(([i, n]) => `${n > 1 ? num(n) + ' ' : ''}${i[0] === '@' ? LK(gP(i), ingName(i)) : IT(i)}`).join(', ');
const clockT = h0 => { const m = Math.round(h0 % 1 * 60), k = Math.floor(h0) % 24; return `${k % 12 || 12}${m ? ':' + String(m).padStart(2, '0') : ''} ${k < 12 ? 'am' : 'pm'}`; };
const seasIn = s => s.length === 4 ? 'All year' : [...s].map(c => SEASONS['BSMH'.indexOf(c)]).join(', '), dateT = (s, d) => `${SEASONS[s]} ${d}`, weekOf = d => DAYNAMES[d % 7];
const shot = (key, o) => { MAPSHOT[key] = o; return key; }, secret = (label, b) => ['sp', label, b.filter(Boolean)], table = (h0, r, o) => ['t', h0, r, o || {}], TONE = c => '#' + String(c).replace('#', '');
const EFFT = { frn: v => `+${v}% friendship`, fsh: v => `Fishing +${v}`, for: v => `Foraging +${v}`, spd: v => `${v}% faster on foot`, min: v => `Mining +${v}`, far: v => `Farming +${v}`, gold: v => `Things sell for ${v}% more`, atk: v => `Attack +${v}%`, reg: () => 'Health comes back slowly', xp: v => `+${v}% experience`, lck: v => `Luck +${v}`, nrg: v => `Max energy +${v}` };
// every group in the side menu, in order: [id, name, one line]
const MENUW = [
  ['start', 'Start here', 'How to begin, and how to play'],
  ['stages', 'Goals and stories', 'Every goal, every story and every roof'],
  ['people', 'People', `All ${Object.keys(NPCS).length} of them`],
  ['places', 'Places and shops', 'Every map, cave, shop and building'],
  ['items', 'Items', 'Every single thing that fits in a bag'],
  ['nature', 'Animals and monsters', 'The kind ones and the angry ones'],
  ['year', 'The year', 'Seasons, festivals, birthdays and weather'],
  ['how', 'How it works', 'The rules and the numbers behind them'],
];
const portraitOf = (id, mood) => artFace(id, mood, 0) || portraitCanvas(NPCS[id].look, mood);
// what a tale pays, in words: g60 is coins, p2 pearls, siti+150 friendship, i:mango*5 an item, xp:farming+90 experience. f: is only a note the game keeps
const payText = L => { const r = []; for (const w of L || []) { let m; if ((m = /^g(\d+)$/.exec(w))) r.push(`${num(+m[1])} coins`); else if ((m = /^p(\d+)$/.exec(w))) r.push(LK('pearls', one(+m[1], 'Sea Pearl'))); else if ((m = /^i:([^*]+)\*?(\d*)/.exec(w))) r.push(`${+m[2] > 1 ? m[2] + ' ' : ''}${ITEMS[m[1]] ? IT(m[1]) : m[1]}`); else if ((m = /^xp:(\w+)\+(\d+)$/.exec(w))) r.push(`${m[2]} experience in ${(SKILLS[m[1]] || m[1]).toLowerCase()}`); else if ((m = /^en(\d+)$/.exec(w))) r.push(`${m[1]} energy`); else if ((m = /^(\w+)\+(-?)(\d+)$/.exec(w)) && NPCS[m[1]]) r.push(m[2] !== "-" ? `${m[3]} friendship points with ${WHO(m[1])}` : `${m[3]} friendship points less with ${WHO(m[1])}`); } return r.join(", ") || "a good story"; };
// one real page may answer to several names: a shop and the house that it stands in
const ALIAS = {}, alias = (from, to) => { if (from !== to) ALIAS[from] = to; };
const portraitP = id => pic(`f/${id}/${ARTP[id] ? ARTP[id].r[0] : 'happy'}`, () => portraitOf(id, ARTP[id] ? ARTP[id].r[0] : 'happy'));
for (const k of Object.keys(ORESPOTS)) if (!inTwo(k)) delete ORESPOTS[k];
