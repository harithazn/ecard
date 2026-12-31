// Trial of ONE rule, not part of the game: whatever the player takes from the table, it must become real food.
// Run: node everybody-eats.js        shows the check and some examples
const TABLE = { // first spring: simple things only. what: who brought it
  bread: 'Elder Henry', rice: 'Granny Joy', potato: 'Miles', egg: 'Finn', fish: 'Captain Bala', tomato: 'Talia', carrot: 'Dr. Anjali',
  greens: 'Old Moss', flowers: 'Jasmine', jam: 'Auntie Rosie', butter: 'Benny', chilli: 'Ravi' };
const VEG = ['tomato', 'carrot', 'greens', 'flowers'];
// The kitchen always has flour, oil and salt. That is why nothing can go wrong.
function cook(p) {
  const h = k => p.includes(k), veg = VEG.filter(h), v = veg.length, sweet = h('jam'), carbs = ['bread', 'rice', 'potato'].filter(h); let d;
  if (h('fish')) d = sweet ? 'Sticky sweet fish' + (h('rice') ? ' on rice' : h('bread') ? ' buns' : h('potato') ? ' and chips' : '')
    : h('bread') ? 'Fish sandwich' : h('potato') ? 'Fish and chips' : h('rice') ? (h('egg') ? 'Fish fried rice' : 'Fish rice bowl') : h('egg') ? 'Fish cakes' : v ? 'Baked fish with vegetables' : 'Pan-fried fish';
  else if (carbs.length > 1) d = h('potato') && h('bread') ? (sweet ? 'Potato waffles with jam' : 'Stuffed potato bread') : h('potato') ? (sweet ? 'Crispy rice cakes with jam' : 'Potato rice cakes') : sweet ? 'Bread and rice pudding' : 'Crispy rice balls';
  else if (h('bread')) d = sweet ? (h('egg') ? 'French toast with jam' : v ? 'Sweet and fresh open sandwich' : 'Jam toast') : h('egg') ? (v ? 'Egg sandwich' : 'Egg on toast') : v ? 'Garden sandwich' : 'Crispy golden toast';
  else if (h('rice')) d = sweet ? 'Sweet rice pudding' : h('egg') ? 'Fried rice' : v ? 'Garden rice bowl' : 'Golden rice';
  else if (h('potato')) d = sweet ? 'Potato pancakes with jam' : h('egg') ? 'Potato omelette' : v ? 'Roast potatoes and vegetables' : 'Mashed potatoes';
  else if (h('egg')) d = sweet ? (h('carrot') ? 'Carrot cake' : 'Jam pancakes') : v ? 'Garden omelette' : 'Fluffy omelette';
  else if (sweet) d = h('carrot') ? 'Carrot cake' : h('flowers') ? 'Flower biscuits with jam' : h('tomato') ? 'Tomato jam tarts' : h('greens') ? 'Green pancakes with jam' : 'Jam tarts';
  else if (v > 1) d = 'Garden salad'; else d = { tomato: 'Tomato pie', carrot: 'Glazed carrots', greens: 'Green pancakes', flowers: 'Flower fritters' }[veg[0]] || 'Flat bread';
  const extra = []; if (h('chilli')) extra.push('with a kick'); if (h('flowers') && !/Flower/.test(d)) extra.push('under flowers');
  return { d, full: d + (extra.length ? ' ' + extra.join(', ') : '') };
}
const K = Object.keys(TABLE), pick = (n, from = 0) => n === 0 ? [[]] : K.slice(from).flatMap((k, i) => pick(n - 1, from + i + 1).map(r => [k, ...r]));
let bad = 0; const names = {}, all = {}; for (const n of [2, 3, 4]) { const L = pick(n); for (const p of L) { const r = cook(p); if (!r.d || /undefined/.test(r.full)) bad++; (names[r.d] = names[r.d] || []).push(p); all[r.full] = 1; } console.log(n, 'things:', L.length, 'mixes'); }
console.log('mixes without a dish:', bad, '| different dishes:', Object.keys(names).length, '| with the extras:', Object.keys(all).length);
if (process.argv[2]) for (const d of Object.keys(names).sort()) console.log(String(names[d].length).padStart(4), d.padEnd(34), names[d].filter(p => p.length === 3).slice(0, 4).map(p => p.join('+')).join('   '));
module.exports = { TABLE, cook };
