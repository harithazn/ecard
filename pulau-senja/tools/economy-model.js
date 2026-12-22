// Economy model: plays four kinds of player through two in-game years using the game's real prices.
// Usage: node tools/economy-model.js [path to a src folder]
// Nothing here is used by the game: a real player's purse depends only on what that player does.
// It leaves out dungeon loot, treasure hunts and most workshop goods. It is an approximation. Assumptions are listed in ASSUME; every price comes from the game data.
const fs = require('fs'), path = require('path'), vm = require('vm');
const dir = path.resolve(process.argv[2] || path.join(__dirname, '..', 'src')), code = fs.readdirSync(dir).filter(f => /^0[1-8].*\.js$/.test(f)).sort().map(f => fs.readFileSync(path.join(dir, f), 'utf8')).join('\n');
const sandbox = { console, document: { createElement: () => ({ getContext: () => ({}) }) }, localStorage: { getItem: () => null, setItem() { } } }; sandbox.window = sandbox;
const { G } = { G: vm.runInNewContext(code + `;({ITEMS,CROPS,FISH,BUGS,FORAGE,TREES,TOOLCOST,STORY,BUILDS,CRAFTS,PROJECTS:typeof PROJECTS==='undefined'?null:PROJECTS,HOUSES:typeof HOUSES==='undefined'?null:HOUSES,rent:typeof cityRent==='undefined'?null:cityRent,upkeep:typeof cityUpkeep==='undefined'?null:cityUpkeep,market:typeof marketRate==='undefined'?null:marketRate,TM:typeof TOOLMATS==='undefined'?{}:TOOLMATS,BOARDPAY:typeof BOARDPAY==='undefined'?[1.9,60,3]:BOARDPAY})`, sandbox) };
const ASSUME = { days: 672, tiles: [22, 34, 52, 78, 110, 150, 190, 240, 300, 350, 400], catches: 8, forage: 7, bugs: 3, skillPerDay: .075, care: .85 };
// how full the day is, how well crops are chosen, how much is processed, how well fields are tended
const STYLES = { casual: { work: .45, pick: .35, craft: .3, care: .65, spendthrift: .25 }, steady: { work: 1, pick: 1, craft: 1, care: .85, spendthrift: 0 }, focused: { work: 1.25, pick: 1.2, craft: 1.5, care: .95, spendthrift: 0 }, 'near perfect': { work: 1.6, pick: 1.5, craft: 2.2, care: 1, spendthrift: 0 } };
let ST = STYLES.steady;
const P = id => G.ITEMS[id].p, avg = a => a.length ? a.reduce((x, y) => x + y, 0) / a.length : 0, SC = 'BSMH';
const FROM = { s: 0, m: 24, k: 60, c: 75, e: 150, x: 200, y: 260 }, MAPAT = [[0, 'beach'], [6, 'jungle'], [80, 'coral'], [150, 'ember'], [230, 'mist']], SEA = [[0, 'rom'], [25, 'olm'], [80, 'sc'], [150, 'st'], [230, 'vd']];
const at = (t, d) => t.filter(q => q[0] <= d).pop()[1];
function crop(d, gold, tiles) { // a sensible, not perfect, choice: middle of the better half
  const s = SC[Math.floor(d / 28) % 4], left = 28 - d % 28; const list = Object.values(G.CROPS).filter(c => (c.kind !== 'X' || d > 150) && FROM[c.src] <= d && c.seas.includes(s) && c.days < Math.max(left, 6) && c.cost * tiles * .4 < Math.max(gold, 120) && !(c.src === 'x' && tiles > 20 && d < 400)).map(c => { const span = Math.max(left - 1, c.days), n = c.re ? 1 + Math.floor((span - c.days) / c.re) : Math.max(1, Math.floor(span / c.days)); return { c, gross: n * c.sell / span, cost: (c.re ? c.cost : n * c.cost) / span }; }).filter(q => q.gross > q.cost).sort((a, b) => (a.gross - a.cost) - (b.gross - b.cost));
  return list.length ? list[Math.floor(list.length * Math.min(.97, (.62 + d / 1000) * ST.pick))] : { gross: 0, cost: 0, c: { cost: 0, sell: 1 } };
}
const matVal = a => (a || []).reduce((t, m) => { const [i, q] = m.split('*'); return t + P(i) * q * .6; }, 0); // most goods are gathered, so they count at 60%
function run(name, full) {
  ST = STYLES[name]; ASSUME.care = ST.care;
  const goals = [['First copper tool', 0, 1], ['Coop', G.BUILDS.coop.cost], ['Copper tools (4)', 0, 1, 4], ['Barn', G.BUILDS.barn.cost]]; const houses = G.HOUSES || [0, 10000, 35000, 100000, 300000];
  goals.push(['Iron tools (4)', 0, 2, 4], ['House 2', houses[1]], ['Gold tools (4)', 0, 3, 4], ['House 3', houses[2]], ['Cobalt tools (4)', 0, 4, 4], ['Processing shed', G.BUILDS.shed.cost], ['House 4', houses[3]], ['Orichalcum tools (4)', 0, 5, 4], ['Starmetal tools (4)', 0, 6, 4], ['House 5', houses[4]], ['Engine machines (4)', 0, 7, 4], ['Heavy machines (4)', 0, 8, 4], ['Titan machines (4)', 0, 9, 4], ['Dewa machine (1)', 0, 10, 1]);
  const mean = { f: [], w: [], a: [], c: [], t: [] }; let gold = 500, tier = 0, gi = 0, year = 0, seen = [], log = [], animals = 0, story = 0, idle = 0, big = 0; const storyDay = [1, 2, 3, 6, 5, 9, 11, 14, 20, 30, 45, 40, 38, 48, 60, 80, 85, 95, 115, 150, 155, 180, 230, 240, 330, 420];
  for (let d = 0; d < ASSUME.days; d++) {
    const sk = Math.min(16, d * ASSUME.skillPerDay), frac = Math.min(1, .55 + d / 60), tiles = Math.round(ASSUME.tiles[tier] * frac * Math.min(1.3, .3 + ST.work * .7)), ch = crop(d, gold, tiles), q = 1 + Math.min(.35, sk * .025);
    const art = Math.min(.9, Math.min(.55, Math.max(0, (d - 20) / 260)) * ST.craft), jam = Object.values(G.ITEMS).find(i => i.id === ch.c.id && i.jam), up = jam ? P(jam.jam) / P(ch.c.id) : 1.9; let farm = tiles * (ch.gross * q * ASSUME.care * (1 + art * (up - 1)));
    if (G.market) farm *= G.market(farm * 5 / 3, 1); farm -= tiles * ch.cost;
    const s = SC[Math.floor(d / 28) % 4], pool = [...at(SEA, d)].flatMap(l => Object.values(G.FISH).filter(f => f.loc === l && f.seas.includes(s) && !f.legend && f.diff <= 5 + sk * .9)), w = pool.map(f => Math.pow(1 / (f.diff + .5), 1.1)), fish = pool.length ? pool.reduce((a, f, i) => a + w[i] * P(f.id), 0) / w.reduce((a, b) => a + b, 0) : 0;
    const m = at(MAPAT, d), fo = avg(Object.values(G.FORAGE).filter(f => f.maps.includes(m)).map(f => P(f.id))), bu = Object.values(G.BUGS).filter(b => b.map === m).map(b => P(b.id)).sort((a, b) => a - b), bug = bu.length ? bu[Math.floor(bu.length * .35)] : 0;
    const mine = d > 8 ? 60 + sk * 55 : 0, wild = (fish * ASSUME.catches + fo * ASSUME.forage + bug * ASSUME.bugs) * .55 * ST.work + mine * .5 * ST.work;
    if (gi > 1 && d % 12 === 0 && animals < 14 && gold > 6000) { gold -= 2500; animals++; } const an = animals * 85, bd = G.BOARDPAY, board = (d > 3 ? .6 : 0) * Math.min(3, bd[2] || 1) * (90 * (bd[0] - 1) + bd[1]) / 1.5;
    const city = G.rent && year ? G.rent(year) - G.upkeep(year) : 0; const inc = (farm + wild + an + board + city) * (1 - ST.spendthrift); gold += inc; [['f', farm], ['w', wild + board], ['a', an], ['c', city], ['t', inc]].forEach(([k, v]) => mean[k].push(v)); const M = k => Math.round(avg(mean[k].slice(-28))); while (story < storyDay.length && storyDay[story] <= d) gold += G.STORY[story++][4].g;
    let bought = 0; for (let k = 0; k < 3 && gi < goals.length; k++) { const g = goals[gi], cost = g[1] || (G.TOOLCOST[g[2]] + matVal(G.TM[g[2]])) * (g[3] || 1), day = g[2] > 6 ? { 7: 150, 8: 210, 9: 300, 10: 420 }[g[2]] : g[2] ? [0, 8, 22, 45, 80, 160, 240][g[2]] : 0; if (gold >= cost * 1.12 && d >= day) { gold -= cost; if (g[2]) tier = Math.max(tier, (g[3] || 1) >= 3 ? g[2] : tier); seen.push([g[0], d + 1, cost, Math.round(cost / Math.max(1, inc))]); gi++; bought = 1; } }
    if (G.PROJECTS && d > 55) for (let k = 0; k < 1 && year < 100; k++) { const c = G.PROJECTS[year].cost + G.PROJECTS[year].mats.reduce((t, [i, q]) => t + P(i) * q * .6, 0); if (gold > c * 1.5 && (gi >= goals.length || c < (goals[gi][1] || G.TOOLCOST[goals[gi][2]] * (goals[gi][3] || 1)) * .35)) { gold -= c; year++; bought = 1; if (year % 10 === 0) seen.push(['New Senja year ' + year, d + 1, c, Math.round(c / inc)]); } }
    if (bought) idle = 0; else big = Math.max(big, ++idle); if ([0, 6, 13, 27, 55, 83, 111, 167, 223, 335, 447, 559, 671].includes(d)) log.push({ day: d + 1, tiles, field: M('f'), gathered: M('w'), animals: M('a'), city: M('c'), perDay: M('t'), purse: Math.round(gold), year });
  }
  if (full) { console.table(log); console.log('Steady player milestones: name, day reached, cost, days of income it costs'); seen.forEach(s => console.log('  ' + s[0].padEnd(24), String(s[1]).padStart(4), String(Math.round(s[2])).padStart(10), String(s[3]).padStart(5))); console.log('Not reached:', goals.slice(gi).map(g => g[0]).join(', ') || 'none', '| longest wait between purchases:', big, 'days'); }
  const day = n => (seen.find(s => s[0] === n) || [0, '-'])[1], L = n => log.find(l => l.day === n);
  return { player: name, 'coins day 7': L(7).purse, 'per day, day 28': L(28).perDay, 'per day, day 112': L(112).perDay, 'per day, day 336': L(336).perDay, 'copper set': day('Copper tools (4)'), 'gold set': day('Gold tools (4)'), 'starmetal set': day('Starmetal tools (4)'), 'city year at day 336': L(336).year, 'longest wait': big };
}
run('steady', true); console.log('\nSame game, four players:'); console.table(Object.keys(STYLES).map(s => run(s)));
