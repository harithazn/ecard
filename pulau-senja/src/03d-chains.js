// ---------- workshops: goods made from other goods. Each row is one step; most outputs feed another row, a tool, a building or New Senja ----------
// groups let any member of a family be used. The cheapest one in the bag is always taken first.
const pendingBench = [], pendingMade = [];
const bugIs = (...t) => i => i.cat === 'bug' && t.includes(BUGS[i.id].type), SHELLY = /^(shell|conch|scallop|spiral|disc|starfish)$/, endsIn = s => i => i.cat === 'artisan' && i.id.endsWith(s);
const GROUPS = {
  '@flower': ['Any flower', i => i.cat === 'flower'], '@grain': ['Any grain', i => i.cat === 'grain'], '@spice': ['Any herb or spice', i => i.cat === 'spice'], '@wonder': ['Any wonder crop', i => i.cat === 'special'], '@anycrop': ['Any crop', i => i.crop],
  '@shell': ['Any shell', i => i.cat === 'forage' && SHELLY.test(i.art[0])], '@coral': ['Any coral', i => i.cat === 'forage' && i.art[0] === 'coral'], '@wild': ['Any wild plant', i => i.cat === 'forage' && !SHELLY.test(i.art[0]) && i.art[0] !== 'coral'],
  '@wing': ['Any winged bug', bugIs('butterfly', 'moth', 'dragonfly', 'firefly')], '@beetle': ['Any beetle', bugIs('beetle', 'horn', 'mantis', 'stick', 'cricket')], '@crawler': ['Any small crawler', bugIs('ant', 'bee', 'hermit', 'spider', 'snailbug', 'pede')],
  '@jam': ['Any jam', endsIn('_jam')], '@cordial': ['Any cordial', endsIn('_cordial')], '@pickle': ['Any pickle', i => i.cat === 'artisan' && i.id.startsWith('pickled_')], '@crisps': ['Any crisps', endsIn('_crisps')], '@essence': ['Any flower essence', i => i.cat === 'artisan' && i.id.endsWith('_essence')], '@garland': ['Any garland', endsIn('_garland')],
  '@smoked': ['Any smoked fish', i => /smoked_fish$/.test(i.id)], '@cheese': ['Any cheese or curd', i => ['fresh_cheese', 'goat_cheese', 'buffalo_curd'].includes(i.id)], '@honey': ['Any honey', i => ['honey', 'jungle_honey', 'mangrove_honey'].includes(i.id)], '@flour': ['Any flour', i => ['rice_flour', 'wheat_flour', 'tapioca_flour'].includes(i.id)],
  '@dye': ['Any dye', i => ['flower_dye', 'indigo_dye', 'turmeric_dye'].includes(i.id)],
  '@rawgem': ['Any uncut gem', i => i.cat === 'gem' && i.art[0] !== 'pearl'], '@pearl': ['Any pearl', i => i.cat === 'gem' && i.art[0] === 'pearl' && i.id.endsWith('_pearl')], '@rare': ['Any gem worth 900 or more', i => i.cat === 'gem' && i.p >= 900],
  '@ore': ['Any ore', i => i.cat === 'material' && i.id.endsWith('_ore')], '@bug': ['Any bug', i => i.cat === 'bug'],
  '@cutlow': ['Any small cut gem', i => i.cut && i.cut < 250], '@cutmid': ['Any fine cut gem', i => i.cut >= 250 && i.cut < 900], '@cuthigh': ['Any grand cut gem', i => i.cut >= 900], '@monster': ['Any monster drop', i => i.cat === 'drop' && i.p < 1000], '@trophy': ['Any boss trophy', i => i.cat === 'drop' && i.p >= 1000], '@relic': ['Any artifact', i => i.cat === 'artifact'],
};
for (const g in GROUPS) WILDNAMES[g] = GROUPS[g][0];
rows(`
Tin Ore|ore|cfd3da|889|12|Soft, pale and useful in good company. Upper Echo Caves.
Silver Ore|ore|eef|99a|34|It rings when you tap it. Echo Caves below floor 30, and the temple.
`).forEach(([n, sh, a, b, p, d]) => item(n, 'material', +p, [sh, a, b], d, { src: d }));
// ---------- the workbenches themselves ----------
rows(`
Sawmill Bench|m_mill|b87a42|cdd|wood*40,stone*20,copper_bar*1|foraging:1|machine|Wood into planks, hardwood into beams, fibre into paper.
Stone Crusher|m_mill|99a|665|stone*50,copper_bar*3|mining:2|machine|Stone into glass sand, shells into powder.
Alloy Crucible|m_furnace|567|f94|stone*60,iron_bar*3,clay*10|mining:5|machine|Smelts tin and silver, casts glass, and joins two metals into a better one.
Clay Oven|m_furnace|c86a3a|fd6|clay*20,stone*30,plank*6|cooking:2|machine|Flour into bread, pastry and cakes that keep.
Pigment Mortar|m_pot|778|c5a|stone*30,plank*4|foraging:3|machine|Bugs, flowers, roots and shells into dyes and inks.
Apothecary Table|m_table|6a4a3a|7b9|plank*12,glass_pane*2,bronze_bar*1|foraging:5|machine|Wild plants, spices and monster drops into remedies.
Ageing Cask|m_barrel|7a4a2a|dc8|hardwood_beam*4,bronze_bar*2|farming:7|machine|Time turns cordial into reserve, and cheese into something grand.
Jewellers Bench|m_table|532|9ef|hardwood_beam*3,steel_bar*1,glass_pane*2|mining:6|machine|Cuts gems, then sets them in metal.
Tailors Table|m_loom|853|d58|plank*15,steel_bar*1,thread_spool*4|farming:6|machine|Cloth, thread and dye into fine clothing.
Parts Bench|m_box|667|fb4|steel_bar*2,plank*10,stone*20|mining:7|machine|Gears, wire, engines and circuits.
Cabinet Bench|m_table|b87a48|643|plank*20,iron_bar*2|foraging:4|machine|Makes furniture for a fraction of the shop price.
Packing Table|m_table|cb8a55|d44|plank*10,paper*4|cooking:4|machine|Combines finished goods into gift sets for the export boat.
`).forEach(r => pendingBench.push(r));
// machine|makes|category|shape|c1|c2|needs|makes how many|hours|margin|energy when eaten|note
rows(`
sawmill_bench|Plank|material|plank|c98a54|e8b878|wood*4|2|1|1.25||Straight, dry and ready to become something.
sawmill_bench|Hardwood Beam|material|beam|8a5230|c98a54|hardwood*2|1|2|1.2||It will hold up a roof for a hundred years.
sawmill_bench|Paper|material|paper|f8f0d8|cba|plant_fiber*8|2|2|1.3||For letters, lanterns and recipes nobody follows.
sawmill_bench|Rattan Weave|material|cloth|d8b070|a87a40|rattan_cane*1,plant_fiber*4|1|2|1.25||Light, springy and slightly squeaky.
sawmill_bench|Bamboo Board|material|plank|b8c468|8a9a4a|bamboo_shoot*1|2|2|1.2||Stronger than it has any right to be.
stone_crusher|Glass Sand|material|sack|f4e8c0|d8c890|stone*6|1|1|1.25||The beach, but useful.
stone_crusher|Shell Powder|material|sack|fff4ec|f0c8b8|@shell*3|1|1|1.2||Polishes, whitens and thickens.
stone_crusher|Cement Mix|material|sack|b0b0b0|888|stone*10,clay*2|2|2|1.25||Cities are mostly this and stubbornness.
stone_crusher|Coral Grit|material|sack|f8a090|f0d8c8|@coral*2|2|1|1.2||Gentle enough for soap, tough enough for steel.
alloy_crucible|Tin Bar|material|bar|d8dce4|99a|tin_ore*5,coal*1|1|1|1.25||Quiet, but bronze would be nothing without it.
alloy_crucible|Silver Bar|material|bar|f0f4ff|aab|silver_ore*5,coal*1|1|3|1.2||For fine tools, fine rings and werewolves.
alloy_crucible|Brick|material|brick|c8623a|e8946a|clay*3|2|2|1.25||The original building block.
alloy_crucible|Glass Pane|material|pane|a8e0ec|e8fcff|glass_sand*2|1|2|1.3||Handle with care and dry hands.
alloy_crucible|Coloured Glass|material|pane|d878c8|fce0ff|glass_sand*2,@dye*1|1|3|1.25||Sunset, caught flat.
alloy_crucible|Bronze Bar|material|bar|d8843a|a85a2a|copper_bar*2,tin_bar*1|2|2|1.2||Two soft metals that made each other strong.
alloy_crucible|Steel Bar|material|bar|b8c4d4|6a7a90|iron_bar*2,charcoal_block*2|1|4|1.2||Iron that has been through something.
alloy_crucible|Rose Gold Bar|material|bar|f0a890|c86a5a|gold_bar*1,copper_bar*1|1|4|1.18||Sentimental, and priced accordingly.
alloy_crucible|Moonsilver Bar|material|bar|c8d8ff|8a9ae8|silver_bar*2,moonstone*1|1|8|1.18||Cold to the touch even beside the fire.
alloy_crucible|Naga Steel Bar|material|bar|3ab890|f0c040|steel_bar*2,orichalcum_bar*1,lizard_scale*2|1|12|1.18||The pattern on it moves when you are not looking.
alloy_crucible|Skymetal Bar|material|bar|b8f0ff|a070f0|starmetal_bar*1,moonsilver_bar*1,fire_essence*2|1|20|1.16||Weighs a little less than nothing should.
rice_mill|Wheat Flour|artisan|sack|f8ecd0|d8b878|wheat*2|2|2|1.25||The start of every good breakfast.
rice_mill|Tapioca Flour|artisan|sack|fff|dde|cassava*2|2|2|1.2||Turns soup glossy and cakes bouncy.
rice_mill|Animal Mash|material|sack|c8a860|8a7a40|@grain*2,@veg*1|4|1|1.1||Ground coarse, with something green in it. Animals eat it like it is a festival.
clay_oven|Country Loaf|artisan|loaf|d8964a|f8dca0|wheat_flour*2,sea_salt*1|1|2|1.35|90|The crust sings when it cools.
clay_oven|Butter Roti|artisan|pastry|f0c070|a86a30|wheat_flour*1,butter*1|2|2|1.35|80|Flaky, stretchy and gone.
clay_oven|Coconut Bun|artisan|loaf|f0b868|fff|wheat_flour*1,coconut_milk*1,sugar*1|2|3|1.35|85|Sweet in the middle, like most people.
clay_oven|Jam Pastry|artisan|pastry|e8a858|d83a5a|wheat_flour*1,butter*1,@jam*1|2|3|1.32|100|The jam always escapes. That is the best bit.
clay_oven|Cheese Bread|artisan|loaf|f0c050|fff0a0|wheat_flour*2,@cheese*1|2|3|1.32|120|Pull it apart slowly and make eye contact.
clay_oven|Cassava Crackers|artisan|bag|e8d8a8|c84|tapioca_flour*1,fish_sauce*1|2|2|1.35|60|Loudest snack in the cinema.
clay_oven|Spice Biscuits|artisan|disc|b8763a|e8c080|@flour*1,@spice*1,sugar*1|2|2|1.32|60|Grandmothers trade these like currency.
clay_oven|Chocolate Cake|artisan|dish_cake|5a3020|f0d0b0|wheat_flour*2,cocoa_powder*1,butter*1,@egg*2|1|5|1.35|260|Do not tell anybody you have it.
clay_oven|Island Fruitcake|artisan|dish_cake|a85a30|f0c040|wheat_flour*2,@jam*1,@fruit*2,palm_sugar*1|1|6|1.32|280|Keeps for a year. Nobody has ever proved it.
clay_oven|Wedding Tower Cake|artisan|dish_cake|fff4f0|f8a0c0|chocolate_cake*1,vanilla_pod*2,rose*2,buffalo_cream*2|1|24|1.35|600|Four layers. Three uncles to carry it.
cheese_churn|Butter|artisan|cheese|fbe28a|f8f0c0|cow_milk*1,sea_salt*1|2|2|1.25|50|Churn until your arm has opinions.
cheese_churn|Buffalo Cream|artisan|jar|fffaf0|d8c8a0|buffalo_milk*1|2|3|1.25|70|Thick enough to stand a spoon in.
cheese_churn|Mango Yoghurt|artisan|jar|f8c860|fff|@milk*1,mango*1|2|8|1.3|100|Breakfast that thinks it is dessert.
ageing_cask|Reserve Cordial|artisan|bottle|7a2a4a|e8c060|@cordial*1|1|100|1.7|160|Patience, bottled.
ageing_cask|Aged Village Cheese|artisan|cheese|d89a3a|a86a20|fresh_cheese*1|1|100|1.7|200|Hard, golden and smug.
ageing_cask|Cave Goat Cheese|artisan|cheese|c8d0b0|5a7a6a|goat_cheese*1,cave_moss*2|1|120|1.7|240|The moss is supposed to be there.
ageing_cask|Black Vinegar|artisan|bottle|2a1a1a|a86|vinegar*2,black_rice*1|2|60|1.35||Three drops change an entire soup.
ageing_cask|Vintage Fish Sauce|artisan|bottle|8a4a1a|f0c060|fish_sauce*2|1|80|1.6||It smells like money and low tide.
pigment_mortar|Beetle Lacquer|artisan|jar|2a8a5a|c8f060|@beetle*2,damar_resin*1|1|4|1.35||Shines green, then purple, then green again.
pigment_mortar|Wing Shimmer|artisan|jar|a8d8f8|fff|@wing*2,shell_powder*1|1|4|1.3||The dust of a very brief, very busy life.
pigment_mortar|Crawler Wax|artisan|jar|d8b050|8a6a2a|@crawler*3|1|3|1.4||Waterproofs boats, boots and secrets.
pigment_mortar|Flower Dye|artisan|bottle|e0508a|f8c0d8|@flower*2|1|3|1.2||Pick your favourite. Then crush it.
pigment_mortar|Indigo Dye|artisan|bottle|2a4a9a|7a9ae0|indigo*2|1|3|1.2||Blue hands for a week.
pigment_mortar|Turmeric Dye|artisan|bottle|f0b020|fce080|turmeric*1,shell_powder*1|1|3|1.2||Sunshine that will not wash out.
pigment_mortar|Writing Ink|artisan|bottle|1a1a3a|68c|charcoal_block*1,@dye*1|2|3|1.2||For contracts, comics and love letters.
pigment_mortar|Bug Meal|material|sack|8a6a3a|c8a060|@bug*3|2|2|1.1||Animals adore it. Do not read the label aloud.
pigment_mortar|Gem Grit|material|sack|d0c8f8|fff|@rawgem*1|3|2|1.1||For polishing better gems than this one was.
sawmill_bench|Silk Thread|material|spool|fff4e0|e8c890|silk_cocoon*1|2|3|1.2||One cocoon, almost a kilometre.
sawmill_bench|Wool Felt|material|cloth|c8b8a8|8a7a70|wool_bundle*1|2|3|1.2||Hats, slippers and very patient puppets.
apothecary_table|Foragers Tea|artisan|sack|7a9a4a|d8c890|@wild*2,dried_tea*1|2|3|1.3|70|Tastes like a walk you would like to take again.
alloy_crucible|Mosaic Tile|material|brick|5ac0c0|fce0a8|@shell*2,cement_mix*1,@dye*1|3|3|1.25||A floor that remembers the beach.
tailors_table|Peacock Fan|artisan|feather|1a8a9a|f8d040|peacock_feather*2,silk_thread*2,bamboo_board*1|1|8|1.3||Says a great deal without speaking.
tailors_table|Felt Slippers|artisan|boots|b06a8a|f0d8e0|wool_felt*2,thread_spool*1|1|4|1.3||For people who have finished going out.
tailors_table|Bone Naga Cloak|artisan|garment|4a3a6a|c8a0f0|@trophy*1,silk_cloth*2,spider_cord*4|1|30|1.25||Nobody asks where you got it. They step back.
jewellers_bench|Lucky Anklet|artisan|beads|f0d8c0|f8c840|rabbit_charm_foot*1,silver_bar*1,@pearl*1|1|8|1.28||The bell is for the ghosts. The charm is for you.
jewellers_bench|Pearl Choker|artisan|necklace|2a2a3a|f8f0ff|@pearl*3,silk_thread*2|1|10|1.28||Three quiet moons on a string.
jewellers_bench|Navigators Orb|artisan|pearl|6ab0f0|f8e080|@rare*1,silver_bar*2,gear*2,gem_grit*2|1|24|1.27||It always knows where the dusk is.
packing_table|Specimen Frame|artisan|box|8a6a4a|a8d8f0|@beetle*2,@wing*2,@crawler*1,glass_pane*1,plank*2|1|4|1.35||Each one pinned with a handwritten apology.
packing_table|Beach Mosaic Kit|artisan|box|f0d8a8|5ac0c0|mosaic_tile*3,@shell*2,paper*1|1|3|1.3||Contains one piece more than you need. Always.
pigment_mortar|Ochre Glaze|material|jar|c86a3a|f8b060|@ore*2,clay*1|2|2|1.25||Rock, ground until it remembers being fire.
alloy_crucible|Glazed Jar|artisan|vase|3a8aa0|f0c060|brick*2,ochre_glaze*1,coloured_glass*1|2|5|1.3||The crooked ones sell first.
packing_table|Canned Sardines|artisan|can|d0d8e0|d84a3a|tin_bar*1,@fish*4,vinegar*1|4|3|1.3|70|Opens with a key. The key is always missing.
packing_table|Bath Set|artisan|hamper|f0c8d8|f0d880|sea_sponge*1,lotus_soap*1,spice_balm*1,paper*1|1|3|1.3||For anyone who has been near the durians.
cabinet_bench|Dusk Window|artisan|pane|f07a5a|8a4ab0|coloured_glass*3,mosaic_tile*2,hardwood_beam*1|1|8|1.28||The same sunset, any time you like.
jewellers_bench|Gem Lamp|artisan|lamp|b088f0|fff0a0|gem_grit*3,silver_bar*1,coloured_glass*1|1|10|1.28||It throws a small, private aurora on the ceiling.
apothecary_table|Wild Salve|artisan|jar|7ab85a|d8f0a0|@wild*3,@honey*1|2|4|1.3|40|Smells awful. Works by morning.
apothecary_table|Lotus Soap|artisan|cheese|f8c8d8|fff|pink_lotus*1,coconut_oil*1,coral_grit*1|2|6|1.3||Too pretty to use. Use it.
apothecary_table|Spice Balm|artisan|jar|c8502a|f8c080|@spice*2,coconut_oil*1|2|4|1.3||Every uncle owns a jar of this.
apothecary_table|Monster Tonic|artisan|potion|6a3ab0|d8a0f8|@monster*4,@spice*1|1|8|1.35|150|Fight the slime by becoming slightly slime.
apothecary_table|Perfume of Senja|artisan|perfume|f0a0b8|ffe0a0|@essence*2,agarwood_chip*1,glass_pane*1|1|16|1.35||Dusk, warm stone, and someone you miss.
apothecary_table|Healers Kit|artisan|box|e8f0f0|d84040|wild_salve*1,spice_balm*1,cotton_cloth*1|1|4|1.3||Everything but the bedside manner.
apothecary_table|Elixir of Long Years|artisan|potion|f8e060|fff|@wonder*1,monster_tonic*1,jungle_honey*1|1|40|1.35|900|Nek Puteh says she has never tried it. She winks.
jewellers_bench|Silver Ring|artisan|ring|e0e8f8|7ad|silver_bar*1,@cutlow*1|1|6|1.3||Small stone, big question.
jewellers_bench|Pearl Earrings|artisan|pearl|fff|f0d0a0|white_pearl*2,silver_bar*1|1|6|1.28||They make any ear look educated.
jewellers_bench|Gold Pendant|artisan|necklace|f8c840|d84060|gold_bar*1,@cutmid*1|1|10|1.28||Worn close and shown rarely.
jewellers_bench|Rose Gold Bangle|artisan|ring|f0a890|f8e0d0|rose_gold_bar*1,@cutlow*2|1|10|1.28||It chimes against teacups.
jewellers_bench|Peacock Brooch|artisan|feather|2a8ab0|f0d040|peacock_feather*1,gold_bar*1,@cutlow*1|1|10|1.3||Dewi has asked to borrow it twice.
jewellers_bench|Coral Comb|artisan|comb|f07a6a|fff|sunset_coral*2,silver_bar*1|1|6|1.3||Holds up hair and conversation.
jewellers_bench|Moonsilver Tiara|artisan|crown|d0dcff|9ab0f8|moonsilver_bar*2,@cutmid*3|1|24|1.27||Somebody at every party asks if you are royalty.
jewellers_bench|Regalia of the Tide|artisan|crown|f8d040|3ac8c0|skymetal_bar*1,@cuthigh*2,golden_pearl*2|1|60|1.27||There are four on earth. You made one of them.
loom|Thread Spool|material|spool|f8f0e0|a86|cotton*1|2|2|1.2||A whole wardrobe, unmade.
loom|Spider Cord|material|spool|d8d8f0|6a5a8a|spider_silk*2|1|3|1.25||Thin as a hair, holds an ox.
batik_dye_table|Dyed Cloth|artisan|cloth|e8603a|f8d060|cotton_cloth*1,@dye*1|1|8|1.28||One cloth, one colour, endless opinions.
batik_dye_table|Songket|artisan|cloth|8a1a4a|f8d040|silk_cloth*1,gold_bar*1,thread_spool*2|1|30|1.32||Gold thread, counted by hand, in candlelight.
tailors_table|Village Shirt|artisan|garment|5aa8c8|fff|cotton_cloth*1,thread_spool*1|1|4|1.3||Fits everybody somehow.
tailors_table|Batik Shirt|artisan|garment|2a5a9a|f8c050|dyed_cloth*1,thread_spool*1,shell_powder*1|1|6|1.3||With real shell buttons.
tailors_table|Wool Shawl|artisan|cloth|c86a5a|fcd|wool_cloth*1,@dye*1|1|6|1.28||Essential in Tanah Embun, ridiculous anywhere else.
tailors_table|Work Gloves|artisan|garment|b88a5a|643|wool_cloth*1,spider_cord*2|2|5|1.28||Thorns, chillies and handshakes, solved.
tailors_table|Lucky Plush|artisan|animal|f0c8d8|d86a8a|rabbit_charm_foot*1,cotton_cloth*1,cotton*2|1|8|1.3||No rabbits were harmed. They leave the charms behind.
tailors_table|Songket Gown|artisan|garment|a01a4a|f8d850|songket*1,thread_spool*3,pearl_earrings*1|1|40|1.3||The room goes quiet, then very loud.
parts_bench|Gear|material|gear|c8ccd8|556|bronze_bar*1|2|2|1.2||Round, toothy and obedient.
parts_bench|Copper Wire|material|spool|e8843a|963|copper_bar*1|2|1|1.2||The nerves of everything that hums.
parts_bench|Steel Frame|material|beam|a8b4c8|667|steel_bar*3|1|4|1.18||The bones of a tall idea.
parts_bench|Circuit|material|circuit|2a8a5a|f8d060|copper_wire*2,silver_bar*1,river_quartz*1|1|6|1.22||Small city, no traffic.
parts_bench|Engine|material|engine|c8503a|778|gear*4,steel_bar*2,copper_wire*2,cooking_oil*1|1|12|1.2||Feed it, oil it, never name it. You will name it.
parts_bench|Golem Motor|material|engine|5a8ad8|c8f0ff|engine*1,golem_core*4,circuit*2|1|24|1.2||It hums when it thinks nobody is there.
parts_bench|Sky Engine|material|engine|a070f0|bff|golem_motor*1,skymetal_bar*1,circuit*4|1|48|1.18||It would quite like to leave the ground.
parts_bench|Clockwork Buffalo|artisan|cog_toy|b87a4a|f8d060|gear*3,plank*2,beetle_lacquer*1|1|6|1.3||Walks nine steps, then thinks about it.
parts_bench|Storm Lantern|artisan|lamp|e8b040|fff0a0|bronze_bar*1,glass_pane*2,coconut_oil*1|1|4|1.3||Burns through any weather you can name.
parts_bench|Kampung Radio|artisan|box|a85a3a|f8e0a0|circuit*1,plank*3,copper_wire*2|1|8|1.28||One station, all of it good.
parts_bench|Brass Telescope|artisan|spyglass|d8a040|9df|bronze_bar*3,glass_pane*2,gear*2|1|12|1.28||Langit's waiting list is eleven names long.
packing_table|Breakfast Basket|artisan|hamper|d8a060|f8d050|country_loaf*1,@jam*1,butter*1,@honey*1|1|2|1.28|300|Leave it on a doorstep. Knock. Run.
packing_table|Picnic Hamper|artisan|hamper|c88a4a|6ab04a|@crisps*2,@cordial*1,cheese_bread*1,rattan_weave*1|1|3|1.28|320|A blanket is not included, but it is implied.
packing_table|Fishers Crate|artisan|box|b08a5a|5ab0d8|@smoked*2,@pickle*1,vintage_fish_sauce*1,plank*2|1|3|1.27||The boat crews fight over these.
packing_table|Garden Gift|artisan|hamper|a87a4a|f08ab0|@garland*1,lotus_soap*1,flower_dye*1,paper*1|1|3|1.28||For apologies of medium size.
packing_table|Curiosity Cabinet|artisan|box|6a4a3a|d8c060|@relic*2,@wing*2,glass_pane*2,hardwood_beam*1|1|8|1.3||Someone else's attic, beautifully labelled.
packing_table|Tea Ceremony Set|artisan|bowlart|8ab8a0|e8f0d0|dried_tea*2,spice_biscuits*2,brick*2,ochre_glaze*1,@honey*1|1|4|1.28||Seri inspects every one herself.
packing_table|Cheese Board|artisan|cheese|e8b050|c86a4a|aged_village_cheese*1,cave_goat_cheese*1,@crisps*1,hardwood_beam*1|1|4|1.25|500|Somebody will eat the decorative grape.
packing_table|Sunset Banquet Box|artisan|hamper|b84a3a|f8c840|reserve_cordial*2,island_fruitcake*1,@smoked*1,dyed_cloth*1|1|6|1.27|700|The export boat waits for this one.
packing_table|Royal Dowry Chest|artisan|chest|a01a3a|f8d840|songket_gown*1,moonsilver_tiara*1,perfume_of_senja*2,hardwood_beam*4|1|24|1.25||Eleven kingdoms have asked for the maker's name.
packing_table|Trophy Mount|artisan|mask|8a5a3a|f0d8a0|@trophy*1,hardwood_beam*2,bronze_bar*2,@monster*5|1|12|1.3||It follows you around the room.
`).forEach(r => pendingMade.push(r));

// ---------- building the recipes. A price is what went in, plus a margin that shrinks as goods get grander, plus a little for time ----------
const CHAINS = [], CHAINFOR = {};
const groupPrice = {}; const priceOf = w => { if (w[0] !== '@') return ITEMS[w] ? ITEMS[w].p : (console.error('chain missing', w), 0); if (groupPrice[w]) return groupPrice[w]; const a = Object.keys(ITEMS).filter(i => isWild(w, i)).map(i => ITEMS[i].p).sort((x, y) => x - y); if (!a.length) console.error('empty group', w); return groupPrice[w] = a[Math.floor(a.length * .12)] || 0; };
function addChain(m, out, need, n, hours) { const c = { m, out, need, n, mins: hours * 60 }; CHAINS.push(c); (CHAINFOR[m] = CHAINFOR[m] || []).push(c); return c; }
const dyeFirst = r => ['Glass Sand', 'Plank', 'Paper', 'Hardwood Beam', 'Shell Powder', 'Flower Dye', 'Indigo Dye', 'Turmeric Dye', 'Butter', 'Buffalo Cream', 'Tin Bar', 'Silver Bar'].includes(r[1]) ? 0 : 1;
// cut gems come before anything set in metal
function cutGems() { for (const g of Object.keys(GEMS)) { const it = ITEMS[g]; if (it.art[0] === 'pearl') continue; const p = Math.round(it.p * (1.28 - Math.min(.1, it.p / 60000)) + 10), c = item('Cut ' + it.n, 'artisan', p, ['cutgem', it.art[1], it.art[2]], 'Every face polished by hand. Ready to be set in metal.', { cut: it.p, src: `Jewellers Bench with ${it.n}` }); addChain('jewellers_bench', c.id, [[g, 1]], 1, clamp(Math.round(it.p / 90), 2, 30)); } }
{
  const make = r => { const [m, n, cat, sh, a, b, needs, cnt, hrs, mar, en, d] = r, need = needs.split(',').map(parseB0), cost = need.reduce((t, [i, q]) => t + priceOf(i) * q, 0), k = +cnt, h = +hrs, p = (cost * +mar + Math.min(h, 24) * 4) / k; const bench = m.split('_').map(cap).join(' '); const it = item(n, cat, p, [sh, a, b], d, { e: en ? Math.round(+en) : 0, src: `${bench}: ${need.map(([i, q]) => (q > 1 ? q + ' ' : '') + ingName(i)).join(', ')}`, made: 1 }); addChain(m, it.id, need, k, h); };
  function parseB0(s) { const [a, b] = s.split('*'); return [a, +b || 1]; }
  const first = pendingMade.filter(r => !dyeFirst(r)), left = pendingMade.filter(r => dyeFirst(r)); first.forEach(make); cutGems();
  for (let guard = 0; left.length && guard < 12; guard++) for (const r of left.slice()) { if (r[6].split(',').map(parseB0).every(([i]) => i[0] === '@' ? Object.keys(ITEMS).some(k => isWild(i, k)) : ITEMS[i])) { make(r); left.splice(left.indexOf(r), 1); } } left.forEach(r => console.error('chain cannot be built', r[1], r[6]));
}
pendingBench.forEach(defCraft);
// jewellery and clothing worth wearing: metal + stone, or cloth + dye, with real effects
rows(`
charm|Copper Miners Band|ring|d84|6ac|min:2,mag:1|jewellers_bench|bronze_bar*2,@cutlow*1|8
charm|Silver Tide Ring|ring|e8f0ff|4ad|fsh:3,lck:1|jewellers_bench|silver_bar*3,@cutlow*2|12
charm|Garnet War Ring|ring|b84|d24|atk:8,crit:3|jewellers_bench|steel_bar*2,cut_garnet*2|16
charm|Jade Growers Seal|ring|3b7|fd6|far:4|jewellers_bench|gold_bar*2,cut_jade*2|20
charm|Sapphire Diver Amulet|necklace|25d|dff|fsh:5,reg:1|jewellers_bench|moonsilver_bar*1,cut_sapphire*2|30
charm|Emerald Ranger Clasp|necklace|1a4|fe8|for:4,spd:6|jewellers_bench|rose_gold_bar*3,cut_emerald*2|30
charm|Ruby Champion Collar|necklace|d13|fc4|atk:16,hp:30|jewellers_bench|naga_steel_bar*2,cut_ruby*2|40
charm|Diamond Merchants Chain|necklace|def|fc4|gold:6,lck:2|jewellers_bench|rose_gold_bar*4,cut_diamond*3|48
charm|Dragon Tear Crownstone|necklace|e42|fd6|atk:20,def:12,crit:6|jewellers_bench|skymetal_bar*2,cut_dragon_tear*1|72
charm|Star of Senja Locket|necklace|fd6|fff|far:6,lck:4,xp:10|jewellers_bench|skymetal_bar*3,cut_star_of_senja*1,@essence*4|96
charm|Eye of the Naga|necklace|2b5|fe4|hp:80,reg:3,atk:14|jewellers_bench|skymetal_bar*3,cut_naga_eye*1,naga_steel_bar*2|96
hat|Rattan Field Hat|hat_cone|d8b070|a63|nrg:20,far:1|tailors_table|rattan_weave*4,dyed_cloth*1|6
hat|Songket Headwrap|hat_turban|a01a4a|f8d850|frn:12,gold:3|tailors_table|songket*2,gold_pendant*1|24
hat|Engineers Goggles|hat_band|c8a040|9ef|min:4,light:20|tailors_table|bronze_bar*2,glass_pane*2,work_gloves*1|12
hat|Skymetal Helm|hat_helm|b8f0ff|a070f0|def:18,hp:60|tailors_table|skymetal_bar*3,steel_bar*8,wool_shawl*1|48
boots|Waxed Field Boots|boots|8a5a34|d8b050|spd:5,def:2|tailors_table|crawler_wax*2,wool_felt*2,spider_cord*2|10
boots|Steel Toe Boots|boots|667|b8c4d4|def:8,min:2|tailors_table|steel_bar*3,crawler_wax*3,spider_cord*3|16
boots|Naga Steel Greaves|boots|3ab890|f0c040|def:16,spd:8|tailors_table|naga_steel_bar*3,spider_cord*6,songket*1|40
`).forEach(([cat, n, sh, a, b, e, m, needs, h]) => { const eff = parseEff(e), need = needs.split(',').map(s => { const [x, y] = s.split('*'); return [x, +y || 1]; }), cost = need.reduce((t, [i, q]) => t + priceOf(i) * q, 0), it = item(n, cat, cost * .8, [sh, a, b], `Made by hand. ${effText(eff)}.`, { eff, made: 1, src: `${ITEMS[m].n}: ${need.map(([i, q]) => (q > 1 ? q + ' ' : '') + ingName(i)).join(', ')}` }); addChain(m, it.id, need, 1, +h); });
// furniture from the Cabinet Bench: planks plus whatever gives the style its name
{
  const S1 = { Bamboo: ['bamboo_board', 2, 'thread_spool', 1], Rattan: ['rattan_weave', 2, 'plank', 2], Teak: ['hardwood_beam', 2, 'plank', 2], Seashell: ['plank', 4, 'shell_powder', 2], Batik: ['hardwood_beam', 2, 'dyed_cloth', 1], Coral: ['hardwood_beam', 3, 'coral_grit', 4], Volcanic: ['steel_bar', 2, 'volcanic_glass', 1], 'Royal Senja': ['hardwood_beam', 5, 'songket', 1] };
  for (const [s] of STYLES) for (const [t, , com] of FTYPES) { const it = ITEMS[slug(`${s} ${t}`)], [a, x, b, y] = S1[s], k = Math.max(1, Math.round(com / 3)), need = [[a, x * k], [b, Math.max(1, Math.round(y * k / 2))]]; if (t === 'Floor Lamp' || t === 'Aquarium') need.push(['glass_pane', 1]); if (t === 'Cabinet' || t === 'Bookshelf') need.push(['plank', 4]); addChain('cabinet_bench', it.id, need, 1, 2 + com); it.p = Math.min(it.p, Math.round(need.reduce((t, [i, q]) => t + priceOf(i) * q, 0) * 1.3)); it.src += '. Or make it on a Cabinet Bench'; }
}
// dishes that begin in a workshop
rows(`
Cheese Toast|country_loaf,@cheese|plate|f0c050|c84|nrg30
Roti with Dhal|butter_roti*2,mung_bean*3,curry_powder|plate|f0c070|c83|atk2
Sambal Bread Bowl|country_loaf,tofu,red_chili*2|bowl|d8964a|d42|min2
Mushroom Cream Soup|@mushroom*3,buffalo_cream,black_pepper|soup|e8d8c0|a87|nrg60
Aged Cheese Laksa|aged_village_cheese,rice_noodles,coconut_milk|soup|f0a040|fe8|atk4
Black Vinegar Pork Style Tofu|tofu*2,black_vinegar,ginger|plate|4a2a1a|e8c|def4
Potato Butter Mash|potato*3,butter,garlic|bowl|f0d890|fff|nrg50
Blueberry Roti|butter_roti,blueberry*4,honey|plate|5a5ac8|f0c070|spd4
Artichoke Fritters|artichoke*2,tapioca_flour,cooking_oil|plate|8aa860|e8c870|for3
Truffle Noodles|white_truffle_spawn,egg_noodles,butter|bowl|f0e0b0|8a7a5a|lck5
Wasabi Sashimi|@fish*2,wasabi,soy_sauce|plate|f08a7a|8ab868|fsh4
Saffron Rice|saffron,rice*3,butter|bowl|f0b030|c33|far4
Reaper Hot Wings|carolina_reaper*2,egg,tapioca_flour|plate|d83a1a|fa4|atk6
Island High Tea|dried_tea*2,chocolate_cake,jam_pastry*2|plate|a86a4a|fce|frn3
`).forEach(r => defDish(r.concat('')));
// every step reads the same way to machines: { out, n, mins, need: [[id or group, count], ...] }
const chainsUsing = id => CHAINS.filter(c => c.need.some(([w]) => isWild(w, id)));
function chainWith(m, id) { return (CHAINFOR[m] || []).filter(c => c.need.some(([w]) => isWild(w, id))); }
const canChain = c => c.need.every(([w, q]) => countAll(w) >= q);
ITEMS.animal_mash.feed = 1; ITEMS.bug_meal.feed = 2; ITEMS.animal_mash.d += ' Tips into the feed store: 1 day for one animal.'; ITEMS.bug_meal.d += ' Tips into the feed store: 2 days for one animal.';
