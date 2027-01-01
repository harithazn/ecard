// ---------- item database: compact tables expanded into ITEMS ----------
const ITEMS = {}, CROPS = {}, TREES = {}, FISH = {}, BUGS = {}, FORAGE = {}, GEMS = {}, ARTIFACTS = {}, DISHES = {}, CRAFTS = {}, MACHINES = {}, WEAPONS = {}, HATS = {}, CHARMS = {}, BOOTS = {}, DROPS = {}, FURN = {}, BOOKS = {};
const rows = s => s.trim().split('\n').map(l => l.trim()).filter(l => l && !l.startsWith('//')).map(l => l.split('|'));
function item(n, cat, price, art, desc, extra) {
  const id = (extra && extra.id) || slug(n);
  if (ITEMS[id]) { console.warn('duplicate item', id); }
  return ITEMS[id] = Object.assign({ id, n, cat, p: Math.max(1, Math.round(price)), art, d: desc || '', src: '' }, extra);
}
// Name|kind|shape|c1|c2|seasons|days|regrow|seed cost|sell|plant form|seed source|description
// kinds: V veg, F fruit, L flower, G grain, S spice, X special. sources: s store, c Coral Isle, e Ember Isle, x rare finds
const RANKS = { Common: '6a8a4a', Uncommon: '3a8a8a', Famous: 'c08a1e', Infamous: '8a3a6a', Endangered: 'c8503a', Fantasy: '6a5ad0', Mythic: 'd8432f' };
const REQ = { // stubborn crops and what they insist on
  thirst: ['Withers if it goes one day without water.'], rich: ['Only grows in soil with rich or star fertilizer.'], friend: ['Only grows beside another planted crop.'], lone: ['Only grows with nothing planted within two tiles.'], storm: ['Only grows on days of rain, or when watered with star fertilizer.'],
};
rows(`
Kangkung|V|leaf|3a5|7c6|BSMH|3|0|15|28|leafy|s|Water spinach that will grow almost anywhere you drop it.
Bok Choy|V|leaf|4a4|efd|BH|4|0|25|45|leafy|s|Crisp white stems and spoon-shaped leaves.
Long Bean|V|long|5b4|3a3|BS|8|3|50|32|vine|s|A bean that forgot when to stop growing.
Okra|V|long|6a4|4a3|S|7|3|55|38|bush|s|Slice it and it turns into little green stars.
Birds Eye Chili|V|chili|e32|2a3|SM|6|2|45|24|bush|s|Small enough to look harmless. It is lying.
Red Chili|V|chili|d22|3a3|BS|7|3|60|42|bush|s|The backbone of every good sambal.
Bell Pepper|V|pepper|f93|3a3|S|8|4|70|60|bush|s|Sweet, crunchy and not one bit spicy.
Eggplant|V|long|739|3a3|MH|6|4|45|50|bush|s|Glossy purple and happiest in hot sambal.
Winged Bean|V|long|7c5|5a4|M|8|3|60|44|vine|s|Four frilly wings and no ability to fly.
Bitter Gourd|V|gourd|6b4|8d6|SM|9|0|60|120|vine|s|Grandparents love it. Children negotiate.
Bottle Gourd|V|gourd|9c6|7a4|S|10|0|75|150|vine|s|Dried ones make fine water flasks.
Cucumber|V|long|4a4|7c6|BS|6|3|50|34|vine|s|Cool slices for hot afternoons.
Pumpkin|V|pumpkin|e83|5a3|H|12|0|110|290|vine|s|The heavyweight champion of the harvest table.
Taro|V|tuber|967|b9a|M|10|0|60|140|leafy|s|Grows faster near water. Purple flecks inside.
Cassava|V|tuber|853|a74|BSMH|9|0|35|90|bush|s|Tough, patient, and feeds a whole kampung.
Sweet Potato|V|tuber|c54|a43|SH|7|0|45|95|leafy|s|Best roasted in the ashes of a beach fire.
Purple Yam|V|tuber|84a|639|H|10|0|80|185|vine|s|Turns every dessert a royal violet.
Sweet Corn|V|corn|fd4|5a3|SH|11|4|120|62|stalk|s|Knee-high by midday, or so it feels.
Tomato|V|round|e43|3a3|BS|8|4|50|48|bush|s|The argument about fruit or vegetable continues.
Cherry Tomato|V|berry|f54|3a3|B|7|3|65|32|bush|s|Rarely survives the walk back to the kitchen.
Red Amaranth|V|leaf|a35|d57|BM|4|0|20|38|leafy|s|Turns soup pink. Children approve.
Malabar Spinach|V|leaf|2a4|937|SM|5|3|35|24|vine|s|A climbing spinach that adores the heat.
Lotus Root|V|tuber|dcb|a97|M|9|0|70|165|lotus|s|Every slice looks like a flower window.
Daikon|V|root|eee|5a3|H|6|0|40|80|leafy|s|A radish the size of your forearm.
Carrot|V|root|f82|4a3|BH|5|0|30|58|leafy|s|Rabbits will find you.
Cabbage|V|cabbage|8c6|bd9|BH|9|0|80|170|leafy|s|Layer upon layer of quiet dignity.
Mustard Greens|V|leaf|6a3|ae7|H|4|0|22|42|leafy|s|Peppery leaves that wake up any broth.
Shallot|V|bulb|b46|d79|SH|6|0|35|68|leafy|s|Tiny onion, enormous smell.
Garlic|V|bulb|eed|cba|BH|6|0|40|76|leafy|s|Repels ghosts, vampires and conversation.
Onion|V|bulb|da5|b83|BS|6|0|35|66|leafy|s|The reason you are crying. Not the storyline.
Chayote|V|gourd|ad6|8b4|M|9|4|85|54|vine|s|A pear-shaped squash with a grumpy face.
Jicama|V|tuber|db8|b96|S|8|0|55|118|vine|s|Like an apple and a potato shook hands.
Water Chestnut|V|bulb|643|975|M|8|0|65|135|lotus|s|Crunchy no matter how long you cook it.
Mung Bean|V|bean|6a3|8c5|SM|5|2|30|18|bush|s|Sweet porridge starts here.
Soybean|V|bean|cb6|a94|BSMH|7|0|30|64|bush|s|Tofu, tempeh and soy sauce, all in one pod.
Peanut|V|bean|c95|a73|SH|7|0|40|82|bush|s|Satay sauce is not going to make itself.
Moringa|V|leaf|5b5|8d8|BSM|7|2|75|36|stalk|s|Tiny leaves with a very big reputation.
Fiddlehead Fern|V|curl|4a3|7c5|M|5|0|38|72|leafy|s|Pick them before they uncurl.
Bamboo Shoot|V|stalk|ca6|7a4|MH|8|0|70|155|stalk|s|Grows so fast you can almost hear it.
Rice|G|grain|dc7|ab5|MH|8|0|25|56|grass|s|One bowl of rice holds a season of rain.
Black Rice|G|grain|435|859|M|11|0|70|160|grass|s|Once reserved for kings, now for breakfast.
Red Rice|G|grain|b54|a86|H|9|0|45|102|grass|s|Nutty, chewy and proud of it.
Sorghum|G|grain|b63|895|S|8|0|40|88|grass|s|Stands tall when the rain forgets to come.
Pearl Millet|G|grain|ed9|9a5|S|7|0|30|66|grass|s|Little grains that shine like beads.
Pineapple|F|pineapple|fb3|3a4|S|12|5|180|130|spiky|s|Wears a crown because it earned one.
Watermelon|F|melon|3a4|263|S|12|0|120|320|vine|s|Listen for the hollow knock.
Golden Watermelon|F|melon|eb3|b82|S|14|0|260|640|vine|c|Bright yellow, honey sweet and seldom shared.
Honeydew|F|round|cea|9c8|S|11|0|100|250|vine|s|Pale green sunshine.
Rock Melon|F|round|cc7|b96|SH|11|0|110|265|vine|s|The netting is prettier than most hats.
Strawberry|F|strawberry|e34|3a3|B|8|4|110|90|leafy|s|Highland cousins, lowland attitude.
Passion Fruit|F|round|638|fc5|SM|10|3|140|88|vine|s|Ugly wrinkles mean it is ready.
Red Dragon Fruit|F|dragon|e37|7b4|MH|13|4|230|165|cactus|s|Blooms for one night, then fruits like fireworks.
White Dragon Fruit|F|dragon|f69|dea|S|12|4|210|150|cactus|s|Mild, cool and full of tiny black stars.
Golden Dragon Fruit|F|dragon|fc3|dd6|H|15|5|420|310|cactus|c|The sweetest dragon guards its hoard well.
Banana|F|banana|fd4|7a3|BSMH|14|4|200|110|banana|s|Technically a giant herb. Do not tell the bananas.
Plantain|F|banana|9b4|683|BSMH|13|4|170|94|banana|s|A banana that insists on being cooked.
Papaya|F|papaya|f94|5a4|BSMH|12|4|190|112|palm|s|Breakfast on a tree, all year round.
Roselle|F|flower_bud|b24|733|MH|8|3|90|58|bush|s|Steeps into a drink as red as sunset.
Goldenberry|F|berry|fa3|cb8|BH|9|3|95|54|bush|s|Each berry comes in its own paper lantern.
Grapes|F|grape|74a|5a3|H|10|3|130|90|vine|s|They do not care what the climate chart says.
Horned Melon|F|spiky|f92|e60|S|10|0|150|350|vine|c|Looks like a small, friendly monster.
Snake Fruit|F|scaly|853|b74|SM|13|4|240|150|spiky|c|Scaly outside, crisp and sweet inside.
Sugarcane|G|stalk|8b4|c9a|BSMH|9|4|80|52|stalk|s|Chew a piece while you work. Everyone does.
Coffee Bean|S|berry|b32|3a3|BSM|10|2|180|36|bush|s|The true fuel of early mornings.
Tea Leaf|S|leaf|493|7b5|BSMH|9|2|140|40|bush|s|Two leaves and a bud, picked at dawn.
Vanilla Pod|S|pod|432|764|M|15|6|420|300|vine|c|Pollinated by hand on one patient morning.
Black Pepper|S|berry|343|5a3|SM|11|3|200|74|vine|s|Ships once crossed oceans for this.
Cardamom|S|bean|8b5|6a4|MH|11|4|240|115|leafy|c|Green pods that smell like holidays.
Ginger|S|ginger|dba|b97|BSMH|8|0|45|96|leafy|s|Good for colds, curries and courage.
Galangal|S|ginger|ecb|c88|SM|9|0|60|126|leafy|s|Looks like ginger, argues that it is not.
Turmeric|S|ginger|e92|b61|MH|9|0|60|128|leafy|s|Your fingers will be yellow until next week.
Lemongrass|S|stalk|bc7|8a5|BSMH|7|3|65|36|grass|s|Bruise the stalk to wake the scent.
Thai Basil|S|leaf|4a4|84a|BS|5|2|40|24|leafy|s|Purple stems and a liquorice whisper.
Mint|S|leaf|3b6|6e9|BM|4|2|35|20|leafy|s|Plant once, find it everywhere forever.
Coriander|S|leaf|5b4|9d7|BH|4|0|22|40|leafy|s|Half the village adores it. Half taste soap.
Pandan|S|spikyleaf|3a4|6c5|BSMH|7|3|70|42|spiky|s|The green perfume of a thousand cakes.
Betel Leaf|S|leaf|284|5a6|M|6|2|50|30|vine|s|Heart-shaped and offered to honoured guests.
Hibiscus|L|hibiscus|e33|fc4|BS|7|3|80|55|bush|s|The national show-off of tropical flowers.
Jasmine|L|daisy|fff|fe8|BM|6|2|75|42|bush|s|Opens after dark and fills the whole yard.
Marigold|L|puff|fa2|e72|SH|5|0|35|74|leafy|s|Strung into garlands by the thousand.
Purple Orchid|L|orchid|a4c|fde|B|11|4|220|150|leafy|s|Clings to anything, needs almost nothing.
Moon Orchid|L|orchid|eef|fbd|M|14|0|300|720|leafy|c|Glows faintly when nobody is looking.
Bird of Paradise|L|heliconia|f82|46c|S|12|4|250|170|leafy|c|Always looks about to take off.
Heliconia|L|heliconia|e43|fc3|M|10|3|170|105|leafy|s|Hummingbirds queue for this one.
Pink Lotus|L|lotus|f8b|fc5|M|9|0|110|235|lotus|s|Rises spotless out of the mud each morning.
Ixora|L|puff|f54|fa6|BSMH|7|3|85|50|bush|s|Children sip the nectar from every tiny tube.
Bougainvillea|L|puff|e3a|f8c|S|8|3|95|58|vine|s|The colour is all leaves. The flower is tiny.
Torch Ginger|L|torch|f57|c24|MH|10|3|180|112|leafy|c|A pink flame that ends up in good laksa.
Anthurium|L|anthurium|e24|fe6|B|9|0|120|250|leafy|s|Looks like polished plastic. Promise it is real.
Sunflower|L|sunflower|fc2|642|SH|8|0|90|190|stalk|s|Turns to greet the sun, then greets you.
Tuberose|L|spike|ffe|dca|H|8|0|85|176|leafy|s|A quiet flower with a very loud scent.
Butterfly Pea|L|hibiscus|45d|fe9|BSM|6|2|70|34|vine|s|Makes blue rice, blue tea and blue tongues.
Cosmos|L|daisy|f7b|fd4|H|6|0|50|102|leafy|s|A whole galaxy in one flower bed.
Cotton|X|cotton|fff|864|SH|9|3|100|60|bush|s|Soft clouds that grow on sticks.
Indigo|X|leaf|357|68a|S|8|3|95|56|bush|s|The blue heart of old batik.
Aloe Vera|X|spikyleaf|6b7|9da|BSMH|9|3|110|68|spiky|s|Snap a leaf and cool a sunburn.
Moonfruit|X|round|adf|eef|BSMH|18|6|2000|950|cactus|x|Only swells under a full moon. Tastes like quiet.
Emberfruit|X|round|f52|fd3|S|16|5|1800|860|bush|e|Warm to the touch, even at night.
Stormberry|X|berry|46d|fe5|M|14|3|1500|480|bush|e|Your tongue will tingle. Hair too.
Starlight Rice|X|grain|dff|8bf|MH|15|0|900|2100|grass|x|Threshed grains float for a second before they fall.
Coral Melon|X|melon|f78|fcb|S|17|0|1100|2600|vine|x|Grown from a seed that crossed the reef.
Ghost Pepper Lantern|X|chili|fa8|fff|H|14|4|1700|720|bush|e|The heat arrives a full minute later.
Sun Pearl Corn|X|corn|fff|fb4|S|15|5|1500|1050|stalk|x|Every kernel is a tiny polished pearl.
Rafflesia|X|rafflesia|c43|fda|M|21|0|1600|4200|leafy|x|The largest bloom on earth and the worst perfume.
Rainbow Pineapple|X|pineapple|f7a|5cd|S|18|7|2600|1500|spiky|x|Nobody knows who painted it.
First Seed Fruit|X|star|7ed|fff|BSMH|25|7|5000|2400|cactus|x|The fruit the island was named for, long ago.
Potato|V|tuber|c9a060|e8d0a0|BH|6|0|50|98|leafy|m|The most famous vegetable alive. It has not let that change it.|Famous
Wheat|G|grain|e8c050|b89038|SH|6|0|35|70|grass|m|Built half the world, one loaf at a time.|Famous
Avocado Squash|V|gourd|5a8a3a|e8e0a0|S|10|0|130|290|vine|m|Always unripe, then suddenly far too late.|Famous
Blueberry|F|berry|4a5ac8|3a8a4a|B|9|3|150|72|bush|m|Small, blue, and gone from the bowl already.|Famous
Lavender|L|spike|a080e0|6a8a5a|BS|8|3|130|78|leafy|m|Nobody has ever been angry in a lavender field.|Famous
Rose|L|puff|e03050|f07080|BSH|10|4|260|170|bush|m|Says what you were too shy to say. Has thorns about it.|Famous
Tulip|L|lotus|f05a78|ffe070|B|7|0|120|250|leafy|m|People once traded a house for one bulb.|Famous
Saffron|S|flower_bud|9a5ac0|f07020|H|12|0|600|1450|leafy|m|Three red threads per flower. Do not sneeze.|Famous
Cherry Plum|F|berry|c02848|5a9a3a|B|11|4|320|190|stalk|m|Two on one stem, like good friends.|Famous
Artichoke|V|scaly|7aa868|9a78b0|BH|11|0|190|430|spiky|m|A thistle that hired a good lawyer.|Famous
Wasabi|V|root|8ab868|5a9a48|BM|14|0|480|1180|lotus|m|Demands cold, clean running water and total silence.|Famous|thirst
White Truffle Spawn|V|round|e8dcc0|b8a888|H|16|0|900|2300|leafy|m|Pigs know. Pigs are not telling.|Famous|friend
Stinging Nettle|V|leaf|3a7a3a|7aa85a|BM|5|2|60|40|leafy|k|Hurts going in, heals going down.|Infamous
Deadly Nightshade|S|berry|2a1a3a|7a4a8a|M|10|3|420|230|bush|k|Admire it. That is all. Just admire it.|Infamous
Venus Flytrap|X|dragon|5aa84a|e05068|SM|12|4|650|380|leafy|k|It winks when a fly lands. You will learn to love that.|Infamous
Corpse Lily|L|torch|7a2a4a|c8b060|M|24|0|2600|7200|leafy|k|Blooms once in years and clears the whole valley.|Infamous|lone
Carolina Reaper|V|chili|d81a1a|5a8a2a|S|13|4|800|460|bush|k|The tail is a warning. The rest is a lawsuit.|Infamous
Wolfsbane|S|spike|5a4ac0|3a6a4a|MH|12|0|540|1260|leafy|k|Keeps wolves away. There are no wolves here. It works.|Infamous
Strangler Fig Vine|X|vine|6a8a4a|8a6a4a|M|15|5|760|520|vine|k|Hugs a little too long.|Infamous|lone
Stinky Bean|V|bean|8ac84a|5a8a2a|SM|8|3|110|74|vine|k|You will smell of petai until Thursday. Worth it.|Infamous
Blood Orange Pepper|V|pepper|b81a2a|f08030|S|12|4|600|340|bush|k|Cut one open at midnight and everybody screams.|Infamous
Jade Vine|L|heliconia|3ad0b0|2a8a8a|BM|18|6|1900|1150|vine|k|Real, nearly gone, and a colour no other plant dares.|Endangered|thirst
Golden Paphiopedilum|L|orchid|f0c83a|a84a3a|B|22|0|3200|8200|leafy|k|Takes fifteen years in the wild. Your soil is kinder.|Endangered|rich
Ghost Orchid|L|orchid|f4fff8|b8e0c8|SM|24|0|3800|9900|leafy|k|Hangs in the air with no leaves at all. Please do not blink.|Endangered|friend
Chocolate Cosmos|L|daisy|6a2028|c89048|H|14|5|1300|760|leafy|k|Extinct in the wild. Smells of dessert.|Endangered
Wild Cocoa Criollo|S|pod|d8a068|8a4a2a|MH|18|6|2200|1300|palm|k|The grandmother of all chocolate, down to a few trees.|Endangered|thirst
Heirloom Hill Rice|G|grain|c87ae0|8a5aa8|MH|13|0|520|1300|grass|k|One family kept this grain alive in a clay jar.|Endangered
Wild Banana Musa|F|banana|e87a9a|f4c0d0|BSMH|17|5|1400|720|banana|k|Pink, furry and full of seeds. Every banana came from her.|Endangered
Snow Lotus|L|lotus|f0faff|b0d0f0|H|21|0|3000|7800|lotus|k|Grows above the clouds. You will need to be stubborn.|Endangered|rich
Silver Sword|X|spikyleaf|d0dce8|f0f4ff|BSH|23|0|3400|8800|spiky|k|Lives fifty years, blooms once, then takes a bow.|Endangered|lone
Moon Cabbage|X|cabbage|a8c0f8|e8f0ff|BSMH|15|0|1600|3900|leafy|y|Opens leaf by leaf, one for each night.|Fantasy
Singing Bellflower|L|hibiscus|6ad0e8|f8f0a0|B|16|5|2100|1250|vine|y|Hums a little when it needs water. Off key.|Fantasy|thirst
Thunder Yam|X|tuber|5a4ae0|f8e850|M|18|0|2400|6300|vine|y|Only grows while the sky is shouting.|Fantasy|storm
Glass Pear|X|round|c8f4f8|80d8e8|SH|17|6|2600|1500|stalk|y|You can see the seed inside, thinking.|Fantasy
Dream Poppy|L|puff|d070f0|ffd8f8|BH|18|0|2500|6600|leafy|y|Sleep near it and it tells you where you left your keys.|Fantasy|friend
Candy Cloud|X|cotton|ffb0d8|b0e0ff|BSM|16|5|2300|1300|bush|y|Weighs less than nothing. Tie it down.|Fantasy
Dragon Scale Kale|X|scaly|2a9a6a|f0c040|MH|19|0|2800|7600|leafy|y|Chop it with respect.|Fantasy|rich
Phoenix Chili|X|chili|ff6a1a|ffe040|S|20|5|3600|1900|bush|y|Burns itself up each evening and is back by breakfast.|Fantasy
Mermaid Grapes|X|grape|3ad8d0|f0a0e0|SM|20|6|3400|1900|vine|y|They taste of the first swim of the year.|Fantasy|thirst
Clockwork Melon|X|melon|d8a848|8a5a3a|SH|22|0|4200|11500|vine|y|Ticks. Ripe at exactly noon.|Fantasy|lone
Starfall Pumpkin|X|pumpkin|4a3a9a|f8e080|H|24|0|5200|14500|vine|x|Whole constellations on the rind. One of them is new.|Mythic|rich
Worldroot|X|ginger|8ae0a0|5a3a2a|BSMH|28|0|8000|21000|leafy|x|Every plant on earth is a cousin of this one.|Mythic|lone
Eternal Lotus|X|lotus|ffd8f0|ffe890|BSMH|27|9|9000|6800|lotus|x|Has been about to close for three thousand years.|Mythic|thirst
Naga Pearl Rice|X|grain|a0fff0|ffd860|BSMH|26|0|7000|19000|grass|x|One grain feeds one family. The naga counts them.|Mythic|storm
Tree of Senja|X|star|ff9a5a|ffe8a0|BSMH|28|10|15000|12000|stalk|x|It is always sunset under its leaves. Nobody has ever grown two.|Mythic|friend
`).forEach(r => {
  const [n, kind, shape, c1, c2, seas, days, re, sc, sell, form, src, d, rk, req] = r, id = slug(n), rank = rk || ({ x: 'Mythic', e: 'Fantasy' })[src] || (+days > 11 || src === 'c' ? 'Uncommon' : 'Common');
  const catN = { V: 'veg', F: 'fruit', L: 'flower', G: 'grain', S: 'spice', X: 'special' }[kind];
  const srcTxt = { s: 'Seeds: Auntie Rosie\'s store', c: 'Seeds: Coral Isle trader', e: 'Seeds: Ember Isle trader', x: `Seeds: ${id === 'first_seed_fruit' ? 'one as a story gift, ' : ''}the Grand Pasar Malam (Monsoon 16, 3 rare seeds each year), deep dungeon chests, bosses, and Smugglers, Royal or Naga Maps`, m: 'Seeds: Merbau Market', k: 'Seeds: Dash, Driftwood Village jetty after dark', y: 'Seeds: Priya\'s laboratory in Merbau Port' }[src];
  item(n, catN, ECON.crop(+sell, +days, +sc), [shape, c1, c2], d + (req ? ' ' + REQ[req][0] : ''), { crop: 1, rank, src: 'Grow it in ' + seasonNames(seas) + '. ' + srcTxt, e: kind === 'L' ? 0 : Math.round(8 + Math.pow(sell, .82) * .5) });
  const seed = item(n + (['tuber', 'ginger', 'bulb'].includes(shape) ? ' Starter' : ' Seeds'), 'seed', sc / 2.2, ['seed', c1, c2, shape], `Plant in ${seasonNames(seas)}. Ripe in ${days} days${+re ? `, then again every ${re} days` : ''}.${req ? ' ' + REQ[req][0] : ''}`, { rank, grows: id, src: srcTxt, id: id + '_seeds' });
  CROPS[id] = { id, n, kind, seas, days: +days, re: +re, cost: +sc, sell: ECON.crop(+sell, +days, +sc), form, src, c1, c2, shape, seed: seed.id, rank, req };
});
// Name|shape|c1|c2|seasons|sapling cost|sell|source|desc
rows(`
Coconut|coconut|853|fff|BSMH|900|42|s|Drink it, eat it, grate it, burn the husk.
Mango|mango|fb3|e74|S|1600|110|s|Arguments start over who gets the seed.
Golden Mango|mango|fd3|fa2|S|6000|340|c|A single tree feeds a very jealous village.
Durian|durian|9a4|6a2|SH|3200|240|s|Forbidden in hotels. Worshipped everywhere else.
Emperor Durian|durian|dc4|a92|S|12000|680|c|Bittersweet, buttery and wildly overpriced.
Rambutan|hairy|e43|9b4|SM|1500|96|s|Has a better hairstyle than you do.
Mangosteen|mangosteen|536|fff|M|2200|155|s|The queen of fruit, stains included.
Longan|berry|b85|975|S|1400|88|s|Its name means dragon eye. It does look back.
Lychee|berry|e46|c35|B|1500|98|s|Peel one and it smells of roses.
Jackfruit|durian|ac4|7a3|SM|2600|210|s|One fruit, one wheelbarrow.
Cempedak|durian|ba5|984|M|2400|185|s|Best met inside hot, crispy batter.
Guava|round|9c5|cfa|BSMH|1300|78|s|Eat it hard, with salt and chili.
Pink Guava|round|bd6|f89|BH|1500|102|s|Plain jacket, bright pink lining.
Starfruit|star|ed4|bc3|BM|1800|130|s|Every slice makes a wish.
Lime|citrus|7c3|cf8|BSMH|1100|56|s|A squeeze fixes most problems.
Calamansi|citrus|bc3|fb4|BSMH|1100|52|s|Tiny citrus, gigantic personality.
Kaffir Lime|citrus|4a3|8c5|MH|1200|64|s|Bumpy fruit, but the leaves are the treasure.
Pomelo|citrus|cd7|f9a|H|2000|165|s|The biggest citrus hug on the island.
Mandarin|citrus|f93|fb5|H|1400|92|s|Give two for luck.
Avocado|avocado|474|dc7|B|1900|140|s|Blended with chocolate syrup, trust us.
Breadfruit|durian|8b5|ed9|S|1700|120|s|Fried, it really does taste like bread.
Tamarind|pod|964|742|H|1500|84|s|Sour enough to fold your face in half.
Soursop|durian|5a4|fff|M|1900|138|s|Spiky, soft and tangy like clouds with opinions.
Custard Apple|scaly|9b7|cdb|BH|1800|128|s|Scoop it with a spoon and close your eyes.
Sapodilla|round|a74|864|BS|1500|100|s|Tastes exactly like brown sugar.
Rose Apple|pear|f68|fbb|BS|1300|80|s|A crunchy bell full of rain water.
Langsat|berry|dc8|ba6|M|1400|86|s|Sweet, sour and gone before you notice.
Cacao|pod|b52|732|BSMH|2400|125|s|All chocolate begins as this odd lumpy pod.
Cashew Apple|cashew|e64|975|S|1700|118|s|The nut hangs outside like an afterthought.
Nutmeg|round|db7|a53|H|2600|190|c|Wars were fought for these little seeds.
Clove Bud|sprig|a43|5a4|SM|2500|175|c|Smells like a warm cupboard.
Cinnamon Bark|bark|a63|853|H|2800|205|c|Rolls itself up when it dries.
Island Fig|mangosteen|748|c46|BH|1600|108|s|Hornbills will compete with you for these.
Noni|scaly|cd9|ab7|BSMH|1200|60|s|Smells dreadful, but Granny Joy swears by it.
Miracle Berry|berry|e24|4a3|M|5200|260|c|Makes limes taste like candy for an hour.
Frangipani|daisy|fff|fc4|BSMH|1500|72|s|Tuck one behind your ear. Left means taken.
`).forEach(([n, shape, c1, c2, seas, sc, sell, src, d]) => {
  const id = slug(n), fl = n === 'Frangipani', st = src === 's' ? 'Saplings: Auntie Rosie\'s store' : 'Saplings: Coral Isle trader';
  item(n, fl ? 'flower' : 'fruit', +sell, [shape, c1, c2], d, { crop: 1, tree: 1, e: fl ? 0 : Math.round(12 + sell * .18), src: `Fruit tree, bears in ${seasonNames(seas)}. ${st}` });
  const sap = item(n + ' Sapling', 'seed', ECON.sapling(+sc, seas.length) / 2.5, ['sapling', c1, c2], `Needs clear ground around it. Bears fruit in ${seasonNames(seas)} after 20 days.`, { sapling: id, src: st, id: id + '_sapling' });
  TREES[id] = { id, n, seas, cost: ECON.sapling(+sc, seas.length), src, c1, c2, sapling: sap.id };
});
// processed goods, one real chain per produce
for (const it of Object.values(ITEMS).filter(i => i.crop)) {
  if (it.cat === 'fruit' || (it.cat === 'special' && !['cotton', 'indigo', 'aloe_vera', 'starlight_rice', 'rafflesia', 'ghost_pepper_lantern', 'sun_pearl_corn'].includes(it.id))) {
    it.jam = item(it.n + ' Jam', 'artisan', ECON.artisan(it.p, 2.1, 45), ['jar', it.art[1], it.art[2]], `Slow-cooked ${it.n.toLowerCase()} in a clay crock.`, { e: Math.round(it.e * 1.6), src: `Preserves Crock with ${it.n}` }).id;
    it.juice = item(it.n + ' Cordial', 'artisan', ECON.artisan(it.p, 2.6, 20), ['bottle', it.art[1], it.art[2]], `Pressed ${it.n.toLowerCase()} syrup. Add ice and sea breeze.`, { e: Math.round(it.e * 1.9), src: `Cordial Press with ${it.n}` }).id;
  } else if (it.cat === 'veg' || it.id === 'ghost_pepper_lantern' || it.id === 'sun_pearl_corn') {
    it.jam = item('Pickled ' + it.n, 'artisan', ECON.artisan(it.p, 2, 40), ['jar', it.art[1], it.art[2]], `Crunchy, sour and very hard to stop eating.`, { e: Math.round(it.e * 1.5), src: `Preserves Crock with ${it.n}` }).id;
    it.chips = item(it.n + ' Crisps', 'artisan', ECON.artisan(it.p, 2.3, 15), ['bag', it.art[1], it.art[2]], `Sun-dried, fried once, and gone in a minute.`, { e: Math.round(it.e * 1.4), src: `Drying Rack with ${it.n}` }).id;
  } else if (it.cat === 'flower') {
    it.oil = item(it.n + ' Essence', 'artisan', ECON.artisan(it.p, 2.8, 60), ['perfume', it.art[1], it.art[2]], `A drop of ${it.n.toLowerCase()} lasts all evening.`, { src: `Essence Still with ${it.n}` }).id;
    it.garland = item(it.n + ' Garland', 'artisan', ECON.artisan(it.p, 1.8, 40), ['garland', it.art[1], it.art[2]], `Hand-threaded and lovely as a gift.`, { src: `Garland Frame with ${it.n}` }).id;
  }
}
// Name|loc|seasons|time|difficulty 1-10|price|c1|c2|body
// loc: r river, l lake, o ocean, m mangrove, c caves, t temple, v volcano, s Coral reef, d Mist deep
rows(`
Tilapia|r|BSMH|a|1|32|9ab|cde|std
Climbing Perch|r|BM|a|2|45|785|bc9|std
River Catfish|r|MH|n|4|95|667|99a|cat
Snakehead|r|SM|a|5|120|453|897|long
Silver Barb|r|BSH|d|2|48|cdd|eff|std
Giant Gourami|r|BS|d|5|150|a87|dcb|tall
Kissing Gourami|r|BH|d|3|80|fba|fdd|tall
Mahseer|r|H|d|7|280|b94|ed8|std
Rasbora|r|BSMH|d|1|24|e75|fcb|mini
Glass Catfish|r|S|n|4|105|bde|eff|long
River Prawn|r|BSM|n|3|85|68a|adc|shrimp
Freshwater Eel|r|M|n|6|175|554|987|eel
Archerfish|r|S|d|4|110|cc9|332|stripe
Clown Loach|r|M|a|4|125|f93|222|stripe
Zebra Danio|r|B|d|1|28|78c|eef|mini
Featherback|r|H|n|6|190|bcc|666|tall
Tiger Barb|r|SH|d|2|56|eb4|332|stripe
Rainbow Snakehead|r|M|d|8|420|47c|f85|long
Common Carp|l|BSMH|a|2|42|b85|dc9|std
Koi|l|BH|d|5|220|fff|f63|std
Black Koi|l|H|n|7|380|334|a85|std
Lake Bass|l|BSH|a|3|78|694|bd8|std
Betta|l|BS|d|4|140|d25|46d|fancy
Walking Catfish|l|M|n|4|98|556|776|cat
Marble Goby|l|SM|n|5|165|876|cb9|std
Arowana|l|H|d|8|520|dd9|c94|long
Red Arowana|l|S|d|9|900|d43|fb6|long
Giant Snakehead|l|M|a|8|450|465|deb|long
Moonfish Carp|l|BSMH|n|6|230|bce|fff|round
Freshwater Crab|l|BSMH|a|2|55|a63|d96|crab
Apple Snail|l|M|a|1|30|864|cb7|snail
Highland Trout|l|B|d|5|155|9a8|e87|spot
Sardine|o|BSMH|a|1|26|79b|dee|mini
Anchovy|o|BSM|a|1|20|abc|eff|mini
Mackerel|o|BSH|d|3|68|478|cde|stripe
Red Snapper|o|SM|d|4|115|d54|fba|std
Grouper|o|BSMH|a|5|160|875|ba8|spot
Barracuda|o|S|d|7|260|89a|dee|long
Mahi Mahi|o|SB|d|7|290|3a7|ed4|tall
Yellowfin Tuna|o|SH|d|8|410|357|fd4|std
Bluefin Tuna|o|H|d|9|680|246|bcd|std
Squid|o|MH|n|4|120|e9b|fcd|squid
Octopus|o|BSH|n|6|210|b45|e89|octo
Flying Fish|o|S|d|4|108|57b|cef|fancy
Pomfret|o|BSMH|d|3|92|ccd|889|round
Stingray|o|SM|n|6|205|875|a97|ray
Flower Crab|o|BSMH|a|2|74|56a|bcd|crab
Mud Lobster|o|M|n|5|195|754|a86|shrimp
Tiger Prawn|o|BMH|n|3|96|896|343|shrimp
Sea Bream|o|BH|d|4|130|d9a|fcc|tall
Threadfin|o|M|a|5|145|bb9|fe9|std
Garfish|o|S|d|3|72|7ac|dff|eel
Milkfish|o|BS|a|3|64|bcd|fff|std
Sailfish|o|S|d|10|1100|248|9bd|sail
Hammerhead Pup|o|M|n|9|760|789|bcc|shark
Moon Jelly|o|SH|n|2|60|ccf|fff|jelly
Sea Cucumber|o|BSMH|a|1|58|643|864|slug
Cuttlefish|o|BH|n|5|170|a76|dba|squid
Spanish Mackerel|o|HB|d|6|215|58a|cdd|spot
Mudskipper|m|BSMH|d|3|70|776|59c|long
Barramundi|m|SM|a|6|235|9a9|ddc|std
Mud Crab|m|BSMH|n|4|180|475|8a7|crab
Mangrove Jack|m|S|d|6|200|a43|c76|std
Tarpon|m|BS|d|8|430|abc|eff|std
Scat|m|BH|d|3|84|ba6|543|spot
Mono Fish|m|S|d|3|90|dde|fd5|tall
Green Puffer|m|BM|a|4|115|9c4|343|puff
Horseshoe Crab|m|M|n|5|225|764|987|horse
Fiddler Crab|m|BSMH|d|1|40|46a|f73|crab
Saltwater Eel|m|H|n|6|210|665|ba9|eel
Banded Archer|m|M|d|5|150|ddb|443|stripe
Oyster|m|BSMH|a|1|62|998|ccb|clam
Blood Cockle|m|SM|a|1|45|c98|fdc|clam
Electric Ray|m|M|n|8|470|a84|fe5|ray
Crocodile Gar|m|H|n|9|720|564|897|long
Cave Tetra|c|BSMH|a|3|88|fbb|fdd|mini
Blind Cavefish|c|BSMH|a|4|135|ecc|fee|std
Crystal Guppy|c|BSMH|a|5|210|8df|dff|fancy
Lanternfish|c|BSMH|a|6|255|348|fe6|angler
Stone Loach|c|BSMH|a|5|170|777|aaa|spot
Bone Pike|c|BSMH|a|8|460|dcb|fff|long
Shadow Eel|c|BSMH|a|8|520|324|74a|eel
Glowshrimp|c|BSMH|a|4|160|6ec|cff|shrimp
Geode Crab|c|BSMH|a|7|390|969|e8f|crab
Echo Ray|c|BSMH|a|9|690|45a|9af|ray
Temple Koi|t|BSMH|a|6|310|fd5|e53|std
Jade Perch|t|BSMH|a|6|290|4a7|9eb|std
Idol Puffer|t|BSMH|a|7|360|da4|854|puff
Serpent Eel|t|BSMH|a|8|540|385|ec4|eel
Mosaic Angelfish|t|BSMH|a|7|430|3bc|f84|tall
Priest Jelly|t|BSMH|a|7|410|fdf|c6e|jelly
Drowned King Crab|t|BSMH|a|9|820|946|fc5|crab
Moss Ray|t|BSMH|a|8|610|574|ac6|ray
Ember Goby|v|BSMH|a|6|340|e52|fb3|mini
Magma Eel|v|BSMH|a|8|640|c31|fd3|eel
Obsidian Bass|v|BSMH|a|8|700|223|e53|std
Ash Flounder|v|BSMH|a|7|450|988|cbb|ray
Cinder Crab|v|BSMH|a|8|670|512|f72|crab
Phoenix Betta|v|BSMH|a|9|980|f61|fe5|fancy
Lava Lantern|v|BSMH|a|9|900|401|ff7|angler
Clownfish|s|BSMH|d|3|125|f72|fff|stripe
Blue Tang|s|BSMH|d|4|155|24c|fd3|tall
Parrotfish|s|BSH|d|5|205|3bb|f7a|std
Moorish Idol|s|SM|d|6|270|fe8|222|tall
Lionfish|s|MH|n|7|350|b43|fed|fancy
Seahorse|s|BSMH|d|4|190|fb5|c73|seahorse
Leafy Seadragon|s|H|d|8|580|8b4|ed6|seahorse
Mandarin Fish|s|M|n|7|395|26c|f73|fancy
Butterflyfish|s|BS|d|4|150|fd4|333|round
Porcupinefish|s|BSMH|a|5|180|cb8|765|puff
Napoleon Wrasse|s|S|d|9|850|389|6cb|tall
Blue Ringed Octopus|s|M|n|8|620|dc7|26d|octo
Giant Clam|s|BSMH|a|4|260|56b|9ce|clam
Spiny Lobster|s|BH|n|6|320|c54|fa7|shrimp
Reef Shark|s|SH|a|9|880|89a|dee|shark
Manta Ray|s|B|d|9|920|235|cde|ray
Sea Turtle Friend|s|BSMH|d|6|15|5a6|9c8|turtle
Oarfish|d|M|n|9|1200|cde|e45|eel
Coelacanth|d|BSMH|n|9|1350|347|9ac|spot
Dumbo Octopus|d|BSMH|a|7|640|fb7|fed|octo
Anglerfish|d|BSMH|n|8|780|433|7fe|angler
Ghost Shark|d|H|n|9|990|bcd|eff|shark
Vampire Squid|d|M|n|8|830|713|f66|squid
Barreleye|d|BSMH|a|7|560|465|9f9|round
Goblin Fish|d|S|n|8|740|c89|fcd|shark
Mist Marlin|d|SH|d|10|1600|78a|eff|sail
Glass Jelly|d|BSMH|n|6|480|aff|fff|jelly
`).forEach(([n, loc, seas, time, diff, price, c1, c2, body]) => addFish(n, loc, seas, time, +diff, +price, c1, c2, body));
rows(`
Old Man Tide|o|S|a|11|5000|468|fff|std|The grandfather of every fish off Sundown pier.
Naga Fingerling|r|M|a|11|6000|2a8|fd4|long|Elder Henry saw it once, in 1974.
Mirror Carp|l|B|a|11|5500|dff|fff|std|You can see tomorrow's weather in its scales.
Mangrove Phantom|m|H|n|12|7000|537|b8f|ray|A shadow that pulls back.
The Echo King|c|BSMH|a|12|8000|315|f8d|cat|Rules the still pools below floor fifty.
Lotus Leviathan|t|BSMH|a|12|9000|396|fbd|eel|The last guest of the drowned court.
Sunscale|v|BSMH|a|13|12000|fa2|fff|std|It swims in fire because water is boring.
Queen of the Reef|s|BH|a|12|10000|f6b|fe8|fancy|Every coral leans when she passes.
Tidemother|d|BSMH|a|14|20000|145|9ff|shark|The sea remembers her name. So will you.
`).forEach(([n, loc, seas, time, diff, price, c1, c2, body, d]) => { const f = addFish(n, loc, seas, time, +diff, +price, c1, c2, body); f.legend = 1; ITEMS[f.id].d = d; ITEMS[f.id].legend = 1; });
function addFish(n, loc, seas, time, diff, price, c1, c2, body) {
  const where = { r: 'rivers and the farm pond', l: 'the mountain lake', o: 'the sea off Sundown Beach', m: 'the mangrove', c: 'Echo Caves pools', t: 'Sunken Temple pools', v: 'Mount Ember lava pools', s: 'Coral Isle reef', d: 'the deep water of Mist Isle' }[loc];
  const when = time === 'a' ? 'at any hour' : time === 'd' ? 'by day' : 'after dark';
  price = ECON.fish(price, loc); const it = item(n, 'fish', price, ['fish', c1, c2, body], `Found in ${where}, ${when}, ${seasonNames(seas)}.`, { e: Math.round(10 + price * .06), src: `Fishing: ${where}, ${when}, ${seasonNames(seas)}` });
  return FISH[it.id] = { id: it.id, loc, seas, time, diff, trap: ['crab', 'clam', 'shrimp', 'snail'].includes(body) };
}
// Name|type|c1|c2|map|seasons|time|price
rows(`
Common Grass Butterfly|butterfly|fe7|fff|farm|BSMH|d|20
Common Mormon|butterfly|224|e55|farm|BS|d|45
Rajah Brooke Birdwing|butterfly|121|3d6|jungle|SM|d|420
Blue Morpho|butterfly|27e|135|jungle|S|d|260
Glasswing|butterfly|cde|a76|jungle|MH|d|180
Tailed Jay|butterfly|2b6|222|jungle|B|d|110
Leaf Butterfly|butterfly|853|b84|jungle|H|d|150
Paper Kite|butterfly|fff|333|beach|BS|d|90
Atlas Moth|moth|b52|fc7|jungle|MH|n|380
Luna Moth|moth|bf9|fd9|farm|S|n|210
Hawk Moth|moth|876|e87|village|BSMH|n|60
Lantern Bug|beetle|3a8|fd4|jungle|SM|n|230
Firefly|firefly|332|cf5|mangrove|BSMH|n|55
Rhinoceros Beetle|horn|321|643|farm|SM|n|120
Atlas Beetle|horn|232|575|jungle|S|n|290
Rainbow Stag|horn|2a8|c4d|jungle|M|n|540
Jewel Beetle|beetle|1b7|e64|mountain|S|d|160
Ladybird|beetle|e32|222|farm|BSH|d|25
Tortoise Beetle|beetle|fc4|ffe|farm|M|d|135
Scarab|beetle|568|adf|ember|BSMH|d|240
Violin Beetle|beetle|743|a86|jungle|H|n|330
Longhorn Beetle|beetle|a63|fd8|mountain|BM|n|95
Red Dragonfly|dragonfly|e33|fcc|mangrove|MH|d|50
Blue Dasher|dragonfly|48d|cdf|farm|M|d|48
Emerald Damselfly|dragonfly|2c8|dfe|jungle|B|d|85
Golden Darner|dragonfly|eb3|ffc|mountain|H|d|170
Orchid Mantis|mantis|fbd|fff|jungle|BM|d|310
Green Mantis|mantis|6b4|9e6|farm|SH|d|70
Dead Leaf Mantis|mantis|853|b75|jungle|H|d|200
Stick Insect|stick|785|564|jungle|BSMH|n|75
Giant Katydid|cricket|5a4|8d6|jungle|SM|n|130
Field Cricket|cricket|432|654|farm|BSH|n|28
Singing Cicada|cricket|674|dfe|village|S|d|65
Weaver Ant|ant|b52|d85|jungle|BSMH|d|22
Fire Ant|ant|d31|f73|ember|BSMH|d|90
Honeybee|bee|fb3|432|village|BS|d|35
Carpenter Bee|bee|347|89b|mountain|SH|d|78
Orchid Bee|bee|2b8|5de|coral|BSMH|d|220
Hermit Crab|hermit|d86|fca|beach|BSMH|a|40
Ghost Crab|hermit|eed|ccb|beach|BSMH|n|68
Coconut Crab|hermit|46a|97c|coral|BSMH|n|480
Banana Spider|spider|fc3|222|jungle|MH|a|125
Peacock Spider|spider|35c|f53|mountain|B|d|280
Giant Snail|snailbug|964|dc9|farm|M|a|30
Tree Snail|snailbug|fe8|f86|jungle|M|d|115
Centipede|pede|a42|fb4|mountain|M|n|140
Lava Moth|moth|f52|fd3|ember|BSMH|n|460
Coral Glider|butterfly|f7a|fdc|coral|SB|d|350
Mist Wisp Moth|moth|bdf|fff|mist|BSMH|n|900
Spirit Butterfly|butterfly|c9f|fff|mist|BSMH|d|1100
`).forEach(([n, type, c1, c2, map, seas, time, price]) => {
  const it = item(n, 'bug', ECON.bug(+price), ['bug', c1, c2, type], `Seen around ${MAPNAMES[map]}, ${time === 'a' ? 'day or night' : time === 'd' ? 'by day' : 'after dark'}.`, { src: `Catch with a net: ${MAPNAMES[map]}, ${time === 'n' ? 'night' : time === 'd' ? 'day' : 'any time'}, ${seasonNames(seas)}` });
  BUGS[it.id] = { id: it.id, map, seas, time, type, c1, c2 };
});
// Name|shape|c1|c2|map|seasons|price|desc
rows(`
Wild Pegaga|leaf|5b4|8d6|farm,village|BM|22|Penny-sized leaves for a bitter, healthy salad.
Wild Ginger Flower|torch|f67|d35|jungle|BS|55|Bright cone hiding at ankle height.
Straw Mushroom|mushroom|a87|dcb|jungle|M|60|Pops up overnight after rain.
Oyster Mushroom|mushroom|ccb|eed|jungle|MH|75|Grows in shelves on fallen trunks.
Ghost Fungus|mushroom|bfd|efe|jungle|M|140|Glows a soft green once the lanterns are out.
Termite Mushroom|mushroom|cb9|876|mountain|M|165|Farmed underground by very small farmers.
Wood Ear|mushroom|543|765|mangrove|MH|58|Rubbery, crunchy and oddly good in soup.
Red Cap|mushroom|d33|fff|jungle|H|90|Pretty. Do not eat this one raw.
Wild Honeycomb|honeycomb|fb3|c72|jungle|BS|130|The bees have been informed.
Rattan Cane|stalk|b85|864|jungle|BSMH|40|Bends into chairs, baskets and cradles.
Jungle Vine|vine|4a3|6b5|jungle|BSMH|25|Strong enough to swing on. Usually.
Pitcher Plant|pitcher|7b4|b35|jungle,mountain|SM|115|Half flower, half lunchbox.
Bamboo Fungus|mushroom|ffd|cb8|jungle|B|180|Wears a white lace skirt.
Agarwood Chip|bark|432|754|jungle|H|320|Burns with a scent worth more than gold.
Damar Resin|goo|eb5|fd9|jungle|SH|85|Tree amber that once sealed every boat.
Wild Raspberry|berry|d35|3a3|mountain|BS|48|Scratches included at no extra cost.
Highland Blueberry|berry|46b|3a3|mountain|H|56|Tiny, tart and stains your teeth.
Mountain Sage|leaf|8a9|bcb|mountain|BSMH|34|Rubbed on aching knees all over the village.
Edelweiss|daisy|eee|dd8|mountain|B|150|A promise that never wilts.
Pine Resin|goo|d83|fc6|mountain|SH|66|Sticky fingers for the rest of the day.
Wild Tea Flower|daisy|ffe|fc3|mountain|H|72|White petals above the clouds.
Mangrove Apple|round|7a5|b53|mangrove|BS|62|Sour fruit monkeys fight over.
Sea Purslane|leaf|6b6|c76|mangrove,beach|BSMH|30|Salty, juicy leaves growing right in the sand.
Nipah Fruit|coconut|743|a75|mangrove|SH|88|The palm heart of the swamp.
Mangrove Honey|honeycomb|a52|e94|mangrove|H|175|Dark, salty and nearly impossible to reach.
Swamp Lily|lotus|fff|fc6|mangrove|M|95|Opens only when the tide is slack.
Driftwood|bark|cb9|a97|beach|BSMH|28|Smoothed by a journey nobody recorded.
Sea Grapes|grape|5b6|8d9|beach,coral|SM|70|Little green pearls that pop.
Nori Weed|vine|243|475|beach|BSMH|24|Dry it, roast it, wrap things in it.
Beach Morning Glory|hibiscus|a5d|fdf|beach|BS|44|Holds the dunes together with its roots.
Sunset Coral|coral|f75|fba|beach,coral|BSMH|80|A broken branch washed in by the storm.
Blue Coral|coral|47d|9cf|coral|BSMH|145|Still faintly humming with the reef.
Brain Coral|round|cb7|975|coral|BSMH|125|It is not thinking about you.
Sea Sponge|coral|ec5|c93|coral|BSMH|98|Not the talking kind.
Sulfur Bloom|crystal|ee4|bb2|ember|BSMH|110|Yellow frost around a steaming vent.
Fire Lily|orchid|f51|fd4|ember|BSMH|190|Germinates only after an eruption.
Ash Truffle|round|433|765|ember|BSMH|280|Dug from warm soil by a curious nose.
Mist Fern|curl|8cb|dff|mist|BSMH|230|Every frond drips though it never rains.
Spirit Lotus|lotus|bdf|fff|mist|BSMH|390|Closes politely when you speak too loudly.
Cloudberry|berry|fdb|fff|mist|BSMH|260|Lighter than the bowl you put it in.
Cowrie Shell|shell|dba|864|beach|BSMH|36|Once spent as money, still spent on children.
Conch Shell|conch|fcb|d87|beach|BSMH|64|Hold it to your ear, then answer politely.
Scallop Shell|scallop|f9a|fdc|beach|BSMH|32|A small pink fan.
Nautilus Shell|spiral|fed|b63|beach,coral|SH|150|Perfect maths, no homework.
Sand Dollar|disc|edc|cba|beach|BSMH|42|Accepted by no bank.
Cone Shell|conch|a64|fed|coral|BSMH|105|Pick up from the wide end. Really.
Tritons Trumpet|conch|c85|fdb|coral|BSMH|240|Loud enough to call a boat home.
Abalone Shell|scallop|5a9|c8d|beach|M|118|Rough outside, rainbow inside.
Starfish|starfish|f74|fb7|beach|BSMH|38|Put the live ones back.
Turtle Scute|scaly|675|9b8|beach|S|210|Naturally shed. Carries good luck.
`).forEach(([n, shape, c1, c2, maps, seas, price, d]) => {
  const ms = maps.split(','), shell = /shell|conch|scallop|spiral|disc|starfish/.test(shape), noEat = /shell|coral|bark|goo|vine|crystal|curl/.test(shape) || shell;
  const it = item(n, 'forage', ECON.forage(+price), [shape, c1, c2], d, { e: noEat ? 0 : Math.round(10 + price * .15), src: `Forage: ${ms.map(m => MAPNAMES[m]).join(', ')} in ${seasonNames(seas)}` });
  FORAGE[it.id] = { id: it.id, maps: ms, seas };
});
// ores, bars, basics
rows(`
Wood|log|a63|c95|4|Chopped from any tree.
Hardwood|log|743|a64|18|Dense heartwood from old jungle trees.
Stone|rock|998|bba|3|Broken from any rock.
Plant Fiber|vine|7b4|9d6|2|Cut from weeds and tall grass.
Clay|goo|c97|dba|6|Turned up while digging.
Coal|rock|334|556|16|Black, dusty, essential.
Copper Ore|ore|c73|998|8|Echo Caves, floors 1 and below.
Iron Ore|ore|bbc|887|16|Echo Caves, floor 20 and below.
Gold Ore|ore|fc3|887|32|Echo Caves, floor 45 and below.
Cobalt Ore|ore|46d|778|58|Echo Caves floor 75, Sunken Temple.
Orichalcum Ore|ore|e58|766|95|Sunken Temple floor 30, Mount Ember.
Starmetal Ore|ore|aef|557|180|Echo Caves, the last floors.
Copper Bar|bar|d84|fb7|60|Smelted from copper ore.
Iron Bar|bar|ccd|fff|120|Smelted from iron ore.
Gold Bar|bar|fc4|ffa|250|Smelted from gold ore.
Cobalt Bar|bar|57e|9bf|460|Smelted from cobalt ore.
Orichalcum Bar|bar|e6a|fbd|800|Smelted from orichalcum ore.
Starmetal Bar|bar|bff|fff|1600|Smelted from starmetal ore.
`).forEach(([n, shape, c1, c2, p, d]) => item(n, 'material', +p, [shape, c1, c2], d, { src: shape === 'bar' ? 'Clay Furnace' : d }));
const ORES = ['copper_ore', 'iron_ore', 'gold_ore', 'cobalt_ore', 'orichalcum_ore', 'starmetal_ore'], BARS = ORES.map(o => o.replace('ore', 'bar'));
// Name|shape|c1|c2|power|price
rows(`
River Quartz|crystal|eef|ccd|0|30
Beach Glass|gem1|9dc|cfe|0|22
Amber Drop|gem3|fa3|fd7|2|65
Moss Agate|gem3|6a6|bd9|3|58
Tiger Eye|gem3|b72|fc5|5|85
Carnelian|gem2|e63|fa7|7|95
Rose Quartz|crystal|fac|fde|8|78
Citrine|gem1|fd3|ffa|10|120
Amethyst|crystal|95d|dbf|12|140
Smoky Quartz|crystal|876|cba|14|88
Turquoise|gem3|3bb|9ed|16|150
Malachite|gem3|2a6|7d9|18|165
Moonstone|gem3|cdf|fff|20|210
Garnet|gem2|a24|e57|22|195
Peridot|gem1|9c3|df8|24|225
Topaz|gem2|fb4|fea|26|240
Aquamarine|gem1|6cf|cff|28|290
Lapis Lazuli|gem3|24b|fd5|30|260
Jade|gem3|3b7|9eb|32|350
Imperial Jade|gem2|1a5|7fa|40|820
Spinel|gem2|e36|f9b|36|380
Zircon|gem1|cee|fff|38|330
Tourmaline|gem2|3c8|f6a|42|460
Black Opal|gem3|324|5cd|46|690
Fire Opal|gem3|f62|fe5|50|640
Sapphire|gem2|25d|8bf|48|720
Emerald|gem2|1a4|6f8|52|780
Ruby|gem2|d13|f78|56|860
Diamond|gem1|def|fff|60|1200
Alexandrite|gem2|5a8|b5c|66|1450
Blue Garnet|gem2|37a|6cd|70|1600
Tanzanite|gem2|53c|a9f|74|1750
Sunstone|gem3|f93|fd9|62|980
Obsidian Shard|crystal|213|658|54|180
Volcanic Glass|crystal|432|c63|58|230
Pink Diamond|gem1|f9c|fef|84|2800
Red Beryl|gem2|c25|f8a|88|3200
Dragon Tear|gem1|e42|fd6|92|4200
Star of Senja|gem2|fd6|fff|96|6500
Prismatic Pearl|pearl|fdf|dff|80|5000
White Pearl|pearl|fff|dde|0|260
Black Pearl|pearl|334|88a|20|540
Golden Pearl|pearl|fd7|ffc|40|900
Naga Eye|gem3|2b5|fe4|98|7500
`).forEach(([n, shape, c1, c2, pw, p]) => { const it = item(n, 'gem', +p, [shape, c1, c2], 'A gemstone worth donating, gifting or selling.', { src: +pw === 0 ? 'Mining rocks, digging and oysters' : +pw < 40 ? 'Echo Caves rocks and gem nodes' : +pw < 62 ? 'Echo Caves, the deeper floors' : 'Echo Caves, the last floors, and rare chests' }); GEMS[it.id] = { id: it.id, pw: +pw }; });
// Name|shape|c1|c2|zone|price|desc    zone: farm village beach jungle mountain mangrove coral ember mist caves temple volcano
rows(`
Cracked Kendi|vase|b64|964|farm|60|A spouted water jar. The spout still pours.
Kampung Marble|pearl|5ac|fff|farm|25|Champion of a game nobody finished.
Rusty Parang Head|blade|a63|765|farm|45|Your grandfather's initials are scratched on it.
Clay Toy Buffalo|animal|b74|964|farm|80|One horn missing, much loved.
Old Seed Jar|vase|875|a97|farm|120|Sealed with wax for a farmer not yet born.
Tin Animal Money|coin|aab|889|village|150|Coins shaped like small stubborn crocodiles.
Trade Bead String|beads|46c|e54|village|90|Glass from very far away.
Brass Betel Box|box|da4|b73|village|210|Hinged lid, still smells of lime.
Colonial Stamp|paper|c65|fed|village|110|Postage due, one hundred years late.
Shadow Puppet|puppet|532|da5|village|260|The hero of a very long night.
Celadon Bowl|bowlart|8b9|bdc|village|300|Sea green and thin as a petal.
Shipwreck Coin|coin|da4|975|beach|95|Stamped with a king nobody recognises.
Blue China Shard|shard|46b|eee|beach|55|A tiny painted boat sails along the edge.
Ship Bell|bell|c93|a72|beach|320|Rings on its own before a storm.
Brass Sextant|compass|da5|a73|beach|380|Still knows where it is.
Barnacled Bottle|bottle|486|bba|beach|70|The message has long since dissolved.
Anchor Charm|anchor|889|bbb|beach|130|Wards off drifting.
Captains Spyglass|spyglass|b73|fc6|beach|290|The captain's name has been filed off.
Megalodon Tooth|tooth|aa9|665|beach|420|Longer than your hand. Swim anyway.
Stone Adze|blade|788|aa9|jungle|140|Polished by a thousand patient strokes.
Forest Mask|mask|853|d54|jungle|280|Worn to ask the trees for permission.
Bark Cloth Scroll|scroll|b95|853|jungle|190|A map of rivers that have since moved.
Bone Flute|flute|edc|a98|jungle|230|Four notes. Birds answer the third.
Blowpipe Dart Case|flute|964|cb7|jungle|170|Empty, thankfully.
Hornbill Carving|idol|fb4|422|jungle|340|The messenger between here and above.
Tiger Claw Pendant|claw|dc9|a63|jungle|390|The tiger is not mentioned in the story.
Stone Tortoise|animal|887|665|jungle|260|Points in a different direction each visit.
Trilobite Fossil|fossil|876|cba|mountain|180|It curled up one afternoon and never uncurled.
Fern Fossil|fossil|786|bca|mountain|120|A leaf older than flowers.
Amber Mosquito|gem3|e82|421|mountain|360|Please do not build a theme park.
Dinosaur Footprint|fossil|987|654|mountain|450|Heading west, in a hurry.
Miners Lamp|lamp|c94|fe7|mountain|160|The flame is out, the story is not.
Petrified Wood|log|a76|dcb|mountain|140|Tree that decided to be a stone.
Bronze Drum|drum|a73|d95|mountain|600|Frogs on the rim call the rain.
Canoe Prow|idol|743|c95|mangrove|310|A carved bird that led forty paddlers.
Crocodile Skull|skull|dcb|a98|mangrove|350|Smiling, as they do.
Salt Pot|vase|ccb|a98|mangrove|100|Crusted white inside.
Fishers Net Weight|disc|887|665|mangrove|60|Someone carved a smiley fish on it.
Iron Kris Blade|kris|667|99a|mangrove|480|Thirteen waves in the steel.
Coral Idol|idol|f87|fcb|coral|520|It faces the horizon no matter how you put it down.
Mermaid Comb|comb|adc|fff|coral|560|Pearl teeth, one long blue hair.
Ancient Diving Helmet|helm|b83|7bc|coral|640|Someone walked down there and back.
Whale Song Stone|tablet|579|9bd|coral|580|Hums if you hold it underwater.
Lava Rock Face|mask|433|e63|ember|500|Frowns on weekdays.
Fire Priest Bell|bell|a42|fb4|ember|660|Warm all night long.
Charred Tablet|tablet|433|a65|ember|540|Half a recipe, half a warning.
Phoenix Plume|feather|f62|fd4|ember|980|It has been falling for years.
Mist Compass|compass|bcd|fff|mist|1100|Points to whatever you lost.
Moon Dial|disc|cde|89b|mist|1250|Tells the time of dreams.
Crown of First Tide|crown|fd5|6de|mist|4000|The first queen of Sundown wore the sea.
Cave Painting Slab|tablet|b85|632|caves|240|Hands, fish, and one very proud dog.
Echo Bell|bell|789|bcd|caves|310|Rings a second after you strike it.
Miners Journal|book|753|dca|caves|200|The last page says: it is singing again.
Crystal Skull|skull|cef|fff|caves|900|Definitely real. Do not check.
Giants Finger Bone|bone|edc|ba9|caves|420|Only one finger was found. So far.
Drowned Crown|crown|da5|486|temple|850|Barnacles where the jewels were.
Temple Lion|animal|da4|a72|temple|620|One of a pair. The other blinked.
Jade Tablet|tablet|3a7|8db|temple|760|A love letter, according to Nora.
Golden Lotus|lotus|fd4|fa2|temple|1100|Offered once every hundred years.
Bronze Mirror|disc|b84|edb|temple|540|Shows the room, but emptier.
Stone Naga Head|idol|586|9b8|temple|880|The missing head of the river statue.
Royal Seal|box|c33|fd5|temple|700|Whatever it approved is long underwater.
Obsidian Mirror|disc|213|75a|volcano|950|Shows your face, slightly later.
Dragon Egg Fossil|egg|964|e63|volcano|1800|Do not sit on it. Do not keep it warm.
Heart of Gunung Api|gem3|f31|fe5|volcano|3500|Still beating.
Ember Kris|kris|e62|fd4|volcano|1600|Forged in one breath of the mountain.
`).forEach(([n, shape, c1, c2, zone, p, d]) => { const it = item(n, 'artifact', +p, [shape, c1, c2], d, { src: ['caves', 'temple', 'volcano'].includes(zone) ? `Chests and digging in ${DUNNAMES[zone]}` : `Dig spots and treasure in ${MAPNAMES[zone]}`, id: slug(n) + (ITEMS[slug(n)] ? '_relic' : '') }); ARTIFACTS[it.id] = { id: it.id, zone }; });
// monster drops
rows(`
Slime Jelly|goo|6d6|bfb|8
Bat Wing|wing|547|87a|18
Crab Claw Tip|claw|e64|fa8|22
Cave Moss|leaf|4a5|7d7|12
Spore Dust|dust|c9d|ede|26
Bone Shard|bone|edc|cba|24
Spider Silk|thread|eef|ccd|34
Snake Fang|tooth|fff|cc9|40
Ghost Wisp|wisp|bdf|fff|55
Golem Core|gem3|998|fc4|75
Lizard Scale|scaly|5b7|9ea|48
Shadow Ink|goo|213|74a|62
Temple Bandage|thread|dcb|a98|66
Cursed Coin|coin|4a7|fd4|80
Frog Croak Sac|goo|9c4|df8|44
Jelly Tentacle|thread|e8d|fcf|58
Imp Horn|claw|a24|f76|90
Fire Essence|flame|f72|fe5|105
Ash Feather|feather|766|ca9|98
Magma Glob|goo|e42|fc3|115
Toyol Sock|sock|7a7|fff|130
Mimic Splinter|bark|a63|fc5|140
King Crab Crown|crown|e63|fd5|1200
Stone Guardian Eye|gem3|5be|fff|1800
Bone Naga Spine|bone|cec|fff|2600
Echo Queen Veil|thread|a7e|fdf|3600
Priest Kings Staff|flute|3a7|fd4|3200
Leviathan Scale|scaly|2a9|adf|4400
Molten Heart|flame|f41|ff8|5200
Naga Gold Horn|claw|fd4|fff|9000
`).forEach(([n, shape, c1, c2, p]) => { const it = item(n, 'drop', +p, [shape, c1, c2], 'Taken from a defeated creature. Used in crafting and offerings.', { src: +p > 1000 ? 'Dungeon boss' : 'Dropped by monsters' }); DROPS[it.id] = 1; });
// animal goods & artisan basics
rows(`
Egg|egg|fed|edc|50|20|Chicken
Brown Egg|egg|c96|a74|55|20|Chicken
Duck Egg|egg|bdd|9bb|95|24|Duck
Quail Egg|egg|cba|765|48|12|Quail
Peacock Feather|feather|2a7|36c|320|0|Peafowl
Goat Milk|milk|fff|bcd|160|30|Goat
Buffalo Milk|milk|fff|a86|230|40|Buffalo
Cow Milk|milk|fff|e9b|130|32|Cow
Wool Bundle|cotton|eed|cba|300|0|Sheep
Silk Cocoon|egg|ffe|dcb|280|0|Silkworm
Rabbit Charm Foot|sock|fed|cba|420|0|Rabbit
`).forEach(([n, shape, c1, c2, p, e, a]) => item(n, 'animal', +p, [shape, c1, c2], `From your ${a === 'Sheep' ? 'sheep' : a.toLowerCase() + 's'}.`, { e: +e, src: `Raise a ${a}` }));
[['Fish Roe', 'f88a28', 'ffc070', 55, 20, 'Soft orange eggs. They pop between your teeth.', 'worth less than 60'], ['Black Roe', '34384e', '8a92b8', 235, 34, 'Dark, shiny and shy. Salt turns it into something grand.', 'worth 60 or more']].forEach(([n, a, b, p, e, d, w]) => item(n, 'animal', p, ['roe', a, b], d, { e, src: `A Fish Pond on your farm, with fish ${w}` }));
rows(`
Honey|jar|fb3|e92|110|30|Beehive Box
Jungle Honey|jar|c72|fa4|220|45|Beehive Box with a flower planted nearby
Kaya Spread|jar|bc4|ed8|120|45|Kaya Pot with any egg
Fine Kaya|jar|dd6|ffb|215|60|Kaya Pot with a duck egg
Fresh Cheese|cheese|fe9|ec6|230|50|Cheese Churn with cow milk
Goat Cheese|cheese|ffe|ddb|285|55|Cheese Churn with goat milk
Buffalo Curd|bowlart|fff|b85|400|70|Cheese Churn with buffalo milk
Cotton Cloth|cloth|eee|ccd|260|0|Loom with cotton
Wool Cloth|cloth|dcb|ba9|480|0|Loom with wool
Silk Cloth|cloth|fde|eab|470|0|Loom with silk cocoons
Indigo Batik|cloth|357|9bd|620|0|Batik Dye Table with cotton cloth
Royal Batik|cloth|735|fc5|1150|0|Batik Dye Table with silk cloth
Ground Coffee|bag|532|864|140|0|Roaster with coffee beans
Dried Tea|bag|564|8a6|150|0|Roaster with tea leaves
Cocoa Powder|bag|743|a65|300|0|Roaster with cacao
Smoked Fish|plate|b74|864|75|60|Smokehouse with a fish worth under 90
Fine Smoked Fish|plate|c63|fa6|220|80|Smokehouse with a fish worth 90 or more
Royal Smoked Fish|plate|d52|fd5|720|120|Smokehouse with a fish worth 330 or more
Coconut Milk|milk|fff|864|88|30|Coconut Mill with coconut
Coconut Oil|bottle|fe9|ffc|100|0|Oil Press with coconut
Peanut Oil|bottle|ec6|fea|85|0|Oil Press with peanuts
Palm Sugar|bar|a63|c85|130|20|Sugar Boiler with sugarcane
Milled Rice|sack|fff|dcb|110|0|Rice Mill with rice
Rice Flour|sack|eee|bcd|90|0|Store, or Rice Mill with red rice
Tofu|cheese|fff|eee|130|30|Bean Vat with soybeans
Tempeh|cheese|cb9|a97|110|35|Bean Vat with mung beans
Soy Sauce|bottle|321|643|85|0|Bean Vat with peanuts, or the store
Fish Sauce|bottle|b62|e95|120|0|Ferment Barrel with a small fish
Salted Roe|roetin|f08a30|e0b060|125|45|Preserves Crock with fish roe
Caviar|roetin|2c3048|f0c040|520|90|Preserves Crock with black roe
Shrimp Paste|jar|a56|c78|130|0|Ferment Barrel with shrimp or prawns, or the store
Charcoal Block|rock|223|445|30|0|Charcoal Kiln with wood
Sugar|sack|fff|fde|40|10|Store
Sea Salt|sack|eef|cdf|30|0|Store
Rice Noodles|noodle|fff|eed|60|15|Store
Egg Noodles|noodle|fd7|eb5|70|15|Store
Cooking Oil|bottle|fe8|fd5|50|0|Store
Vinegar|bottle|dee|bcd|45|0|Store
Curry Powder|bag|e92|b61|80|0|Store
Broken Flipflop|sock|5ad|378|1|0|Trash from fishing
Soggy Newspaper|paper|bba|887|1|0|Trash from fishing
Tin Can|can|99a|c55|1|0|Trash from fishing
Plastic Bottle|bottle|bde|def|1|0|Trash from fishing
Tangled Net|thread|486|7a9|1|0|Trash from fishing
`).forEach(([n, shape, c1, c2, p, e, s]) => item(n, s.startsWith('Trash') ? 'trash' : 'artisan', +p, [shape, c1, c2], s.startsWith('Trash') ? 'The sea returns what we give it. Recycle it.' : 'A pantry staple of the island.', { e: +e, src: s }));
const TRASH = ['broken_flipflop', 'soggy_newspaper', 'tin_can', 'plastic_bottle', 'tangled_net'];
