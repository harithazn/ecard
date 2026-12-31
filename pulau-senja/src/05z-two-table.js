// ---------- Banana Creek 2: New Beginning. Five tables for five years, then they start again ----------
// The player takes exactly four things and it always becomes real food. The first line that fits wins, so special dishes stand on top and the last line catches everything.
// Checked by docs/seasons/everybody-eats.js: 2475 mixes, not one without a dish.
const TABLES = [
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
// thing : its picture : its colour : who brings it : what they say about it
const BROUGHT = [`
bread country_loaf d8a05a rosnah Forty minutes in the oven, and I sang to it. Do not laugh. It rises better.
rice milled_rice f4f0e0 budi Minister pulled the plough. I only held on.
potato potato c8a060 wan I grew two. This is the other one.
egg egg f4e4c8 aiman It is still warm! I carried it in my hat. The hen does not know.
fish tilapia 8ab0c0 laut It swam in with the tide and looked at me. I took that as a yes.
tomato tomato e8483a siti From my own window box. Not from the shop. The shop ones are for selling.
carrot carrot f08a30 teo A carrot. No charge. I do not feel well.
greens kangkung 5aac3a rimba These grew where the big tree fell. It would like you to have them.
flowers cosmos f0a0c8 melur You can eat them. People never believe me, so I ate one on the way.
jam strawberry_jam d83a50 nurul My mother's jar. The label is from before I was born. I checked the seal.
butter butter f8e07a dewi I dyed it yellow. It was already yellow. Now it is more yellow.
chilli red_chili e02a20 mei Two of them. If you put in both, stand back.`, `
noodles egg_noodles f0d080 ravi Pulled by hand this morning. One of them is four metres long. I will not say which.
prawns river_prawn f09070 lani They click. If you hold the pot to your ear it sounds like rain on a tin roof.
mushroom straw_mushroom c8b090 rimba The good ones. The other ones are also good, but only once.
cheese fresh_cheese f8d870 budi Minister's sister helped. She is not called Minister. She is called Susan.
tomato tomato e8483a siti They are a bit soft. So am I. Cook them.
basil mint 58b048 melur Rub it, then smell your hand. Tell me what it is like. I should like to know.
egg egg f4e4c8 aiman I brought TWO. I had two. Do not look at my pocket.
peanuts peanut c89858 teo Shelled by myself, in the dark, on a moving cart. That is why there is some cart in it.
lime lime a0d040 anjali Nobody on this island has had scurvy for eleven years. You are welcome.
spinach kangkung 3a8a3a hana There were eleven snails on it. I have found them all a new address.
tofu tofu f4f0e4 wan It tastes of nothing, dear, and it takes everything in. I have always liked that about it.
chilli red_chili e02a20 mei Same field as last time. It has had a year to think about it.`, `
dough wheat_flour e8d0a0 rosnah It has been rising since four o'clock. It has pushed the lid off twice. It WANTS to be something.
cheese fresh_cheese f8d870 kasim The cats have looked at it. Only looked. I stood next to it all night.
tomato tomato e8483a siti There is one that looks like Elder Henry. Please do not cut that one.
mushroom straw_mushroom c8b090 lampu I picked them in the DARK. All right, it was seven o'clock. But it was quite dark.
onion shallot c86a80 tuah Outside it is only dust. You take it off, and take it off. Then you cry. Then it is sweet.
pumpkin pumpkin f0903a jaya It was holding a door open. It has done good work.
apple apple d84a3a hana A worm has had some of the big one. She says that it is very good.
berries wild_raspberry 8a3a8a suri I counted them. There were four hundred. Then I counted them again and there were three hundred and sixty. That is a mystery.
potato potato c8a060 wan I grew three this year. I am getting ambitious.
olives olives 6a7a3a nurul They have been eating these for six thousand years, and nobody has ever liked the first one.
egg egg f4e4c8 aiman This one is a BIG egg. She made a face.
honey honey f0a830 kai A bee guy owed me a favour. I taught the bee guy to surf. The bees did not come.`, `
flatbread butter_roti e8c890 ravi You throw it. It lands on your hand, if you are good. If you are not, it lands on Gus.
corn sweet_corn f8d040 jaya Straight on the fire. No pan, no plate, no discussion.
fish tilapia 8ab0c0 laut Low tide, ten past six. It was waiting in a puddle, like somebody who has missed a bus.
prawns river_prawn f09070 kai Caught them with my feet. Long story. Bad story, actually. Sore story.
mushroom straw_mushroom c8b090 rimba They came up in a ring. I asked first.
pepper bell_pepper e85a3a dewi I chose it for the colour. I have no idea what it tastes like.
onion shallot c86a80 anjali For the heart. Also for the soup. But mainly for the heart.
pineapple pineapple f8c83a harun It bit me. In seventy years it is the only fruit that I respect.
cheese fresh_cheese f8d870 budi Put it near the fire, not in it. I have lost good cheese that way.
lime lime a0d040 siti One lime. I had two. I needed the other one for something, and it is private.
honey honey f0a830 hana They said I may have this much. They were quite clear about it.
sweetpotato sweet_potato e08a5a wan You bury it in the ashes and forget about it. Then somebody remembers. It is always me.`, `
sponge bahulu f0d090 rosnah It is so light that I had to put a plate on it.
cream buffalo_cream fdf6e4 budi Off the top, first thing, while Minister was looking the other way.
strawberry strawberry e83a4a melur These four are the best ones. I kept the very best one. I am only human.
banana banana f8d848 kasim One of the cats sleeps on them. They are quite warm.
chocolate cocoa_powder 6a3a20 tukang For the brain! I have been awake since Tuesday! Is it still Tuesday?
coconut coconut fdfaf0 kai Fell next to me while I was asleep. THIS close. We are friends now, me and this coconut.
lemon lemon f8e84a anjali If your eyes do not close when you bite it, come and see me on Monday.
honey honey f0a830 lani Listen to it when you pour it. Nothing else in the world is that slow.
nuts peanut b8804a suri I opened them all with a hammer. Old Cog's hammer. He is still looking for it.
mango mango f8a83a teo Best mango on the island, forty coins. No. No! It is a present. Take it quickly.
cherry cherries c82a3a dewi They come in twos. I like a thing that has decided not to be alone.
milk cow_milk fafafa wan For somebody's bones. Mine have made their minds up.`].map(t => t.trim().split('\n').map(l => { const [k, pic, c, who, ...w] = l.split(' '); return { k, pic, c, who, say: w.join(' ') }; }));
const MAYORGIFT = ['a framed photograph of himself. He has signed it.', 'forty balloons. They say BARNABY. They are not blown up.', 'a very large pair of scissors, for ribbons. There is no ribbon.', 'the same framed photograph. In this one he is looking the other way.', 'a voucher for a voucher.'];
const TABLERULES = TABLES.map(y => y.rules.trim().split(/[|\n]/).map(l => { const i = l.indexOf(' '); return [l.slice(0, i) === '*' ? [] : l.slice(0, i).split('+'), l.slice(i + 1)]; }));
const cookFour = (y, L) => TABLERULES[y].find(([need]) => need.every(k => L.includes(k)))[1];
// four things that are only on this table
Object.assign(DISHART, {
  apple: a => a.e(12, 14, 9, 8.6, 'd84a3a').e(9, 10, 2.4, 1.8, 'f8a08a', 1).l(12, 7, 13, 2, '6a4226', 1.6).b(13, 4, -.4, 6, 2, '5aaa3a').d(11, 6, '8a2a20', 2),
  olives: a => a.many([[8, 14], [16, 15], [12, 9]], (q, v) => q.e(v[0], v[1], 4.4, 5, '7a8a3a').d(v[0] - 1.6, v[1] - 2.6, 'c8d88a', 1.6).d(v[0], v[1] - 4.4, '4a5222', 1.6)).b(14, 5, -.6, 9, 1.6, '6a9a4a').b(10, 5, -2.5, 8, 1.6, '7aaa5a').l(12, 9, 13, 2, '6a4a2a'),
  lemon: a => a.e(12, 13, 9.4, 7, 'f8e04a').e(21, 11.6, 2, 1.8, 'e8c83a').e(3, 14.4, 1.8, 1.6, 'e8c83a').e(8, 10, 2.8, 1.6, 'fffac0', 1).b(20, 8, -1, 6, 1.8, '5aaa3a'),
  cherries: a => a.c(9, 12, 9, -1.5, -.1, '6a8a3a', 1.2).l(15, 14, 13, 3, '6a8a3a').e(8, 17, 4.6, 4.4, 'c82a3a').e(16.4, 17, 4.6, 4.4, 'd83a4a').d(6, 14.6, 'ffb0b0', 1.6).d(14.6, 14.6, 'ffb0b0', 1.6).b(13, 3, .3, 7, 2, '5aaa3a'),
});
const TABLEPIC = {}, tablePic = id => TABLEPIC[id] || (TABLEPIC[id] = !ITEMS[id] && DISHART[id] ? (() => { const q = new Px(26, 26); DISHART[id](new Pen(q, 1, 1, 1), q); return q.out(-2.8).canvas(); })() : icon(id));
// a picture for every dish: the shape comes from its name, the colours from what is really in it
const DISHKIND = [[/pizza/i, 'pizza'], [/milkshake|hot chocolate|honey milk/i, 'glass'], [/skewer|chocolate (straw|banan)/i, 'skewer'], [/wrap/i, 'wrap'], [/dumpling|buns|balls|bites/i, 'dump'], [/noodle|pasta/i, 'noodle'], [/sandwich|toast/i, 'toast'], [/pie|tart|quiche/i, 'pie'], [/cake(?!s)|roll|banana bread|pastry/i, 'cake'], [/pudding|cream|\bice\b|jelly|souffle|split|cup|crumble/i, 'cup'], [/omelette|pancake|flour/i, 'fold'], [/bread|bar|biscuit|cakes|chocolates|dark chocolate/i, 'loaf'], [/fish|prawn|sea grill/i, 'fish'], [/rice/i, 'rice'], [/salad|greens/i, 'bowl'], [/corn/i, 'corn'], [/./, 'plate']];
function fourPic(name, cs) {
  const q = new Px(26, 26), a = new Pen(q, 1, 1, 1), [c, d, e, f] = cs, top = (x, y, rx, ry, n = 14, s = 1.8) => bitsB(a, x, y, rx, ry, cs, n, s);
  ({ pizza: () => { a.e(12, 13, 11, 9.4, 'd8a05a').o(12, 12.6, 9, 7.6, 'e85a34').o(12, 12.2, 8, 6.6, 'f8d870'); top(12, 12, 7, 5.6, 16, 2.2); a.l(12, 4, 12, 21, 'e0a850').l(3, 13, 21, 12, 'e0a850'); }, glass: () => { cupA(a, 'tall', c, tone(d, 1.4)); a.l(15, 9, 19, 0, 'e84a5a', 1.6); }, skewer: () => { plateA(a); for (const y of [10, 14.6]) { stickB(a, 1, y + 3, 23, y - 1); cs.forEach((k, i) => a.e(5.4 + i * 4.6, y + 1.6 - i * .8, 2.5, 2.4, k)); } }, wrap: () => { boardA(a); a.b(3, 17, -.35, 20, 5, 'e8c890', 'w').b(5, 16, -.35, 6, 3, c, 'w'); top(7, 14, 3, 3, 9, 1.6); a.l(12, 10, 15, 16, 'b8905a').l(16, 9, 19, 14, 'b8905a'); },
    dump: () => { a.e(12, 17, 11, 5, 'c89a5a').o(12, 15.6, 9.4, 3.6, 'e8c890'); a.many([[7, 14], [16.4, 14.4], [11.6, 10.6]], (p, v, i) => p.e(v[0], v[1], 4.4, 3.6, 'f8f0dc').l(v[0] - 2, v[1] - 2.4, v[0] + 2, v[1] - 2.8, 'd8c8a0').d(v[0] - .6, v[1] - 3.6, cs[i], 2)); steamB(a); }, noodle: () => { noodB(bowlA(a, 'c84a3a', 'e8b858', 'f8e0a0'), 12, 9.6, 8, 3.6, 'f4d078'); top(12, 8, 6, 2.6, 11, 2); steamB(a); }, toast: () => { plateA(a).p([3, 9, 15, 5, 20, 10, 8, 15], 'e0a860', 0).p([3, 9, 8, 15, 20, 10, 20, 13, 8, 19, 3, 12], 'b87434', 0).p([5, 9, 14, 6.4, 17.6, 10, 8.6, 13], c, 0); top(11, 9.6, 4.6, 2, 9, 1.6); },
    pie: () => { a.e(12, 16, 11, 6.4, 'c8843a').o(12, 13.6, 10.4, 5.6, 'e0a050').o(12, 13.4, 8.4, 4.2, c); for (let i = -2; i < 3; i++) a.l(12 + i * 3.6 - 3, 9.8, 12 + i * 3.6 + 3, 17, 'f0c070', 1.4); top(12, 13.4, 6.6, 3, 8, 1.6); }, cake: () => { cakeB(a, ['f0d090', tone(d, .8), 'f0d090', tone(e, .6)], tone(c, .5)); bitsB(a, 13, 6.6, 7, 1.8, [f, d, 'ffffff'], 8, 1.8); }, cup: () => { a.p([5, 9, 19, 9, 16, 18, 8, 18], 'dff0f6').p([6, 11, 18, 11, 15.4, 17, 8.6, 17], tone(c, .4)).l(12, 18, 12, 21, 'c8e4f0', 2).o(12, 22, 5.4, 1.4, 'd8eef6').e(9, 8, 3.6, 3.2, tone(d, .7)).e(15, 8, 3.6, 3.2, tone(e, .5)).e(12, 5, 3.4, 3.2, 'fff8ec').d(12, 1.6, f, 2); },
    fold: () => { plateA(a).p([2, 15, 7, 8, 17, 8, 22, 15, 17, 18.6, 7, 18.6], 'ffd050').l(3, 15, 21, 15, 'e8a030').l(5, 12, 10, 9, 'fff0a0'); top(12, 16, 8, 1.6, 12, 1.8); }, loaf: () => { boardA(a); a.e(10, 12, 8.6, 5.4, 'd89a50').l(5, 9, 8, 13, 'f8d890', 1.4).l(9, 8, 12, 13, 'f8d890', 1.4).l(13, 9, 16, 13, 'f8d890', 1.4).e(20, 15, 3, 3.6, 'f8e0a8'); bitsB(a, 20, 15, 2, 2.4, cs, 5, 1.4); }, fish: () => { fishB(plateA(a), 12, 13, 10, 'c88a5a'); top(12, 17, 8, 1.8, 12, 1.8); limeB(a, 20, 10, 2.2); }, rice: () => { riceB(bowlA(a, '4a7ac8', 'e8e6d8', 'f4f8ff'), 12, 8.4, 8); top(12, 7, 6, 3.6, 12, 2); steamB(a); },
    bowl: () => { pileB(bowlA(a, 'c8905a', '4a9a34'), 12, 9, 8, '6ac43a', 11); top(12, 8, 7, 3, 12, 2.2); }, corn: () => { plateA(a); for (const y of [11, 16]) a.b(3, y, -.1, 18, 3.4, 'f8c83a', 'w'); top(12, 13, 8, 3.4, 10, 1.6); }, plate: () => { plateA(a, 'd8c0a0'); cs.forEach((k, i) => a.e(7 + i % 2 * 8 + (i > 1 ? 1 : 0), 11.4 + (i > 1 ? 4.4 : 0), 4.2, 2.8, k)); herbB(a, 12, 12); } }[DISHKIND.find(([r]) => r.test(name))[1]])();
  return q.out(-2.8).canvas();
}
