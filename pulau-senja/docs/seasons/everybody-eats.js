// Trial of ONE rule, not part of the game: the player takes exactly FOUR things (first THREE, then the owner wanted four) from the table and it must always become real food.
// Five years of ingredients, then they start again. The first line that fits wins, so special dishes stand on top and the last line catches everything.
// Run: node everybody-eats.js        the check        node everybody-eats.js 2        every dish of year 2 with examples
const YEARS = [
  { name: 'Simple food', things: 'bread rice potato egg fish tomato carrot greens flowers jam butter chilli', rules: `
jam+fish+rice Sticky sweet fish on rice|jam+fish+bread Sticky sweet fish buns|jam+fish+potato Sweet fish and chips|jam+fish Sticky sweet fish
fish+bread Fish sandwich|fish+potato Fish and chips|fish+rice+egg Fish fried rice|fish+rice Fish rice bowl|fish+egg Fish cakes|fish+tomato Fish in tomato sauce|fish Baked fish with vegetables
jam+bread+egg French toast with jam|jam+bread+butter Butter and jam toast|jam+bread+rice Bread and rice pudding|jam+bread Jam toast|jam+rice+egg Rice pancakes with jam|jam+rice Sweet rice pudding|jam+potato Potato pancakes with jam
jam+carrot Carrot cake|jam+egg Jam pancakes|jam+tomato Tomato jam tarts|jam+flowers Flower biscuits with jam|jam Jam tarts
bread+potato Stuffed potato bread|bread+rice Crispy rice balls|bread+egg Egg sandwich|bread+tomato Tomato toast|bread Garden sandwich
rice+potato Potato rice cakes|rice+egg Fried rice|rice+tomato Tomato rice|rice Garden rice bowl
potato+egg Potato omelette|potato+butter Buttery mashed potatoes|potato Roast potatoes and vegetables|egg+tomato Tomato omelette|egg Garden omelette
butter+carrot Glazed carrots|butter+tomato Tomato pie|butter Green pancakes|* Garden salad` },
  { name: 'Noodles and dumplings', things: 'noodles prawns mushroom cheese tomato basil egg peanuts lime spinach tofu chilli', rules: `
noodles+cheese+tomato Tomato and cheese pasta|noodles+cheese+mushroom Creamy mushroom noodles|noodles+cheese Cheesy noodles|noodles+peanuts+lime Peanut lime noodles|noodles+peanuts Crunchy peanut noodles|noodles+prawns+egg Fried prawn noodles
noodles+prawns Prawn noodles|noodles+tomato Tomato noodles|noodles+egg Egg noodles|noodles+mushroom Mushroom noodles|noodles+tofu Tofu noodles|noodles+spinach Green noodles|noodles Hot basil noodles
prawns+cheese Baked cheesy prawns|prawns+egg Prawn omelette|prawns+tofu Prawn and tofu dumplings|prawns+mushroom Prawn and mushroom dumplings|prawns+lime Lime prawns|prawns+peanuts Peanut prawns|prawns Prawn dumplings
cheese+egg Cheese omelette|cheese+tomato Stuffed tomatoes with cheese|cheese+mushroom Stuffed mushrooms|cheese+spinach Spinach and cheese dumplings|cheese Cheese dumplings
tofu+peanuts Tofu with peanut sauce|tofu+egg Tofu omelette|tofu+tomato Tofu in tomato sauce|tofu Crispy tofu dumplings
egg+mushroom Mushroom omelette|egg+spinach Spinach omelette|egg Folded egg pancake|mushroom Mushroom dumplings|peanuts Peanut dumplings|spinach Spinach dumplings|* Spicy tomato dumplings` },
  { name: 'The big oven', things: 'dough cheese tomato mushroom onion pumpkin apple berries potato olives egg honey', rules: `
dough+cheese+tomato Pizza|dough+cheese+mushroom Mushroom pizza|dough+cheese+olives Olive pizza|dough+cheese+onion Onion pizza|dough+cheese+potato Potato pizza|dough+cheese+honey Honey cheese pastry|dough+cheese+pumpkin Pumpkin and cheese pie|dough+cheese+egg Cheese quiche
dough+olives+onion Olive bread|dough+apple+berries Apple and berry pie|dough+apple Apple pie|dough+berries Berry pie|dough+pumpkin Pumpkin pie|dough+honey Honey bread|dough+egg Golden quiche|dough+mushroom Mushroom pie|dough+onion Onion tart|dough+potato Potato pie|dough Oven bread
apple+berries Baked apples with berries|apple+cheese Baked apples with cheese|apple+pumpkin Roast pumpkin and apple|apple+honey Honey baked apples|apple+egg Apple souffle|apple Roast apples and vegetables
berries+egg Berry souffle|berries+cheese Baked cheese with berries|berries+pumpkin Roast pumpkin with berries|berries+honey Berry crumble|berries Roast vegetables with berry sauce
pumpkin+cheese Stuffed pumpkin|pumpkin+egg Pumpkin souffle|pumpkin Roast pumpkin|potato+cheese Cheesy potato bake|potato+egg Potato and egg bake|potato Roast potatoes
cheese+egg Cheese souffle|cheese+tomato Baked tomatoes with cheese|cheese+onion Cheesy onion bake|cheese Baked cheese|egg+tomato Eggs baked in tomato|egg Oven omelette|* Oven roasted vegetables` },
  { name: 'Fire and smoke', things: 'flatbread corn fish prawns mushroom pepper onion pineapple cheese lime honey sweetpotato', rules: `
flatbread+fish+lime Fish wrap with lime|flatbread+fish Grilled fish wrap|flatbread+prawns Prawn wrap|flatbread+cheese Grilled cheese wrap|flatbread+corn Corn wrap|flatbread+mushroom Mushroom wrap|flatbread+pineapple Sweet pineapple wrap|flatbread+sweetpotato Sweet potato wrap|flatbread Smoky vegetable wrap
fish+prawns Sea grill plate|fish+lime Grilled fish with lime|fish+pineapple Fish and pineapple skewers|fish+honey Honey glazed fish|fish+corn Grilled fish with corn|fish Smoky fish skewers
prawns+lime Lime prawn skewers|prawns+pineapple Prawn and pineapple skewers|prawns+honey Honey prawns|prawns Smoky prawn skewers
corn+cheese Cheesy corn|corn+lime Corn with lime|corn+honey Honey corn|corn Grilled corn plate|cheese+pineapple Cheese and pineapple skewers|cheese+honey Grilled cheese with honey|cheese+sweetpotato Sweet potato with melted cheese|cheese+mushroom Cheesy mushrooms|cheese Grilled cheese skewers
sweetpotato+honey Honey sweet potato|sweetpotato Smoky sweet potatoes|pineapple+honey Honey pineapple|pineapple Sweet and smoky skewers|mushroom Mushroom skewers|* Grilled peppers and onions` },
  { name: 'All the sweets', things: 'sponge cream strawberry banana chocolate coconut lemon honey nuts mango cherry milk', rules: `
sponge+milk+honey Milk cake|sponge+chocolate+cherry Chocolate cherry cake|sponge+chocolate+banana Chocolate banana cake|sponge+chocolate Chocolate cake|sponge+cream+strawberry Strawberry cream cake|sponge+cream+mango Mango cream cake|sponge+cream Cream cake|sponge+lemon Lemon cake|sponge+coconut Coconut cake|sponge+nuts Nut cake|sponge+banana Banana bread|sponge+honey Honey cake|sponge+strawberry Strawberry roll|sponge+cherry Cherry cake|sponge Fruit cake
chocolate+banana Chocolate bananas|chocolate+strawberry Chocolate strawberries|chocolate+nuts Chocolate nut bar|chocolate+coconut Coconut chocolates|chocolate+cream Chocolate pudding|chocolate+milk Hot chocolate|chocolate Dark chocolate fruit
cream+banana Banana split|cream+milk Ice cream|cream+strawberry Strawberries and cream|cream+mango Mango pudding|cream+lemon Lemon cream|cream+cherry Cherry cream cup|cream Coconut honey cream
milk+banana Banana milkshake|milk+strawberry Strawberry milkshake|milk+mango Mango milkshake|milk+coconut Coconut pudding|milk Warm honey milk|nuts+honey Honey nut bar|nuts+coconut Coconut nut bites|nuts Fruit and nut plate
lemon+honey Honey lemon jelly|lemon Lemon fruit ice|coconut Coconut fruit bowl|honey Honey fruit salad|* Rainbow fruit salad` }];
const pick = (K, n, f = 0) => n === 0 ? [[]] : K.slice(f).flatMap((k, i) => pick(K, n - 1, f + i + 1).map(r => [k, ...r]));
const rulesOf = y => y.rules.trim().split(/[|\n]/).map(l => { const i = l.indexOf(' '); return [l.slice(0, i) === '*' ? [] : l.slice(0, i).split('+'), l.slice(i + 1)]; });
const cook = (y, p) => (rulesOf(YEARS[y]).find(([need]) => need.every(k => p.includes(k))) || [])[1];
const N = 4; let mixes = 0, bad = 0; const every = new Set();
YEARS.forEach((Y, y) => { const K = Y.things.split(' '), R = rulesOf(Y), L = pick(K, N), got = {};
  for (const [need] of R) for (const k of need) if (!K.includes(k)) console.log('unknown thing', k, 'in year', y + 1);
  for (const p of L) { const d = cook(y, p); if (!d) bad++; else (got[d] = got[d] || []).push(p); } mixes += L.length; for (const d in got) { if (every.has(d)) console.log('twice:', d); every.add(d); }
  const never = R.map(r => r[1]).filter(d => !got[d]); console.log(`year ${y + 1} ${Y.name}: ${K.length} things, ${L.length} mixes, ${Object.keys(got).length} dishes${never.length ? ', never made: ' + never.join(', ') : ''}`);
  if (+process.argv[2] === y + 1) for (const d in got) console.log(String(got[d].length).padStart(4), d.padEnd(36), got[d].slice(0, 5).map(p => p.join('+')).join('   ')); });
const all = n => { let s = 0; for (let i = 1, c = 1; i <= n; i++) { c = c * (12 - i + 1) / i; s += c; } return s; };
console.log(`together: ${mixes} mixes, ${every.size} dishes, mixes without a dish: ${bad}`); console.log(`for one year, if the player may take any number: 1 to 4 things ${all(4)} mixes, 1 to 12 things ${all(12)} mixes`);
module.exports = { YEARS, cook };
