// ---------- Banana Creek 2: which things stay, what each one is for, and what is new ----------
// The rule: a thing stays only when nothing else does its job. What is cut is still known by name (old pictures use it), but nobody can find, buy, make or see it.
// Seasons are Spring B, Summer S, Autumn M, Winter H. On land nothing grows in winter: the player works at sea then.
const CROP2 = rows(`
Bok Choy|B|4|0|25|45|The quickest thing in the ground. Four days, and somebody has soup.
Carrot|B|5|0|30|58|The donkey can smell one through a closed door. Keep one in your pocket and see.
Potato|B|6|0|50|46|You never dig up just one. They come in families.
Garlic|B|6|0|40|76|Everything tastes better with it. Everybody knows you had it.
Mint|B|4|2|35|22|Plant it once, and it will try to own the whole bed.
Long Bean|B|8|3|50|32|Climbs its pole as if it had somewhere to be.
Tulip|B|7|0|60|112|It opens in the morning and closes in the evening, like a small shop.
Strawberry|B|8|4|110|62|Finn counts them. If one is missing, he already knows, because it was him.
Blueberry|B|9|3|150|48|Blue fingers, blue teeth, no regrets.
Lavender|B|8|3|130|70|Cut a bunch and hang it over the bed. You will sleep like a stone.
Artichoke|B|11|0|190|410|A flower that decided to be a vegetable and then would not discuss it.
Butterfly Pea|BS|6|2|70|34|The bluest blue on the farm. Squeeze a lime over the tea and it turns purple. Nobody gets tired of that.
Tomato|S|8|4|50|48|Pick it warm. Eat it over the sink. Tell nobody.
Red Chili|S|7|3|60|42|Do not rub your eyes. You are going to rub your eyes.
Cucumber|S|6|3|50|34|Cool in the middle, even at noon.
Okra|S|7|3|55|38|Cut it across and you get a plate full of stars.
Sweet Corn|S|11|4|120|62|Boil the water first, then pick it, then run.
Watermelon|S|12|0|120|330|Knock on it. If it sounds as if somebody is home, it is ready.
Pineapple|S|12|5|180|130|Twelve days for one. It knows what it is worth.
Passion Fruit|S|10|3|140|88|Ugly on purpose. The wrinkled ones are the good ones.
Sunflower|S|8|0|90|165|Follows the sun all day and looks at its feet at night.
Hibiscus|S|7|3|80|50|Every flower lasts one day. There is always another one tomorrow.
Wheat|SM|6|0|35|46|Bread, noodles, dumplings, cake. Without this field there is no village.
Cotton|SM|9|3|100|64|The first step of every shirt anybody ever loved.
Rice|M|8|0|25|56|Likes to stand in water. Lead a little channel from the pond and it will thank you.
Pumpkin|M|12|0|110|320|Too heavy for one hand and too good for a ghost.
Eggplant|M|6|4|45|50|So shiny that you can check your hair in it.
Cabbage|M|9|0|80|170|Leaf after leaf after leaf, and in the middle a smaller cabbage.
Sweet Potato|M|7|0|45|95|Push it into the ashes and forget it. That is the recipe.
Purple Yam|M|10|0|80|215|Ordinary outside. Cut it, and the kitchen goes quiet.
Soybean|M|7|0|30|64|Tofu, soy sauce, and patience.
Peanut|M|7|0|40|82|It hides its own fruit underground, then you have to dig up the whole plan.
Ginger|M|8|0|45|90|For a cold, for a bad day, and for anybody who comes in wet.
Roselle|M|8|3|90|58|Red as the last ten minutes of a sunset.
Grapes|M|10|3|130|90|Pick the ones at the top. The birds have already picked the others.
Cosmos|M|6|0|50|84|The last flower that the bees get before it is cold.
Banana|BSM|14|4|200|110|Not a tree. A very tall herb with ambitions.
Sugarcane|BSM|9|4|80|52|Jam, cake, sweets and most of the happiness in this village.
Tea Leaf|BSM|9|2|140|40|Pick only the top two leaves. The rest is for next week.
Coffee Bean|BSM|10|2|180|44|Red when it is ripe, and nobody can talk to Benny before the second cup.
Vanilla Pod|BSM|15|6|420|360|It flowers for one morning. Be there.
Singing Bellflower|B|16|5|2100|900|It hums before rain. The day before, so there is time to hang the washing.
Stormberry|B|14|3|1500|430|Only grows on days when it rains. It tingles.
Candy Cloud|BSM|16|5|2300|820|Tastes of the fair. Finn says that he has never heard of it, with his mouth full.
Emberfruit|S|16|5|1800|760|Warm in your hand, even in the shade. One of them burns longer than ten pieces of coal.
Clockwork Melon|SM|22|0|4200|5200|Hold it to your ear. Inside, instead of seeds, are little gears, and they all fit.
Glass Pear|M|17|6|2600|1400|You can read a letter through it.
Ghost Pepper Lantern|M|14|4|1700|520|It lights itself when the sun goes down. Good for a dark porch in autumn.
Starfall Pumpkin|M|24|0|5200|7200|Something fell into the field one night, and this came up where it landed.
Snow Lotus|H|21|0|3000|3900|The only thing on the farm that waits for snow.
Moonfruit|BSM|18|6|2000|700|Grows a little each night, and only when nobody is looking.
First Seed Fruit|BSM|25|7|5000|2600|The first plant there ever was. It remembers all the others.
`);
const TREE2 = rows(`
Lime|B|A slice of it wakes up everything on the plate.
Lychee|B|You peel one. Then it is an hour later.
Mango|S|Ripe when the whole porch smells of it.
Coconut|BSM|Do not nap under this one.
Starfruit|M|Cut it across. It is not showing off, it grows like that.
Island Fig|M|Eat it the day you pick it. Tomorrow it belongs to the wasps.
Cacao|SM|Bitter, brown and boring, until somebody is patient with it.
Mandarin|H|The one tree that waits for winter. Orange in all that white.
`);
// Name|loc|seasons|time|difficulty|price|c1|c2|body|new words. loc: r creek and forest river, o sea, m mangrove, c caves, w the winter sea at the boat house
const FISH2 = rows(`
Silver Barb|r|BS|d|1|22|dfe6ee|9ab|slim|A handful of silver. Good first fish, good last fish.
Climbing Perch|r|BM|a|2|34|7a8a5a|cb8|round|On rainy days it walks across the road to a better pond. Really.
Glass Catfish|r|B|n|4|70|cfe8ee|9bc|long|You can see the stone behind it, and what it had for lunch.
River Prawn|r|BSM|a|2|40|7ab0c0|456|shrimp|All arms and opinions.
Tilapia|r|BSM|a|1|20|8a96a0|cde|round|Bites on bread, on worms, on nothing at all.
Archerfish|r|S|d|4|66|e0dcb0|332|round|Spits at flies and does not miss. It has hit Gus twice.
River Catfish|r|SM|n|3|58|6a6a78|bbb|long|Tastes with its whiskers. Pulls like a mule.
Kissing Gourami|r|BS|d|2|38|f8c8c0|fee|round|It is not love. They are fighting. It looks very sweet anyway.
Freshwater Eel|r|M|n|5|110|4a4a3a|a96|eel|Comes out on wet autumn nights to go somewhere important.
Mahseer|r|M|d|6|160|d8a040|862|slim|The strongest fish in fresh water. It always turns once more at the net.
Highland Trout|r|H|d|4|90|8a9a7a|e88|slim|Likes water that hurts your hands.
Betta|r|S|a|3|60|d43|36c|fancy|Two of them in one bucket is not a good idea.
Koi|r|BSM|d|4|120|f60|fff|round|Somebody let it go, years ago, and it has done well.
Sardine|o|BS|a|1|16|9ab|cde|slim|Never comes alone.
Mackerel|o|BM|d|2|32|48a|bcd|slim|Striped like a tiger that has only heard of tigers.
Flying Fish|o|S|d|4|70|59c|def|slim|It would rather be a bird, and for four seconds it is.
Red Snapper|o|SM|a|3|64|d54|fba|round|Everybody's favourite in the pan. It suspects something.
Barracuda|o|S|d|6|140|9ab|567|long|Looks at the bait, looks at you, and thinks about it.
Pomfret|o|SM|a|3|72|cdd|9ab|round|Flat as a plate, which is convenient.
Squid|o|SM|n|3|60|f8d8d0|c9a|squid|Comes to the lamp and changes colour while it thinks.
Octopus|o|B|n|5|120|c6586a|fba|octo|Has opened the lid of Bala's bucket. Twice. From the inside.
Stingray|o|S|n|5|110|a89a80|765|ray|Flies very slowly under the pier.
Yellowfin Tuna|o|M|d|7|230|34689a|fd4|slim|You do not land one. You come to an agreement.
Grouper|o|BM|a|5|130|8a7058|a86|round|Lives in one hole for thirty years and has opinions about the tide.
Moon Jelly|o|S|n|2|40|dcd8f8|fff|jelly|Nobody has ever been sure if it was caught or just agreed to come.
Mudskipper|m|BSM|d|2|30|8a7a5a|6af|long|A fish that sits in the sun and looks at you.
Barramundi|m|BSM|a|4|100|9aa098|cdd|slim|Born as a boy, retires as a grandmother.
Mangrove Jack|m|S|n|5|120|a8483a|c86|round|Bites, then goes straight back under the roots with your line.
Green Puffer|m|BS|d|3|54|7ab04a|efe|puff|Get it angry and you have a ball with a face.
Mud Crab|m|BSM|a|3|90|6a5a48|986|crab|Walks sideways, thinks sideways.
Fiddler Crab|m|S|d|2|28|c8683a|48c|crab|One claw for eating, one for waving at girls.
Horseshoe Crab|m|M|a|4|96|6a5a3a|432|crab|Older than trees. It has seen all of this before.
Oyster|m|BMH|a|1|44|9a9488|dcd|clam|Closed. It would like to stay closed.
Blood Cockle|m|BSM|a|1|24|c8b8a0|a66|clam|Dig where the mud blinks.
Electric Ray|m|M|n|6|150|4a5a7a|fd4|ray|You will only touch it once.
Blind Cavefish|c|BSMH|a|3|60|f0d8d8|fbb|slim|No eyes, no light, never bumps into anything.
Crystal Guppy|c|BSMH|a|3|74|a8e0f0|fff|fancy|Eats quartz dust. It shows.
Stone Loach|c|BSMH|a|2|42|8a8478|665|long|You picked it up because you thought that it was a stone.
Glowshrimp|c|BSMH|a|4|66|7af0c0|cff|shrimp|Two of them in a jar, and you can read.
Geode Crab|c|BSMH|a|6|210|7a7080|a7f|crab|Dull outside. Do not tell it that you know.
Cuttlefish|w|H|n|4|96|d8b89a|a76|squid|It is every colour, one after the other, and all of them are for you to go away.
Lanternfish|w|H|n|3|64|3a4a6a|ffa|slim|Under the ice wind it is dark at four. These make their own evening.
Anglerfish|w|H|n|7|260|4a3a3a|ff8|puff|She holds out a little lamp. Do not follow it either.
Coelacanth|w|H|a|8|420|3a5a8a|9bd|slim|Everybody agreed that there were none left. Nobody asked her.
`);
const LEGEND2 = rows(`
Mirror Carp|r|BSM|d|9|1500|e8f0f0|9cd|round|Look down at the creek at noon. If your face looks back a little late, cast.
Old Man Tide|o|S|n|10|2600|6a8a9a|dfe|long|Bala's father had him on the line once. So did his father.
Mangrove Phantom|m|M|n|9|2100|a8b8c0|eff|eel|Only at high water, only in autumn, only when you had already packed up.
The Echo King|c|BSMH|a|9|1900|5a5a9a|bdf|long|You hear the splash first and the fish after.
Oarfish|w|H|n|10|3200|d8e0ea|e54|eel|Nine metres of silver ribbon with a red crown. She swims standing up.
`);
const BUG2 = 'Common Grass Butterfly B,Glasswing B,Luna Moth B,Orchid Mantis B,Ladybird B,Honeybee BS,Blue Morpho S,Atlas Moth S,Firefly S,Rhinoceros Beetle S,Jewel Beetle S,Red Dragonfly S,Singing Cicada S,Stick Insect SM,Leaf Butterfly M,Paper Kite M,Rainbow Stag M,Field Cricket M,Blue Dasher M,Banana Spider M,Peacock Spider BS,Giant Snail BSM,Hermit Crab BSM,Ghost Crab SM,Weaver Ant BSM,Mist Wisp Moth H'.split(',').map(s => [s.slice(0, s.lastIndexOf(' ')), s.slice(s.lastIndexOf(' ') + 1)]);
// Name|maps|seasons|new words. Spring has the most, winter nearly nothing
const WILD2 = rows(`
Wild Pegaga|farm,village|BS|Little round leaves in the wet corners. Good raw, good for a cut knee.
Wild Raspberry|jungle,mountain|B|The first sweet thing of the year, and it scratches.
Wild Ginger Flower|jungle|B|Pink, loud, and straight out of the ground without asking.
Straw Mushroom|jungle|B|Up overnight after rain. Gone by the next one.
Bamboo Fungus|jungle|B|It wears a skirt. Nobody knows why.
Swamp Lily|mangrove|B|Opens when the water is high.
Wild Honeycomb|jungle|BS|Ask the bees first. Then run.
Mountain Sage|mountain|BS|Grandmothers rub it between two fingers and nod.
Wild Tea Flower|mountain|B|The tea bush, before anybody told it to be a hedge.
Highland Blueberry|mountain|S|Smaller than the ones on the farm and three times as proud.
Mangrove Apple|mangrove|S|Sour enough to make a monkey think.
Mangrove Honey|mangrove|S|High up. Only a boat gets you there.
Beach Morning Glory|beach|BS|Holds the whole beach together, and looks as if it did not try.
Sea Purslane|beach|BS|Salty and crunchy. The beach grows its own crisps.
Oyster Mushroom|jungle|M|Grows like a staircase on old wood.
Red Cap|jungle|M|Pretty, and not for you.
Wood Ear|jungle,mangrove|M|It really does look like an ear. Be nice about it.
Ash Truffle|jungle|M|Under the golden trees, under the leaves, under your nose.
Pine Resin|mountain|MH|Sticks to everything, for ever, and makes a room smell clean.
Nipah Fruit|mangrove|M|Hard outside, jelly inside, hard to reach.
Edelweiss|mountain|H|Grows where nobody would, to have some peace.
Cloudberry|mountain,jungle|H|One gold berry in the snow. Somebody left a light on.
Rattan Cane|jungle|BSMH|Bends and bends and does not break. Good for chairs and for advice.
Jungle Vine|jungle|BSMH|Nature's rope.
Damar Resin|jungle|BSMH|Tears of an old tree. They burn with a clean light.
Driftwood|beach|BSMH|It has been further than you.
Nori Weed|beach|BSMH|Dry it flat, and it is paper that you can eat.
Sea Grapes|beach|SH|They pop.
Cowrie Shell|beach|BSMH|People once paid with these. Gus still tries.
Conch Shell|beach|BSMH|Hold it to your ear. That is not the sea, that is you.
Scallop Shell|beach|BSMH|A fan for a very small lady.
Starfish|beach|SM|Put it back in the water and it will not say thank you, but it will know.
Sunset Coral|beach|SM|The sea washes up a little piece of evening.
`);
const KEEPS = {
  gem: 'River Quartz,Beach Glass,Amber Drop,Rose Quartz,Amethyst,Moonstone,Topaz,Aquamarine,Jade,Sapphire,Emerald,Ruby,Diamond,White Pearl,Black Pearl',
  artifact: 'Cracked Kendi,Clay Toy Buffalo,Old Seed Jar,Tin Animal Money,Trade Bead String,Brass Betel Box,Shadow Puppet,Shipwreck Coin,Ship Bell,Brass Sextant,Barnacled Bottle,Captains Spyglass,Megalodon Tooth,Bone Flute,Stone Tortoise,Trilobite Fossil,Fern Fossil,Amber Mosquito,Dinosaur Footprint,Petrified Wood,Bronze Drum,Canoe Prow,Salt Pot,Whale Song Stone,Moon Dial,Cave Painting Slab,Miners Journal,Miners Lamp',
  material: 'Wood,Hardwood,Stone,Plant Fiber,Clay,Coal,Copper Ore,Iron Ore,Gold Ore,Starmetal Ore,Copper Bar,Iron Bar,Gold Bar,Starmetal Bar,Tin Ore,Silver Ore,Plank,Hardwood Beam,Paper,Glass Sand,Shell Powder,Tin Bar,Silver Bar,Rattan Weave,Brick,Glass Pane,Coloured Glass,Bronze Bar,Steel Bar,Moonsilver Bar,Animal Mash,Bug Meal,Silk Thread,Thread Spool,Spider Cord,Gear,Copper Wire,Circuit,Engine,Golem Motor,Storm Cell',
  drop: 'Slime Jelly,Bat Wing,Crab Claw Tip,Cave Moss,Spore Dust,Bone Shard,Spider Silk,Ghost Wisp,Golem Core,Frog Croak Sac,King Crab Crown,Stone Guardian Eye',
  animal: 'Egg,Brown Egg,Duck Egg,Goat Milk,Buffalo Milk,Cow Milk,Wool Bundle,Silk Cocoon,Rabbit Charm Foot,Fish Roe,Black Roe',
  trash: 'Broken Flipflop,Soggy Newspaper,Tin Can,Plastic Bottle,Tangled Net',
  weapon: 'Bamboo Stick,Farm Parang,Palm Slingshot,Bamboo Blowpipe,Kerambit,Bronze Gong Hammer,Coral Trident,Monsoon Bow',
  hat: 'Straw Farmer Hat,Fishers Bucket Hat,Flower Crown,Miners Headlamp,Leaf Umbrella Hat,Explorers Pith Hat,Cat Ears,Chefs Toque,Beekeepers Veil,Moon Rabbit Ears,Golden Farmer Hat',
  charm: 'Lucky Coin,Seed Pouch,Swift Anklet,Magnet Stone,Friendship Beads,Healing Locket,Moon Ring,Star Compass,Sapphire Diver Amulet,Emerald Ranger Clasp',
  boots: 'Trail Boots,Reef Shoes,Miners Boots',
  book: 'Soil and Patience,A Year of Rice,The Whispering Orchard,Leaves You Can Eat,Rocks for Beginners,Knots; Hooks and Lies,Reading the Tide,Sambal in Ten Lessons,Grandmothers Do Not Measure',
  craft: 'Storage Chest,Preserves Crock,Cordial Press,Clay Furnace,Beehive Box,Cheese Churn,Loom,Smokehouse,Rice Mill,Ferment Barrel,Seed Extractor,Recycler,Gem Garden,Mushroom Log,Fish Trap,Simple Sprinkler,Good Sprinkler,Drone Station,Scarecrow,Bamboo Torch,Stone Lantern,Fence,Garden Gate,Garden Path,Basic Fertilizer,Growth Tonic,Worm Bait,Glow Bait,Cork Bobber,Treasure Lure,Palm Bomb,Jamu Tonic,Royal Jamu,Home Totem,Rain Totem,Campfire,Mini Shipping Box,Sawmill Bench,Clay Oven,Apothecary Table,Ageing Cask,Jewellers Bench,Tailors Table,Parts Bench,Packing Table,Tool Table,Storm Mast,Tempo Coil,Season Dome,Twin Gate,Crab Porter,Monkey Foreman,Golem Farmhand,Grafting Knife,Potting Trowel,Vine Grapple,Hornbill Whistle,Yesterday Glass',
  treasure: 'Message in a Bottle,Sealed Chest,Mossy Geode,Shell Pendant,Scrap Map,Sailors Map,Buffalo Bell,Golden Coconut,Sea Pearl Shard',
  artisan: 'Honey,Jungle Honey,Mangrove Honey,Kaya Spread,Fresh Cheese,Goat Cheese,Buffalo Curd,Cotton Cloth,Wool Cloth,Silk Cloth,Ground Coffee,Dried Tea,Cocoa Powder,Smoked Fish,Fine Smoked Fish,Royal Smoked Fish,Coconut Milk,Coconut Oil,Palm Sugar,Milled Rice,Rice Flour,Tofu,Tempeh,Soy Sauce,Fish Sauce,Salted Roe,Caviar,Charcoal Block,Sugar,Sea Salt,Rice Noodles,Egg Noodles,Cooking Oil,Vinegar,Butter,Buffalo Cream,Flower Dye,Indigo Dye,Turmeric Dye,Wheat Flour,Country Loaf,Butter Roti,Coconut Bun,Jam Pastry,Cheese Bread,Spice Biscuits,Chocolate Cake,Island Fruitcake,Wedding Tower Cake,Reserve Cordial,Aged Village Cheese,Cave Goat Cheese,Beetle Lacquer,Crawler Wax,Writing Ink,Foragers Tea,Specimen Frame,Storm Lantern,Clockwork Buffalo,Kampung Radio,Brass Telescope,Caviar Gift Box,Gem Lamp,Wild Salve,Lotus Soap,Monster Tonic,Perfume of Senja,Silver Ring,Pearl Earrings,Gold Pendant,Dyed Cloth,Village Shirt,Wool Shawl,Work Gloves,Lucky Plush,Breakfast Basket,Picnic Hamper,Fishers Crate,Potato Crisps',
};
// Dishes. id or new name|needs|boost|who teaches it (person:hearts, start, or empty = a shop or a book)|words|new name, or shape,colour,colour for a new dish
const DISH2 = rows(`
steamed_rice|rice*2||start|Rinse it three times. Nobody knows why three.|
fried_egg|@egg||start|The first thing anybody ever cooks, and the last thing anybody gets right.|
grilled_fish|@fish||start|Fish, fire, patience.|
garden_salad|@veg*2||start|Whatever was ready this morning.|
coconut_water|coconut|reg1|start|Nature's cup, already full.|
Tomato Soup|tomato*3,garlic,butter|reg1|start|Better on the second day. It never lasts until the second day.|bowl,d8432f,f8c870
roasted_corn|sweet_corn*2,butter|nrg20||You will have it on your chin. Everybody does.|
banana_fritters|banana*2,wheat_flour|spd1|wan:2|Granny Joy fries them when it rains. She says that the rain asks for it.|
Rain Fritters|river_prawn,wheat_flour,garlic|reg2|wan:4|On a rainy day everybody fries something. Nobody ever planned it. Twice as filling while it rains.|plate,e8a848,d86a3a
sweet_potato_balls|sweet_potato,sugar,rice_flour|nrg20|aiman:2|Finn can put four in his mouth. He has been asked to stop.|
tomato_omelette|@egg*2,tomato|far1||A breakfast that forgives you.|
garlic_greens|bok_choy,garlic|far1|siti:2|One minute in a hot pan. One minute and ten seconds is a different dish.|
pumpkin_porridge|pumpkin,coconut_milk,sugar|nrg50|harun:2|Orange, warm, and slow, like a Sunday.|
kaya_toast|kaya_spread,country_loaf|spd1|ravi:2|Coconut and egg jam on toast, cut into four. The butter must be cold. Ravi is serious about this.|
blue_pea_tea|butterfly_pea*3,lime|lck1|melur:2|Blue. Then you add the lime, and it is purple.|
ginger_tea|ginger,sugar|reg2|anjali:2|The doctor gives it to everybody. It works on most of them.|
mint_lime_soda|mint*2,lime,sugar|spd1||For a day when even the shade is hot.|
hibiscus_cooler|hibiscus*3,lime,sugar|spd2|melur:4|Red, sour, and gone.|glass,d8325a,f8a0b0,Hibiscus Cooler
hot_chocolate|cocoa_powder,cow_milk,sugar|def2|lani:2|Hold the cup with both hands. That is half of it.|
kampung_coffee|ground_coffee,sugar|spd3|budi:2|Black, sweet and strong enough to lift Minister.|Village Coffee
nasi_goreng|steamed_rice,@egg,garlic,soy_sauce|atk2|ravi:4|Fried rice. It only works with rice from yesterday. Nobody has ever found out why.|Yesterdays Rice
nasi_kerabu|rice*2,butterfly_pea,@fish|lck2|melur:6|Rice cooked with flowers. Visitors take a picture first and ask later.|Blue Rice
nasi_ulam|steamed_rice,mint,wild_pegaga,ginger|for3|wan:6|Nasi ulam: cold rice with every leaf in the garden, cut as thin as hair. The thinner you cut, the more you love somebody.|
Bubur Lambuk|rice*3,coconut_milk,ginger,@veg|reg3|wan:8|Big pot porridge. Nobody can make a small one, that is the point. You always get five bowls and give four away.|soup,f0e0b8,c89a50
mushroom_risotto|rice,@mushroom*2,butter|for2|rimba:2|The mushrooms do the work. You only stand there and stir.|Mushroom Rice
fried_noodles|egg_noodles,cabbage,soy_sauce,carrot|min2||Loud when it cooks. Quiet when it is eaten.|
tofu_satay|tofu*2,peanut,soy_sauce|def2|jaya:2|Tofu on little sticks. Miles makes the sticks.|Tofu Skewers
spring_rolls|cabbage,carrot,wheat_flour|spd1||Roll it tight. Tighter. There.|
Lucky Pan|eggplant*2,red_chili,garlic|min2|mei:2|Eggplant, very hot, in a very hot pan. Mei Lin cooks it on the anvil.|plate,7a3a8a,d84030
Eggplant Boats|eggplant,tomato,@cheese|def2||They sail in cheese.|plate,8a4a9a,f8d060
Corn Chowder|sweet_corn,potato,cow_milk|nrg40||A hug with a spoon in it.|bowl,f8dc80,fff
Fried Stars|okra*2,wheat_flour,cooking_oil|lck1|suri:2|Okra, cut across. Ada has counted the points: five. Always five.|plate,8ab04a,e8c060
seaweed_soup|nori_weed*2,tofu|fsh1|bala:2|It tastes the way that the pier smells in the morning.|
grilled_squid|squid,sea_salt,lime|fsh2|bala:4|Ninety seconds. Bala counts out loud.|
steamed_pomfret|pomfret,ginger,soy_sauce|def2||The whole fish, head and all. The cheek is for the oldest person at the table.|
sweet_sour_fish|red_snapper,pineapple,tomato|fsh2|ravi:6|Everything in it is arguing, and you win.|
oyster_omelette|oyster*2,@egg,rice_flour|lck2|laut:2|Crisp outside, soft inside, gone.|
crab_bisque|mud_crab,coconut_milk,garlic|def3|laut:4|Four hours of work for four minutes of silence.|
chili_crab|mud_crab*2,red_chili*2,tomato,@egg|atk4|bala:8|There is no clean way to eat it. That is how people become friends.|
sushi_boat|yellowfin_tuna,rice,nori_weed|fsh4|bala:6|A boat of fish. Bala finds that very funny.|
Salmon on a Plank|salmon,lime,sea_salt,plank|fsh4|bala:7|Put the fish on wood and the wood on the fire. Do not eat the wood.|plate,f08a5a,a87040
King Crab Boil|drowned_king_crab,sweet_corn,butter,garlic|atk5|bala:9|Newspaper on the table, no plates, no talking.|plate,e0542a,f8d850
mushroom_cream_soup|@mushroom*3,buffalo_cream,garlic|nrg60|rimba:4|It smells like the forest after somebody has been kind to it.|
Cheese Toast|country_loaf,@cheese|nrg30|start|Midnight food. It does not count.|
potato_butter_mash|potato*3,butter,garlic|nrg50|siti:4|Make a hole in the middle for the butter. This is not optional.|
blueberry_roti|butter_roti,blueberry*4,honey|spd4|hana:4|Fold it, and it is a letter.|Blueberry Flatbread
artichoke_fritters|artichoke*2,wheat_flour,cooking_oil|for3|nurul:4|You peel for an hour and eat for a minute. Worth it.|
truffle_noodles|ash_truffle,egg_noodles,butter|lck5|rimba:8|Three things on the plate. A fourth one would be rude.|
Grape Bread|wheat_flour*2,grapes,sea_salt|reg2|nell:4|Push the grapes in with one finger. Every hole is somebody that you thought of.|plate,d8a050,6a3a8a
Bahulu|wheat_flour,@egg*2,sugar|spd2|nell:6|Little cakes with fire under them and fire on top. You cannot leave them alone for one minute. That is why people make them together.|plate,e8b050,c8802a
layer_cake|@egg*3,sugar,wheat_flour,butter|lck3|nell:8|Kek lapis: eighteen layers, each one grilled alone. Nobody has ever made it in a hurry.|Eighteen Layer Cake
Pumpkin Pie|pumpkin,wheat_flour,sugar,@egg|nrg60|rosnah:4|It smells like the whole of October.|plate,d8782a,f0c080
Carrot Cake|carrot*3,wheat_flour,sugar,@egg|spd2|rosnah:2|The donkey is not supposed to have any. The donkey has had some.|plate,d89048,fff
pineapple_tarts|pineapple,wheat_flour,sugar,@egg|lck2|siti:8|Rosie's mother made them once a year. Rosie makes them when she feels like it.|
purple_yam_cake|purple_yam,sugar,@egg,wheat_flour|nrg70|dewi:4|It is really that colour. No, nothing was added.|
passion_pavlova|passion_fruit,@egg*2,sugar|spd2|rosnah:6|Do not breathe near it.|
lychee_jelly|lychee*2,sugar|reg2|aiman:4|It is still moving. Finn says that means it is fresh.|
mango_sticky_rice|mango,rice,coconut_milk|nrg80|melur:8|Dessert that thinks that it is lunch. It is right.|
coconut_candy|coconut*2,sugar|spd1||It sticks to your teeth and to your childhood.|
peanut_brittle|peanut*2,sugar|spd1||You can hear somebody eat it from two houses away.|
vanilla_custard|vanilla_pod,cow_milk,@egg|nrg80|rosnah:8|Yellow silence.|
Fig and Cheese|island_fig*2,@cheese,honey|frn2|dewi:6|Nobody cooked anything, and everybody is impressed.|plate,6a3a5a,f0d890
Watermelon Ice|watermelon,lime,mint|spd3|aiman:6|A whole melon, crushed and frozen. Your forehead will hurt. You will go on.|glass,f05a6a,8ad86a
explorers_ration|peanut,honey,banana|nrg40|nurul:2|It has been in Nora's pocket since the last dig. It is fine.|
miners_stew|potato,carrot,oyster_mushroom,soy_sauce|min4|mei:6|Stands up without the bowl.|
farmers_lunchbox|steamed_rice,@egg,@veg*2|far4|jaya:4|Made in the morning by somebody who knows how the day will go.|
lucky_dumplings|cabbage,wheat_flour,garlic|lck3|mei:4|One of them has a coin in it. Bite carefully.|
guardian_broth|cave_moss*2,ginger,ghost_wisp|def5|rimba:6|Do not ask what is floating. It is asleep.|
island_high_tea|dried_tea*2,chocolate_cake,jam_pastry*2|frn3|harun:6|Little finger out. Elder Henry checks.|Afternoon Tea
Cloud Floss|candy_cloud,sugar*2|spd5|tukang:4|Weighs nothing. Tastes of being six.|glass,f8c0e0,c0d8f8
Storm Pudding|stormberry*2,cow_milk,sugar|spd4|tukang:6|Your hair stands up. That is how you know that it worked.|bowl,5a4a9a,f8f080
Snow Lotus Tea|snow_lotus,dried_tea,honey|reg6|rimba:9|One cup, and you are warm until spring.|glass,e8f4fc,a8d0e8
Feast of Banana Creek|bubur_lambuk,chili_crab,salmon_on_a_plank,layer_cake|atk8|harun:9|One table, the whole village, and nobody is in a hurry.|plate,f8d060,d84040
`);
// workshop steps that need something else now, and new ones
const CHAIN2 = `daybed:hardwood_beam*3,wool_cloth*2;folding_screen:plank*4,paper*4;drum_stool:plank*3,wool_cloth*1;aquarium:glass_pane*4,steel_bar*1,sunset_coral*3;wall_shrine:brick*6,gold_bar*1;indigo_dye:butterfly_pea*3;turmeric_dye:sunflower*1,shell_powder*1;lotus_soap:lavender*1,coconut_oil*1,shell_powder*1;perfume_of_senja:@essence*2,damar_resin*2,glass_pane*1;wedding_tower_cake:chocolate_cake*1,vanilla_pod*2,tulip*2,buffalo_cream*2;island_fruitcake:wheat_flour*2,@jam*1,@fruit*2,sugar*1;gem_lamp:cut_amethyst*1,silver_bar*1,coloured_glass*1;picnic_hamper:potato_crisps*2,@cordial*1,cheese_bread*1,rattan_weave*1;fishers_crate:@smoked*2,@pickle*1,fish_sauce*1,plank*2;monster_tonic:@monster*4,ginger*1;spice_biscuits:wheat_flour*1,ginger*1,sugar*1;sapphire_diver_amulet:moonsilver_bar*1,cut_sapphire*2;emerald_ranger_clasp:gold_bar*3,cut_emerald*2`;
const CRAFT2 = `rain_totem:hardwood*1,sunset_coral*1,damar_resin*3;season_dome:glass_pear*2,steel_bar*3,emberfruit*1;tempo_coil:clockwork_melon*1,copper_wire*6,gold_bar*2;twin_gate:moonsilver_bar*2,moonfruit*2,storm_cell*2;hornbill_whistle:singing_bellflower*1,silver_bar*1,rattan_cane*2;yesterday_glass:clockwork_melon*1,moonsilver_bar*2,glass_pane*4;storm_mast:copper_wire*4,iron_bar*4,plank*6;jamu_tonic:wild_pegaga*2,ginger*1;fish_trap:water_wood*6,iron_bar*1,jungle_vine*3;mushroom_log:hardwood*10,cave_moss*3`;
const NAMES2 = `kampung_radio:Village Radio;butter_roti:Flatbread;perfume_of_senja:Evening Perfume;bamboo_torch:Torch;rice_mill:Mill;cordial_press:Press;lotus_soap:Lavender Soap;jamu_tonic:Jamu;indigo_dye:Blue Dye;turmeric_dye:Yellow Dye;spice_biscuits:Ginger Biscuits;ash_truffle:Golden Truffle;drowned_king_crab:King Crab;wild_pegaga:Pegaga;fish_trap:Crab Pot;palm_bomb:Bomb;basic_fertilizer:Fertilizer;clay_furnace:Furnace;clay_oven:Oven;sawmill_bench:Woodwork Bench;tailors_table:Tailor's Table;king_crab_crown:Cave King Claw;common_grass_butterfly:Grass Butterfly;knots_hooks_and_lies:Knots, Hooks and Lies;golden_coconut:Golden Coconut`;
// ---- two machines with one kind of work are one machine (the owner, 1 January 2027: "Its weird to have so many tools for one purposes"). What the old one made, the new one makes, from the level on at which the old one could be built
const MERGED = { charcoal_kiln: 'clay_furnace', alloy_crucible: 'clay_furnace', stone_crusher: 'rice_mill', pigment_mortar: 'rice_mill', cabinet_bench: 'sawmill_bench', roaster: 'clay_oven', sugar_boiler: 'cordial_press', bean_vat: 'ferment_barrel', essence_still: 'apothecary_table', batik_dye_table: 'tailors_table' };
const WAYS = { charcoal_kiln: ['foraging:2', 'Charcoal'], alloy_crucible: ['mining:5', 'Metals, glass and bricks'], stone_crusher: ['mining:2', 'Stone and shells'], pigment_mortar: ['foraging:3', 'Dyes, inks and wax'], cabinet_bench: ['foraging:4', 'Furniture'], roaster: ['farming:5', 'Roasting'], sugar_boiler: ['farming:3', 'Sugar'], bean_vat: ['farming:4', 'Beans'], essence_still: ['farming:6', 'Essence'], batik_dye_table: ['farming:7', 'Batik'] };
const OWNWAY = { rice_mill: 'Grain', sawmill_bench: 'Timber and paper', clay_oven: 'Baking', ferment_barrel: 'Sauces', apothecary_table: 'Remedies', tailors_table: 'Clothes', clay_furnace: 'Ore' };
// and the small things that did what another one does
const SAMEAS = { ...MERGED, great_sprinkler: 'good_sprinkler', moisture_moss: 'basic_fertilizer', rich_fertilizer: 'basic_fertilizer', volcano_bomb: 'palm_bomb', jungle_antidote: 'jamu_tonic' };
